"""Round-scoped loopback webhook. No credentials or research text in HTTP data."""
import argparse
import hmac
import http.client
import http.server
from pathlib import Path
import secrets
import shutil
import subprocess
import threading
import time
import uuid

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"results"


def deliver(number, event, thread):
    target = OUT/f"wake_{number}_{event}"
    try:
        target.mkdir()
    except FileExistsError:
        return (target/"accepted").exists()
    cli = shutil.which("t3.cmd") or shutil.which("t3")
    message = (f"[OMO local callback {number} {event}] "
               f"Run python scripts/omo_wake.py ack {number} {event} in euler-gamma-research. "
               "Read board and short summaries first. Follow rule 38. "
               "If review is active, do not poll or dispatch again. "
               "If finished, complete the requested research audit, bilingual reports, verification and GitHub publication. "
               "If blocked, diagnose without resending uncertain tasks. Reply in Chinese.")
    if number==42:
        message=(f"[OMO local callback 42 {event}] Run python scripts/omo_wake.py ack 42 {event} in euler-gamma-research. Read board, compact summaries and check42 results first. Continue Round 42 in Chinese under rules 38-42. Explore means select only 1-2 directions passing all gates for 3-4 max fusion tasks (42S). Core means arrange 4-5 independent heterogeneous reviews (42R). Review means verify, archive bilingual reports and publish. Only Open Math OS, no further GLM, never wait for 42G or resend uncertain tasks. If blocked diagnose once.")
    if number==41:
        message=(f"[OMO local callback 41 {event}] Run python scripts/omo_wake.py ack 41 {event} in euler-gamma-research. Read board, compact summaries and check41 results first. Continue Round 41 in Chinese under rules 38-41. Explore means select only 1-2 directions passing all gates for 3-4 max fusion tasks (41S). Core means arrange 4-5 independent heterogeneous reviews (41R). Review means verify, archive bilingual reports and publish. Only Open Math OS, no further GLM, never wait for 41G or resend uncertain tasks. If blocked diagnose once.")
    if number==40:
        message=(f"[OMO local callback 40 {event}] Run python scripts/omo_wake.py ack 40 {event} in euler-gamma-research. Read board and summaries first. Explore means phase one ended, core means fusion ended, review means audit ended. Continue Round 40 via Open Math OS only, max effort, GLM simple tasks only. No uncertain resends. After review verify and publish bilingual report and strategic audit. Reply in Chinese.")
    if number==39:
        message=(f"[OMO local callback 39 {event}] Run python scripts/omo_wake.py ack 39 {event} in euler-gamma-research. "
                 "Read board and summaries first. Explore: organize targeted fusion then heterogeneous review via Open Math OS only, max effort, GLM simple tasks only. "
                 "Never duplicate or resend uncertain jobs. After review verify and publish bilingual Round 39. Reply in Chinese.")
    if number==38:
        message=(f"[OMO local callback 38 {event}] Run python scripts/omo_wake.py ack 38 {event} in euler-gamma-research. "
                 "Read board and summaries first. explore means first wave ended, continue M1-M6 and arrange targeted heterogeneous Open Math OS review. "
                 "Review means 38R only, 38U is already queued, never duplicate. For blocked or audit_hold diagnose once, no uncertain resends. finalZ means read 38Z summary and finalize bilingual reports and push. After final38 read 38R and 38U summaries, verify and publish bilingual Round 38. Reply in Chinese.")
    if number==37:
        message = (f"[OMO local callback 37 {event}] Run python scripts/omo_wake.py ack 37 {event} in euler-gamma-research. "
                   "Read state/board.md and short summaries only first. Follow rule 38. "
                   "core means review promising A/C now, other tracks keep running. "
                   "explore means phase one ended. Check failures and start targeted fusion then heterogeneous review via Open Math OS only. "
                   "Never resend uncertain jobs or duplicate a stage. For blocked diagnose once. "
                   "final37 means read 37, 37S and 37R summaries then audit and publish bilingual Round 37, verification and GitHub. For hold or stage_error diagnose without resending. Reply in Chinese.")
    try:
        result = subprocess.run([cli,"thread","send",str(uuid.UUID(thread)),"-"],
            input=message.encode(),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=45)
        if result.returncode:
            raise RuntimeError("send failed")
    except Exception as exc:
        (target/"uncertain").write_text(type(exc).__name__)
        return False
    (target/"accepted").touch()
    return True


def post(number,event,thread):
    token = secrets.token_hex(32)
    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self,*args):
            pass
        def do_POST(self):
            if self.path!="/wake" or not hmac.compare_digest(self.headers.get("Authorization",""),token):
                self.send_error(403)
                return
            self.send_response(202 if deliver(number,event,thread) else 503)
            self.end_headers()
    with http.server.HTTPServer(("127.0.0.1",0),Handler) as server:
        worker=threading.Thread(target=server.serve_forever,daemon=True)
        worker.start()
        try:
            client=http.client.HTTPConnection(*server.server_address,timeout=55)
            client.request("POST","/wake",headers={"Authorization":token})
            status=client.getresponse().status
            client.close()
            print(event,status,flush=True)
            if status!=202:
                raise RuntimeError("Inspect receipt before retry")
        finally:
            server.shutdown()


def watch(number,thread):
    # Only the external OS worker watches the existing review driver.
    notice=OUT/"notice.txt"
    while True:
        text=notice.read_text(encoding="utf8").strip() if notice.exists() else ""
        summary=OUT/f"round_{number}R_summary.md"
        if text==f"Round {number} + {number}R summaries ready for review" and summary.exists():
            post(number,"review",thread)
            return
        if text.startswith((f"{number}R paused",f"Round {number} review blocked",f"Round {number} paused")):
            post(number,"blocked",thread)
            return
        time.sleep(45)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["watch","test","ack"])
    p.add_argument("number",type=int)
    p.add_argument("value")
    a=p.parse_args()
    if a.mode=="ack":
        if a.value not in ("review","test","blocked","supplement","core","explore","fusion_hold","audit_hold","finalZ","stage_error","final37","final38"):
            p.error("Unknown event")
        path=OUT/f"wake_{a.number}_{a.value}"
        (path/"ack").touch()
        print("callback acknowledged",a.value)
    elif a.mode=="test":
        post(a.number,"test",a.value)
    else:
        watch(a.number,a.value)
