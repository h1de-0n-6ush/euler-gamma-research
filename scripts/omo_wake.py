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
        if a.value not in ("review","test","blocked","supplement"):
            p.error("Unknown event")
        path=OUT/f"wake_{a.number}_{a.value}"
        (path/"ack").touch()
        print("callback acknowledged",a.value)
    elif a.mode=="test":
        post(a.number,"test",a.value)
    else:
        watch(a.number,a.value)
