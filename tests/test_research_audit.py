import copy,sys,unittest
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
if __name__=="__main__": unittest.main()
