#!/usr/bin/env python3
"""Dependency-free CMR research register validator and report generator."""
import argparse, json, re, sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

MUNICIPALITIES = ["Alcochete","Almada","Amadora","Barreiro","Cascais","Lisboa","Loures","Mafra","Moita","Montijo","Odivelas","Oeiras","Palmela","Seixal","Sesimbra","Setúbal","Sintra","Vila Franca de Xira"]
CATEGORIES = {"toilets":"Public toilets","water_points":"Drinking-water points","waste_recycling":"Waste and recycling","public_wifi":"Public Wi-Fi","benches_shelters":"Benches and shelters","pedestrian_accessibility":"Pedestrian accessibility","parking_mobility":"Parking and mobility","emergency_safety":"Emergency and safety","trees_green":"Trees and green infrastructure","play_recreation":"Play and recreation","public_services":"Public services"}
EVIDENCE={"R","S","P","H","-"}; SOURCE_TYPES={"dataset","service","portal","document","directory","other"}; LICENCES={"open","restricted","unknown","not_applicable"}; STATUSES={"active","inactive","seasonal","planned","unknown","not_applicable"}
DATES={"checked_on","metadata_updated","feature_date_start","feature_date_end","valid_from","valid_to"}
SLUG=re.compile(r"^[a-z0-9][a-z0-9._-]{1,63}$")

class RegisterError(Exception): pass

def load(path):
    try: data=json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as e: raise RegisterError(f"Register not found: {path}") from e
    except json.JSONDecodeError as e: raise RegisterError(f"Invalid JSON at {e.lineno}:{e.colno}: {e.msg}") from e
    if not isinstance(data,dict): raise RegisterError("Register root must be an object.")
    return data

def valid_date(value):
    if not isinstance(value,str): return False
    try: date.fromisoformat(value); return True
    except ValueError: return False

def validate(data):
    errors=[]; warnings=[]
    if data.get("schema_version") != 1: errors.append("schema_version must be 1.")
    if data.get("region") != "AML": errors.append("region must be AML.")
    if data.get("municipalities") != MUNICIPALITIES: errors.append("municipalities must match the canonical ordered list of 18.")
    cats=data.get("categories")
    if not isinstance(cats,list): errors.append("categories must be an array."); cats=[]
    ids=[x.get("id") for x in cats if isinstance(x,dict)]
    safe_ids=[x for x in ids if isinstance(x,str)]
    if set(safe_ids)!=set(CATEGORIES) or len(ids)!=len(CATEGORIES): errors.append("categories must contain all 11 canonical IDs exactly once.")
    for x in cats:
        if isinstance(x,dict) and isinstance(x.get("id"),str) and x.get("name")!=CATEGORIES.get(x.get("id")): errors.append(f"Incorrect category name for {x.get('id')}.")
    sources=data.get("sources",[]); assessments=data.get("assessments",[])
    if not isinstance(sources,list): errors.append("sources must be an array."); sources=[]
    if not isinstance(assessments,list): errors.append("assessments must be an array."); assessments=[]
    by_id={}; required={"id","title","publisher","url","municipalities","categories","source_type","checked_on"}
    for i,s in enumerate(sources,1):
        p=f"source[{i}]"
        if not isinstance(s,dict): errors.append(f"{p} must be an object."); continue
        missing=required-s.keys()
        if missing: errors.append(f"{p} missing: {', '.join(sorted(missing))}."); continue
        sid=s["id"]
        if not isinstance(sid,str) or not SLUG.fullmatch(sid): errors.append(f"{p}.id must be a lowercase slug.")
        elif sid in by_id: errors.append(f"Duplicate source id: {sid}.")
        else: by_id[sid]=s
        u=urlparse(str(s["url"]))
        if u.scheme not in {"http","https"} or not u.netloc: errors.append(f"{p}.url must be an absolute HTTP(S) URL.")
        if not str(s["title"]).strip() or not str(s["publisher"]).strip(): errors.append(f"{p} title and publisher must not be empty.")
        if not isinstance(s["source_type"],str) or s["source_type"] not in SOURCE_TYPES: errors.append(f"{p}.source_type is invalid.")
        ms=s["municipalities"]; cs=s["categories"]
        if not isinstance(ms,list) or not ms or any(not isinstance(m,str) or (m not in MUNICIPALITIES and m!="*") for m in ms): errors.append(f"{p}.municipalities is invalid.")
        if not isinstance(cs,list) or not cs or any(not isinstance(c,str) or c not in CATEGORIES for c in cs): errors.append(f"{p}.categories is invalid.")
        for field in DATES:
            if s.get(field) not in (None,"") and not valid_date(s[field]): errors.append(f"{p}.{field} must use YYYY-MM-DD.")
        if not valid_date(s["checked_on"]): errors.append(f"{p}.checked_on must use YYYY-MM-DD.")
        lic=s.get("licence",{}); state=lic.get("status","unknown") if isinstance(lic,dict) else None
        if not isinstance(state,str) or state not in LICENCES: errors.append(f"{p}.licence.status is invalid.")
        elif state in {"unknown","restricted"}: warnings.append(f"{sid}: reuse rights are {state}; this is not permission to reuse.")
        elif state=="open" and not lic.get("name"): warnings.append(f"{sid}: open licence has no exact name.")
        if not s.get("resource_id"): warnings.append(f"{sid}: exact resource/layer identifier missing.")
        if not s.get("feature_date_start") and not s.get("feature_date_end"): warnings.append(f"{sid}: feature date unknown.")
        if not s.get("crs"): warnings.append(f"{sid}: CRS missing or not applicable.")
        status=s.get("operational_status","unknown")
        if not isinstance(status,str) or status not in STATUSES: errors.append(f"{p}.operational_status is invalid.")
    required_a={"municipality","category","evidence","source_ids","reviewed_on","search_scope"}; seen=set()
    for i,a in enumerate(assessments,1):
        p=f"assessment[{i}]"
        if not isinstance(a,dict): errors.append(f"{p} must be an object."); continue
        missing=required_a-a.keys()
        if missing: errors.append(f"{p} missing: {', '.join(sorted(missing))}."); continue
        m,c=a["municipality"],a["category"]
        if m not in MUNICIPALITIES: errors.append(f"{p} has unknown municipality: {m}.")
        if not isinstance(c,str) or c not in CATEGORIES: errors.append(f"{p} has unknown category: {c}.")
        if isinstance(m,str) and isinstance(c,str):
            if (m,c) in seen: errors.append(f"Duplicate assessment: {m} / {c}.")
            seen.add((m,c))
        ev=a["evidence"]
        if not isinstance(ev,list) or not ev or any(not isinstance(code,str) or code not in EVIDENCE for code in ev) or len(set(code for code in ev if isinstance(code,str))) != len(ev):
            errors.append(f"{p}.evidence must be a non-empty list of unique evidence codes.")
            ev=[]
        elif "-" in ev and len(ev)>1:
            errors.append(f"{p}.evidence cannot combine '-' with other codes.")
        refs=a["source_ids"]
        if not isinstance(refs,list): errors.append(f"{p}.source_ids must be an array."); refs=[]
        for sid in refs:
            s=by_id.get(sid) if isinstance(sid,str) else None
            if s is None: errors.append(f"{p} references unknown source: {sid}.")
            elif isinstance(c,str) and c not in s.get("categories",[]): errors.append(f"{p} source {sid} is not tagged for {c}.")
            elif isinstance(m,str) and m not in s.get("municipalities",[]) and "*" not in s.get("municipalities",[]): errors.append(f"{p} source {sid} does not cover {m}.")
        if not valid_date(a["reviewed_on"]): errors.append(f"{p}.reviewed_on must use YYYY-MM-DD.")
        if not isinstance(a["search_scope"],str) or not a["search_scope"].strip(): errors.append(f"{p}.search_scope is required.")
        if any(code != "-" for code in ev) and not refs: errors.append(f"{p}: positive evidence requires a source id.")
    return errors,warnings

def gaps(data):
    done={(a.get("municipality"),a.get("category")) for a in data.get("assessments",[]) if isinstance(a,dict)}
    return [(m,c) for m in MUNICIPALITIES for c in CATEGORIES if (m,c) not in done]

def render_matrix(data):
    lookup={(a["municipality"],a["category"]):"/".join(a["evidence"]) for a in data.get("assessments",[])}
    lines=["# Generated AML Research Coverage Matrix","","Generated from the structured register. Draft output only. It does not replace the canonical evidence matrix.","","| Municipality | "+" | ".join(CATEGORIES.values())+" |","|---|"+"|".join("---:" for _ in CATEGORIES)+"|"]
    for m in MUNICIPALITIES: lines.append("| "+m+" | "+" | ".join(lookup.get((m,c),"Not assessed") for c in CATEGORIES)+" |")
    lines += ["","Evidence: R exact dataset record, S public GIS service/layer, P official portal/category evidence, H historical/planning/secondary evidence, - no category-specific evidence recorded after a documented search. Not assessed is not evidence of absence.",""]
    return "\n".join(lines)

def render_report(data,warnings):
    counts={c:Counter() for c in CATEGORIES}
    for a in data.get("assessments",[]):
        for code in a["evidence"]: counts[a["category"]][code]+=1
    missing=gaps(data)
    lines=["# AML Research Audit Report","",f"- Sources: {len(data.get('sources',[]))}",f"- Assessments: {len(data.get('assessments',[]))} / 198",f"- Unassessed pairs: {len(missing)}","","## Category coverage","","| Category | R | S | P | H | - | Unassessed |","|---|---:|---:|---:|---:|---:|---:|"]
    for c,n in CATEGORIES.items(): lines.append(f"| {n} | "+" | ".join(str(counts[c][x]) for x in ["R","S","P","H","-"])+f" | {sum(1 for m,x in missing if x==c)} |")
    lines += ["","## Unassessed pairs",""] + [f"- {m}: {CATEGORIES[c]}" for m,c in missing]
    if not missing: lines.append("All municipality/category pairs have an assessment.")
    lines += ["","## Metadata warnings",""] + ([f"- {w}" for w in warnings] or ["No metadata warnings."])
    lines += ["","## Interpretation","","Evidence codes describe recorded evidence type. They do not certify truth, completeness, current operation, legal reuse or product readiness. An unassessed pair is not evidence of absence.",""]
    return "\n".join(lines)

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest="command",required=True)
    for name in ["validate","coverage","matrix","report"]:
        p=sub.add_parser(name); p.add_argument("--register",required=True)
        if name in {"matrix","report"}: p.add_argument("--output",required=True)
    args=parser.parse_args(argv)
    try: data=load(args.register)
    except RegisterError as e: print(f"ERROR: {e}",file=sys.stderr); return 1
    errors,warnings=validate(data)
    if args.command=="validate":
        for w in warnings: print("WARNING: "+w)
        for e in errors: print("ERROR: "+e)
        print(f"Sources: {len(data.get('sources',[]))}; assessments: {len(data.get('assessments',[]))}; errors: {len(errors)}; warnings: {len(warnings)}")
        return 1 if errors else 0
    if errors:
        print("Register has validation errors. Run validate_sources.py first.",file=sys.stderr)
        for e in errors: print("ERROR: "+e,file=sys.stderr)
        return 1
    if args.command=="coverage":
        for m,c in gaps(data): print(f"{m}\t{c}")
        print(f"Unassessed pairs: {len(gaps(data))} / 198")
    else:
        output=Path(args.output); output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(render_matrix(data) if args.command=="matrix" else render_report(data,warnings),encoding="utf-8")
        print(f"Wrote {output}")
    return 0

if __name__=="__main__": raise SystemExit(main())
