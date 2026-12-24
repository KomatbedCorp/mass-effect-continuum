import json
import tempfile
import unittest
from pathlib import Path
from tools.check_continuity import validate

class ContinuityTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        (self.root/"data").mkdir()
        self.put("world-states",{"ending":["destroy","control"]})
        for name in ("sources","claims","timeline","characters","mysteries"):
            self.put(name,[])
        self.put("claims",[{"id":"CLM-A","kind":"F","statement":"Proposed event","uncertainty":"Draft","status":"proposed","source_ids":[],"conditions":{}}])
    def tearDown(self):
        self.temp.cleanup()
    def put(self,name,value):
        (self.root/"data"/f"{name}.json").write_text(json.dumps(value),encoding="utf-8")
    def event(self,key,start,end,deps=None,conditions=None):
        return {"id":key,"title":key,"start_year":start,"end_year":end,"status":"proposed","depends_on":deps or [],"claim_ids":["CLM-A"],"conditions":conditions or {}}
    def test_baseline(self):
        self.assertEqual(validate(self.root),[])
    def test_duplicate(self):
        x=self.event("EVT-A",1,2)
        self.put("timeline",[x,x])
        self.assertTrue(any("duplicate" in e for e in validate(self.root)))
    def test_missing_dependency(self):
        self.put("timeline",[self.event("EVT-A",1,2,["EVT-B"])])
        self.assertTrue(any("unknown depends_on" in e for e in validate(self.root)))
    def test_time(self):
        self.put("timeline",[self.event("EVT-A",1,5),self.event("EVT-B",3,6,["EVT-A"])])
        self.assertTrue(any("starts before" in e for e in validate(self.root)))
    def test_variant(self):
        self.put("timeline",[self.event("EVT-A",1,2,conditions={"ending":"destroy"}),self.event("EVT-B",3,4,["EVT-A"],{"ending":"control"})])
        self.assertTrue(any("conditions do not imply" in e for e in validate(self.root)))
    def test_cycle(self):
        self.put("timeline",[self.event("EVT-A",None,None,["EVT-B"]),self.event("EVT-B",None,None,["EVT-A"])])
        self.assertTrue(any("cycle" in e for e in validate(self.root)))
    def test_death(self):
        self.put("characters",[{"id":"CHR-A","name":"A","status":"proposed","conditions":{},"states":[{"year":1,"life":"dead","conditions":{},"claim_ids":["CLM-A"]},{"year":2,"life":"alive","conditions":{},"claim_ids":["CLM-A"]}]}])
        self.assertTrue(any("after death" in e for e in validate(self.root)))
    def test_different_variants(self):
        self.put("characters",[{"id":"CHR-A","name":"A","status":"proposed","conditions":{},"states":[{"year":1,"life":"dead","conditions":{"ending":"destroy"},"claim_ids":["CLM-A"]},{"year":2,"life":"alive","conditions":{"ending":"control"},"claim_ids":["CLM-A"]}]}])
        self.assertEqual(validate(self.root),[])
    def test_canon_source(self):
        self.put("claims",[{"id":"CLM-A","kind":"K","statement":"Unsupported","source_ids":[],"status":"proposed","conditions":{}}])
        self.assertTrue(any("source" in e for e in validate(self.root)))
