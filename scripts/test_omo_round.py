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

    def test_capacity_gate(self):
        from urllib.error import HTTPError
        from io import BytesIO
        def full(op, **kw):
            if op=="chat_say":
                self.calls.append(op)
                raise HTTPError("",429,"",{},BytesIO(b"32 explorations run in this VM private"))
            return self.api(op, **kw)
        self.plan["jobs"].append(dict(self.plan["jobs"][0],track="B"))
        self.assertFalse(r.run_round(35,self.plan,3,2,lambda:full))
        summary=r.read(self.root/"results/round_35_summary.md")
        self.assertIn("capacity exhausted",summary)
        self.assertIn("DEFERRED",summary)
        self.assertNotIn("private",summary)
        self.assertEqual(self.calls.count("chat_say"),1)
        self.events=[dict(seq=1,kind="message_sent_now")]
        self.assertFalse(r.run_round(35,self.plan,3,2,lambda:full))
        self.assertEqual(self.calls.count("chat_say"),2)
        self.assertEqual(self.calls.count("chat_create"),2)
        self.assertNotIn("ACTIVE",r.read(self.root/"results/round_35_summary.md"))

    def test_release_guards(self):
        from omo_slots import release
        for mode, expected in [("idle","released"),("queued","held-queue"),
                               ("changed","held-history"),("inactive","inactive"),
                               ("raced","held-queue"),("delay","pending"),
                               ("wrong-model","error")]:
            with self.subTest(mode=mode):
                calls=[]
                def rpc(op, **kw):
                    calls.append(op)
                    if op=="sessions.list":
                        live=mode!="inactive" and ("sessions.stop" not in calls or mode=="delay")
                        return dict(sessions=[dict(project="p",name="s",live=live,
                                          model="other" if mode=="wrong-model" else "m")])
                    if op=="conversation.queue":
                        queued=mode=="queued" or (mode=="raced" and calls.count(op)==2)
                        return dict(messages=[{}] if queued else [])
                    if op=="conversation.history":
                        return dict(has_more=False,records=[dict(seq=7,
                            kind="user" if mode=="changed" else "turn_complete")])
                    self.assertEqual(op,"sessions.stop")
                if expected=="error":
                    with self.assertRaises(ValueError):
                        release(rpc,"p","s",7,"m")
                else:
                    self.assertEqual(release(rpc,"p","s",7,"m"),expected)
                self.assertEqual(calls.count("sessions.stop"),int(mode in ("idle","delay")))

    def test_archive_before_release(self):
        from unittest.mock import Mock
        api=Mock()
        folder=self.root/"results/round_35"
        rows={"Round 35A":{"fixture"}}
        def sweep():
            r.sweep(35,self.plan["jobs"],folder,api,rows)
        state=dict(state="DONE",seq=6,attempted=True)
        r.write(folder/"A.json",json.dumps(state))
        sweep()
        api.release.assert_not_called()
        r.write(folder/"A.md","answer")
        api.release.side_effect=[ConnectionError("private"),"released"]
        sweep()
        self.assertEqual(r.read(folder/"A.slot"),"retry-ConnectionError")
        sweep()
        sweep()
        self.assertEqual(api.release.call_count,2)
        self.assertEqual(json.loads(r.read(folder/"A.json")),state)

    def test_no_alert_during_concurrent_send(self):
        from wave37 import confirmed_hold
        for note in ("create pending", "delivery pending"):
            self.assertFalse(confirmed_hold(dict(state="UNKNOWN_SEND", note=note)))
        self.assertTrue(confirmed_hold(dict(state="UNKNOWN_SEND", note="TimeoutError")))
        self.assertTrue(confirmed_hold(dict(state="START_BLOCKED")))
        self.assertFalse(confirmed_hold(dict(state="SUBMITTED")))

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
