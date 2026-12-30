import copy, json, subprocess, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from research_audit import CATEGORIES,MUNICIPALITIES,gaps,render_matrix,validate

def reg(): return {"schema_version":1,"region":"AML","municipalities":list(MUNICIPALITIES),"categories":[{"id":k,"name":v} for k,v in CATEGORIES.items()],"sources":[],"assessments":[]}
class Tests(unittest.TestCase):
 def test_empty_template_is_valid_and_unassessed(self):
  d=reg(); self.assertEqual(validate(d)[0],[]); self.assertEqual(len(gaps(d)),198)
 def test_valid_source_assessment_pair(self):
  d=reg(); d["sources"]=[{"id":"lisboa-toilets","title":"Toilets","publisher":"Lisboa","url":"https://example.org/data","municipalities":["Lisboa"],"categories":["toilets"],"source_type":"dataset","checked_on":"2026-12-30","licence":{"status":"open","name":"CC0"},"resource_id":"layer-1","crs":"EPSG:4326","feature_date_start":"2026-01-01"}]
  d["assessments"]=[{"municipality":"Lisboa","category":"toilets","evidence":["R"],"source_ids":["lisboa-toilets"],"reviewed_on":"2026-12-30","search_scope":"Official municipal catalogue and exact dataset record."}]
  self.assertEqual(validate(d)[0],[]); self.assertEqual(len(gaps(d)),197)
 def test_duplicate_assessment_rejected(self):
  d=reg(); a={"municipality":"Lisboa","category":"toilets","evidence":["-"],"source_ids":[],"reviewed_on":"2026-12-30","search_scope":"Official portal searched."}; d["assessments"]=[a,copy.deepcopy(a)]
  self.assertTrue(any("Duplicate assessment" in e for e in validate(d)[0]))
 def test_positive_evidence_requires_source(self):
  d=reg(); d["assessments"]=[{"municipality":"Lisboa","category":"toilets","evidence":["R"],"source_ids":[],"reviewed_on":"2026-12-30","search_scope":"Official record inspected."}]
  self.assertTrue(any("positive evidence requires" in e for e in validate(d)[0]))
 def test_multiple_evidence_codes_are_preserved(self):
  d=reg(); d["sources"]=[{"id":"lisboa-toilets","title":"Toilets","publisher":"Lisboa","url":"https://example.org/data","municipalities":["Lisboa"],"categories":["toilets"],"source_type":"dataset","checked_on":"2026-12-30","licence":{"status":"open","name":"CC0"},"resource_id":"layer-1","crs":"EPSG:4326","feature_date_start":"2026-01-01"}]
  d["assessments"]=[{"municipality":"Lisboa","category":"toilets","evidence":["P","H"],"source_ids":["lisboa-toilets"],"reviewed_on":"2026-12-30","search_scope":"Municipal sources and dated reports reviewed."}]
  self.assertEqual(validate(d)[0],[]); self.assertIn("| P/H |",render_matrix(d))
 def test_malformed_evidence_type_is_rejected_without_crashing(self):
  d=reg(); d["assessments"]=[{"municipality":"Lisboa","category":"toilets","evidence":{},"source_ids":[],"reviewed_on":"2026-12-30","search_scope":"Search performed."}]
  self.assertTrue(validate(d)[0])
 def test_matrix_marks_unassessed(self):
  text=render_matrix(reg()); self.assertIn("Not assessed",text); self.assertIn("Emergency and safety",text)

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "data" / "research" / "aml-register.template.json"

class ResearchCliCompatibilityTests(unittest.TestCase):
 def run_script(self, script, *args):
  return subprocess.run([sys.executable, str(ROOT / "scripts" / script), *map(str,args)],
                        cwd=ROOT, capture_output=True, text=True, check=False)

 def test_validate_wrapper_preserves_empty_register_summary(self):
  result=self.run_script("validate_sources.py","--register",TEMPLATE)
  self.assertEqual(result.returncode,0,result.stderr)
  self.assertIn("Sources: 0; assessments: 0; errors: 0; warnings: 0",result.stdout)

 def test_coverage_wrapper_reports_all_198_pairs(self):
  result=self.run_script("check_coverage.py","--register",TEMPLATE)
  self.assertEqual(result.returncode,0,result.stderr)
  self.assertIn("Unassessed pairs: 198 / 198",result.stdout)
  self.assertIn("Alcochete\ttoilets",result.stdout)

 def test_matrix_wrapper_writes_draft_matrix(self):
  with tempfile.TemporaryDirectory() as tmp:
   output=Path(tmp)/"matrix.md"
   result=self.run_script("generate_matrix.py","--register",TEMPLATE,"--output",output)
   self.assertEqual(result.returncode,0,result.stderr)
   content=output.read_text(encoding="utf-8")
   self.assertIn("# Generated AML Research Coverage Matrix",content)
   self.assertIn("Not assessed",content)
   self.assertIn("Emergency and safety",content)

 def test_report_wrapper_writes_198_pair_report(self):
  with tempfile.TemporaryDirectory() as tmp:
   output=Path(tmp)/"report.md"
   result=self.run_script("generate_audit_report.py","--register",TEMPLATE,"--output",output)
   self.assertEqual(result.returncode,0,result.stderr)
   content=output.read_text(encoding="utf-8")
   self.assertIn("# AML Research Audit Report",content)
   self.assertIn("- Assessments: 0 / 198",content)
   self.assertIn("- Unassessed pairs: 198",content)

 def test_invalid_json_returns_nonzero_without_traceback(self):
  with tempfile.TemporaryDirectory() as tmp:
   invalid=Path(tmp)/"invalid.json"
   invalid.write_text("{invalid",encoding="utf-8")
   result=self.run_script("validate_sources.py","--register",invalid)
   self.assertEqual(result.returncode,1)
   self.assertIn("ERROR: Invalid JSON",result.stderr)
   self.assertNotIn("Traceback",result.stderr)

 def test_invalid_register_blocks_derived_outputs(self):
  with tempfile.TemporaryDirectory() as tmp:
   invalid=Path(tmp)/"invalid.json"
   invalid.write_text(json.dumps({"schema_version":1}),encoding="utf-8")
   output=Path(tmp)/"matrix.md"
   result=self.run_script("generate_matrix.py","--register",invalid,"--output",output)
   self.assertEqual(result.returncode,1)
   self.assertIn("Register has validation errors",result.stderr)
   self.assertFalse(output.exists())


class ResearchMetadataDateTests(unittest.TestCase):
    def make_source(self, source_type, **extra):
        source = {
            "id": "test-source", "title": "Test", "publisher": "Publisher",
            "url": "https://example.org/source", "municipalities": ["Lisboa"],
            "categories": ["toilets"], "source_type": source_type,
            "checked_on": "2026-12-30",
            "licence": {"status": "not_applicable"},
            "resource_id": "record-1", "crs": "not_applicable",
            "operational_status": "not_applicable",
        }
        source.update(extra)
        return source

    def test_non_geospatial_document_does_not_require_feature_date(self):
        data = reg()
        data["sources"] = [self.make_source("document", document_date="2026-12-01")]
        errors, warnings = validate(data)
        self.assertEqual(errors, [])
        self.assertFalse(any("feature date unknown" in warning for warning in warnings))

    def test_geospatial_dataset_without_feature_date_warns(self):
        data = reg()
        data["sources"] = [self.make_source("dataset")]
        errors, warnings = validate(data)
        self.assertEqual(errors, [])
        self.assertTrue(any("feature date unknown" in warning for warning in warnings))

    def test_invalid_document_date_is_rejected(self):
        data = reg()
        data["sources"] = [self.make_source("document", document_date="2026-19-40")]
        errors, _ = validate(data)
        self.assertTrue(any("document_date must use YYYY-MM-DD" in error for error in errors))

if __name__=="__main__": unittest.main()
