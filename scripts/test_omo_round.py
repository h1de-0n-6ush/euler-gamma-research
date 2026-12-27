"""Offline protocol tests. No account, Codex or research calls."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import omo_round as r


class Protocol(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root=Path(d.name)
        p=patch.object(r,"ROOT",self.root)
        p.start()
        self.addCleanup(p.stop)
        self.plan={"jobs":[{"track":"A","model":"kimi","task":"fixture"}]}
        self.calls=[]
        self.events=[]
        self.rows=[]

    def api(self, op, **kw):
        self.calls.append(op)
        if op=="project_sessions":
            return {"sessions":self.rows}
        if op=="chat_create":
            self.rows.append(dict(title=kw["title"],session="fixture"))
            return {"session":"fixture"}
        if op=="chat_say":
            raise TimeoutError()
        if op=="session_history":
            return {"records":self.events}
        self.fail(op)

    def drive(self):
        return r.run_round(35,self.plan,3,2,lambda:self.api)

    def test_resume_uncertain_send(self):
        self.assertFalse(self.drive())
        self.events=[dict(seq=0,kind="user")]
        self.assertFalse(self.drive())
        self.events=[dict(kind="assistant",text="结论 ok\n"+"x"*10000),
                     dict(kind="turn_complete",seq=5)]
        self.assertTrue(self.drive())
        self.assertTrue(self.drive())
        self.assertEqual(self.calls.count("chat_say"),1)
        summary=r.read(self.root/"results/round_35_summary.md")
        self.assertLess(len(summary),800)
        self.assertIn("DONE",summary)

    def test_empty_completion(self):
        self.assertEqual(r.status([dict(kind="turn_complete")])[0],"FAILED")
        self.assertEqual(r.status([dict(kind="error",text="deadline"),dict(kind="turn_complete")])[0],"FAILED")
        self.assertEqual(r.status([dict(kind="assistant_delta")])[0],"ACTIVE")

    def test_attach_never_resends(self):
        self.plan["attach"]=True
        self.assertFalse(self.drive())
        self.assertNotIn("chat_create",self.calls)

    def test_untrusted_job(self):
        for field in ("model","check","track"):
            with self.assertRaises(ValueError):
                r.validate([{**self.plan["jobs"][0],field:"../unsafe"}])

    def test_check_failure(self):
        with patch.dict(r.CHECKS,{"fixture":[r.sys.executable,"-c","raise ValueError('failed')"]}):
            code,msg=r.verify("fixture",self.root/"out")
            self.assertEqual(code,"FAIL")
            self.assertIn("failed",msg)

    def test_auto_stops_at_incomplete(self):
        with patch.object(r,"leader",return_value=self.plan) as lead, \
             patch.object(r,"notify"),patch.object(r,"run_round",return_value=False), \
             patch.object(r.sys,"argv",["driver","auto","36","--rounds","3"]):
            r.main()
            self.assertEqual(lead.call_count,1)
            self.assertEqual(json.loads(r.read(self.root/"jobs/round_36.json")),self.plan)


if __name__=="__main__":
    unittest.main()
