"""Dependency-free CMR audit core and profile-driven research toolkit."""
import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

__version__ = "0.1.0"
PROFILE_DIR = Path(__file__).resolve().parent.parent / "config" / "audit" / "profiles"
PROFILE_ID = re.compile(r"^[a-z0-9][a-z0-9_-]{1,31}$")
EVIDENCE = {"R", "S", "P", "H", "-"}
SOURCE_TYPES = {"dataset", "service", "portal", "document", "directory", "other"}
LICENCES = {"open", "restricted", "unknown", "not_applicable"}
STATUSES = {"active", "inactive", "seasonal", "planned", "unknown", "not_applicable"}
DATES = {"checked_on", "metadata_updated", "feature_date_start", "feature_date_end", "valid_from", "valid_to"}
SLUG = re.compile(r"^[a-z0-9][a-z0-9._-]{1,63}$")

class RegisterError(ValueError):
    pass

class ProfileError(ValueError):
    pass

@dataclass(frozen=True)
class Finding:
    code: str
    severity: str
    message: str
    location: str | None = None

@dataclass
class AuditResult:
    toolkit: str
    command: str
    scope: dict
    findings: list = field(default_factory=list)
    summary: dict = field(default_factory=dict)
    outputs: list = field(default_factory=list)

    @property
    def errors(self):
        return [item for item in self.findings if item.severity == "error"]

    @property
    def warnings(self):
        return [item for item in self.findings if item.severity == "warning"]

    def to_dict(self):
        return {"schema_version": 1, "toolkit": self.toolkit, "command": self.command,
                "tool_version": __version__, "scope": self.scope, "summary": self.summary,
                "findings": [asdict(item) for item in self.findings], "outputs": self.outputs}

def render_json(result):
    return json.dumps(result.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"

def load_profile(profile_id):
    if not isinstance(profile_id, str) or not PROFILE_ID.fullmatch(profile_id):
        raise ProfileError("Profile ID must be a lowercase slug.")
    path = PROFILE_DIR / f"{profile_id}.json"
    try:
        profile = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ProfileError(f"Profile not found: {profile_id}") from exc
    except json.JSONDecodeError as exc:
        raise ProfileError(f"Invalid profile JSON at {exc.lineno}:{exc.colno}: {exc.msg}") from exc
    if not isinstance(profile, dict) or profile.get("schema_version") != 1:
        raise ProfileError("Profile schema_version must be 1.")
    if profile.get("profile_id") != profile_id:
        raise ProfileError("Profile ID does not match its filename.")
    units, categories = profile.get("administrative_units"), profile.get("categories")
    if not isinstance(units, list) or not units or any(not isinstance(x, str) or not x.strip() for x in units):
        raise ProfileError("Profile administrative_units must be a non-empty string array.")
    if len(units) != len(set(units)):
        raise ProfileError("Profile administrative_units must be unique.")
    if not isinstance(categories, list) or not categories:
        raise ProfileError("Profile categories must be a non-empty array.")
    ids = [x.get("id") for x in categories if isinstance(x, dict)]
    if len(ids) != len(categories) or any(not isinstance(x, str) or not x for x in ids) or len(ids) != len(set(ids)):
        raise ProfileError("Profile category IDs must be unique non-empty strings.")
    if any(not isinstance(x.get("name"), str) or not x["name"].strip() for x in categories):
        raise ProfileError("Every profile category requires a name.")
    return profile

def profile_for_register(data, explicit=None):
    return load_profile(explicit or data.get("profile_id") or str(data.get("region", "")).lower())

def load(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise RegisterError(f"Register not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise RegisterError(f"Invalid JSON at {exc.lineno}:{exc.colno}: {exc.msg}") from exc
    if not isinstance(data, dict):
        raise RegisterError("Register root must be an object.")
    return data

def valid_date(value):
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False

def validate(data, profile=None):
    profile = profile or profile_for_register(data)
    units = profile["administrative_units"]
    unit_field = profile.get("register_unit_field", "administrative_units")
    source_unit_field = profile.get("source_unit_field", "administrative_units")
    assessment_unit_field = profile.get("assessment_unit_field", "administrative_unit")
    unit_label = profile.get("administrative_unit_label", "administrative unit")
    categories = {item["id"]: item["name"] for item in profile["categories"]}
    errors, warnings = [], []
    if data.get("schema_version") != 1: errors.append("schema_version must be 1.")
    if data.get("region") != profile.get("region"): errors.append(f"region must be {profile.get('region')}.")
    if data.get(unit_field) != units:
        field_label = "municipalities" if unit_field == "municipalities" else unit_field
        errors.append(f"{field_label} must match the canonical ordered list of {len(units)}.")
    cats = data.get("categories")
    if not isinstance(cats, list): errors.append("categories must be an array."); cats = []
    ids = [x.get("id") for x in cats if isinstance(x, dict)]
    safe_ids = [x for x in ids if isinstance(x, str)]
    if set(safe_ids) != set(categories) or len(ids) != len(categories):
        errors.append(f"categories must contain all {len(categories)} canonical IDs exactly once.")
    for x in cats:
        if isinstance(x, dict) and isinstance(x.get("id"), str) and x.get("name") != categories.get(x.get("id")):
            errors.append(f"Incorrect category name for {x.get('id')}.")
    sources, assessments = data.get("sources", []), data.get("assessments", [])
    if not isinstance(sources, list): errors.append("sources must be an array."); sources = []
    if not isinstance(assessments, list): errors.append("assessments must be an array."); assessments = []
    by_id, required = {}, {"id","title","publisher","url",source_unit_field,"categories","source_type","checked_on"}
    for i, s in enumerate(sources, 1):
        p = f"source[{i}]"
        if not isinstance(s, dict): errors.append(f"{p} must be an object."); continue
        missing = required - s.keys()
        if missing: errors.append(f"{p} missing: {', '.join(sorted(missing))}."); continue
        sid = s["id"]
        if not isinstance(sid, str) or not SLUG.fullmatch(sid): errors.append(f"{p}.id must be a lowercase slug.")
        elif sid in by_id: errors.append(f"Duplicate source id: {sid}.")
        else: by_id[sid] = s
        u = urlparse(str(s["url"]))
        if u.scheme not in {"http","https"} or not u.netloc: errors.append(f"{p}.url must be an absolute HTTP(S) URL.")
        if not str(s["title"]).strip() or not str(s["publisher"]).strip(): errors.append(f"{p} title and publisher must not be empty.")
        if not isinstance(s["source_type"], str) or s["source_type"] not in SOURCE_TYPES: errors.append(f"{p}.source_type is invalid.")
        ms, cs = s[source_unit_field], s["categories"]
        if not isinstance(ms, list) or not ms or any(not isinstance(m, str) or (m not in units and m != "*") for m in ms): errors.append(f"{p}.{source_unit_field} is invalid.")
        if not isinstance(cs, list) or not cs or any(not isinstance(c, str) or c not in categories for c in cs): errors.append(f"{p}.categories is invalid.")
        for field in DATES:
            if s.get(field) not in (None, "") and not valid_date(s[field]): errors.append(f"{p}.{field} must use YYYY-MM-DD.")
        if not valid_date(s["checked_on"]): errors.append(f"{p}.checked_on must use YYYY-MM-DD.")
        lic = s.get("licence", {}); state = lic.get("status", "unknown") if isinstance(lic, dict) else None
        if not isinstance(state, str) or state not in LICENCES: errors.append(f"{p}.licence.status is invalid.")
        elif state in {"unknown","restricted"}: warnings.append(f"{sid}: reuse rights are {state}; this is not permission to reuse.")
        elif state == "open" and not lic.get("name"): warnings.append(f"{sid}: open licence has no exact name.")
        if not s.get("resource_id"): warnings.append(f"{sid}: exact resource/layer identifier missing.")
        if not s.get("feature_date_start") and not s.get("feature_date_end"): warnings.append(f"{sid}: feature date unknown.")
        if not s.get("crs"): warnings.append(f"{sid}: CRS missing or not applicable.")
        status = s.get("operational_status", "unknown")
        if not isinstance(status, str) or status not in STATUSES: errors.append(f"{p}.operational_status is invalid.")
    required_a = {assessment_unit_field,"category","evidence","source_ids","reviewed_on","search_scope"}
    seen = set()
    for i, a in enumerate(assessments, 1):
        p = f"assessment[{i}]"
        if not isinstance(a, dict): errors.append(f"{p} must be an object."); continue
        missing = required_a - a.keys()
        if missing: errors.append(f"{p} missing: {', '.join(sorted(missing))}."); continue
        m, c = a[assessment_unit_field], a["category"]
        if m not in units: errors.append(f"{p} has unknown {unit_label}: {m}.")
        if not isinstance(c, str) or c not in categories: errors.append(f"{p} has unknown category: {c}.")
        if isinstance(m, str) and isinstance(c, str):
            if (m,c) in seen: errors.append(f"Duplicate assessment: {m} / {c}.")
            seen.add((m,c))
        ev = a["evidence"]
        if not isinstance(ev, list) or not ev or any(not isinstance(code, str) or code not in EVIDENCE for code in ev) or len(set(code for code in ev if isinstance(code, str))) != len(ev):
            errors.append(f"{p}.evidence must be a non-empty list of unique evidence codes."); ev = []
        elif "-" in ev and len(ev) > 1: errors.append(f"{p}.evidence cannot combine '-' with other codes.")
        refs = a["source_ids"]
        if not isinstance(refs, list): errors.append(f"{p}.source_ids must be an array."); refs = []
        for sid in refs:
            s = by_id.get(sid) if isinstance(sid, str) else None
            if s is None: errors.append(f"{p} references unknown source: {sid}.")
            elif isinstance(c, str) and c not in s.get("categories", []): errors.append(f"{p} source {sid} is not tagged for {c}.")
            elif isinstance(m, str) and m not in s.get(source_unit_field, []) and "*" not in s.get(source_unit_field, []): errors.append(f"{p} source {sid} does not cover {m}.")
        if not valid_date(a["reviewed_on"]): errors.append(f"{p}.reviewed_on must use YYYY-MM-DD.")
        if not isinstance(a["search_scope"], str) or not a["search_scope"].strip(): errors.append(f"{p}.search_scope is required.")
        if any(code != "-" for code in ev) and not refs: errors.append(f"{p}: positive evidence requires a source id.")
    return errors, warnings

def gaps(data, profile=None):
    profile = profile or profile_for_register(data)
    unit_field = profile.get("assessment_unit_field", "administrative_unit")
    done = {(a.get(unit_field), a.get("category")) for a in data.get("assessments",[]) if isinstance(a,dict)}
    return [(m,c["id"]) for m in profile["administrative_units"] for c in profile["categories"] if (m,c["id"]) not in done]

def render_matrix(data, profile=None):
    profile = profile or profile_for_register(data)
    categories = {x["id"]:x["name"] for x in profile["categories"]}
    unit_field = profile.get("assessment_unit_field", "administrative_unit")
    lookup = {(a[unit_field],a["category"]):"/".join(a["evidence"]) for a in data.get("assessments",[])}
    title = "Generated AML Research Coverage Matrix" if profile["profile_id"] == "aml" else f"Generated {profile['region']} Research Coverage Matrix"
    lines = ["# "+title,"","Generated from the structured register. Draft output only. It does not replace the canonical evidence matrix.","","| Municipality | "+" | ".join(categories.values())+" |","|---|"+"|".join("---:" for _ in categories)+"|"]
    for m in profile["administrative_units"]: lines.append("| "+m+" | "+" | ".join(lookup.get((m,c),"Not assessed") for c in categories)+" |")
    lines += ["","Evidence: R exact dataset record, S public GIS service/layer, P official portal/category evidence, H historical/planning/secondary evidence, - no category-specific evidence recorded after a documented search. Not assessed is not evidence of absence.",""]
    return "\n".join(lines)

def render_report(data, warnings, profile=None):
    profile = profile or profile_for_register(data)
    categories = {x["id"]:x["name"] for x in profile["categories"]}
    counts = {c:Counter() for c in categories}
    for a in data.get("assessments",[]):
        for code in a["evidence"]: counts[a["category"]][code] += 1
    missing, total = gaps(data,profile), len(profile["administrative_units"])*len(categories)
    title = "AML Research Audit Report" if profile["profile_id"] == "aml" else f"{profile['region']} Research Audit Report"
    lines = ["# "+title,"",f"- Sources: {len(data.get('sources',[]))}",f"- Assessments: {len(data.get('assessments',[]))} / {total}",f"- Unassessed pairs: {len(missing)}","","## Category coverage","","| Category | R | S | P | H | - | Unassessed |","|---|---:|---:|---:|---:|---:|---:|"]
    for c,n in categories.items(): lines.append(f"| {n} | "+" | ".join(str(counts[c][x]) for x in ["R","S","P","H","-"])+f" | {sum(1 for _,x in missing if x==c)} |")
    lines += ["","## Unassessed pairs",""]+[f"- {m}: {categories[c]}" for m,c in missing]
    if not missing: lines.append("All municipality/category pairs have an assessment.")
    lines += ["","## Metadata warnings",""]+([f"- {w}" for w in warnings] or ["No metadata warnings."])
    lines += ["","## Interpretation","","Evidence codes describe recorded evidence type. They do not certify truth, completeness, current operation, legal reuse or product readiness. An unassessed pair is not evidence of absence.",""]
    return "\n".join(lines)

def make_result(data, profile, command):
    errors,warnings = validate(data,profile)
    findings = [Finding("research.register.invalid","error",x) for x in errors]+[Finding("research.metadata.incomplete","warning",x) for x in warnings]
    total = len(profile["administrative_units"])*len(profile["categories"])
    return AuditResult("research",command,{"profile":profile["profile_id"],"region":profile["region"],"administrative_units":len(profile["administrative_units"]),"categories":len(profile["categories"]),"coverage_pairs":total},findings,{"sources":len(data.get("sources",[])),"assessments":len(data.get("assessments",[])),"unassessed_pairs":len(gaps(data,profile))})

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest="command",required=True)
    for name in ["validate","coverage","matrix","report"]:
        p=sub.add_parser(name); p.add_argument("--register",required=True); p.add_argument("--profile")
        if name in {"matrix","report"}: p.add_argument("--output",required=True)
    args=parser.parse_args(argv)
    try: data=load(args.register); profile=profile_for_register(data,args.profile)
    except (RegisterError,ProfileError) as exc: print(f"ERROR: {exc}",file=sys.stderr); return 1
    errors,warnings=validate(data,profile)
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
        for m,c in gaps(data,profile): print(f"{m}\t{c}")
        print(f"Unassessed pairs: {len(gaps(data,profile))} / {len(profile['administrative_units'])*len(profile['categories'])}")
    else:
        output=Path(args.output); output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(render_matrix(data,profile) if args.command=="matrix" else render_report(data,warnings,profile),encoding="utf-8")
        print(f"Wrote {output}")
    return 0

def cli_main(argv=None):
    parser=argparse.ArgumentParser(prog="python -m cmr_audit",description="CMR shared audit toolkit")
    parser.add_argument("--version",action="version",version=__version__)
    sub=parser.add_subparsers(dest="toolkit",required=True)
    research=sub.add_parser("research",help="Research register and coverage checks")
    commands=research.add_subparsers(dest="command",required=True)
    for name in ["validate","coverage","matrix","report"]:
        p=commands.add_parser(name); p.add_argument("--profile",required=True); p.add_argument("--register",required=True); p.add_argument("--format",choices=["text","json"],default="text")
        if name in {"matrix","report"}: p.add_argument("--output",required=True)
    args=parser.parse_args(argv)
    if args.format=="text":
        forwarded=[args.command,"--profile",args.profile,"--register",args.register]
        if hasattr(args,"output"): forwarded += ["--output",args.output]
        return main(forwarded)
    try: data=load(args.register); profile=profile_for_register(data,args.profile)
    except (RegisterError,ProfileError) as exc: print(str(exc),file=sys.stderr); return 1
    result=make_result(data,profile,args.command)
    if not result.errors and args.command=="coverage":
        result.summary["unassessed"]=[{"administrative_unit":m,"category":c} for m,c in gaps(data,profile)]
    if not result.errors and args.command in {"matrix","report"}:
        output=Path(args.output); output.parent.mkdir(parents=True,exist_ok=True)
        content=render_matrix(data,profile) if args.command=="matrix" else render_report(data,[x.message for x in result.warnings],profile)
        output.write_text(content,encoding="utf-8"); result.outputs.append(str(output))
    print(render_json(result),end="")
    return 1 if result.errors else 0
