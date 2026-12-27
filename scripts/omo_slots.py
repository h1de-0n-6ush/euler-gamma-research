"""Stop only a finished, archived, idle single-turn OMO process. No chat deletion."""
import itertools
import json
import urllib.parse
from contextlib import closing


def release(request, project, session, seq, model):
    target = dict(project=project, session=session)

    def live():
        page = {}
        matches = []
        while True:
            data = request("sessions.list", **page)
            matches.extend(row for row in data["sessions"]
                           if row["project"] == project and row["name"] == session)
            if not data.get("next"):
                break
            page = {"after": data["next"]}
        if len(matches) != 1:
            raise ValueError("ambiguous or absent process")
        row = matches[0]
        if row["live"] is False:
            return False
        if row["live"] is not True or row["model"] != model:
            raise ValueError("unexpected process")
        return True

    if not live():
        return "inactive"
    if request("conversation.queue", **target)["messages"] != []:
        return "held-queue"
    tail = request("conversation.history", **target, after_seq=seq-1)
    events = tail["records"]
    if (tail["has_more"] or len(events) != 1 or events[0]["seq"] != seq
            or events[0]["kind"] != "turn_complete"):
        return "held-history"
    if request("conversation.queue", **target)["messages"] != []:
        return "held-queue"
    request("sessions.stop", **target)
    return "pending" if live() else "released"


def runtime_release(omo, key, team, project, session, seq, model):
    import websocket
    # Use the same attach protocol as the platform client. Never log WS exceptions.
    _, opened = omo.call_post(key, "open", dict(team=team, version="0.73.0",
                              ipc_version=1, ticket=True, wake=False), timeout=20)
    if opened["state"] != "ready":
        return "offline"
    url = ("wss://os.openmathmodel.org/v1/runtime/" +
           urllib.parse.quote(opened["environment"], safe="") + "?ticket=" +
           urllib.parse.quote(opened["ticket"], safe=""))
    with closing(websocket.create_connection(url, timeout=15, redirect_limit=0,
                 subprotocols=["agent-vm-runtime-v1"])) as ws:
        def send(msg):
            ws.send_binary((json.dumps(msg)+"\n").encode())
        send(dict(nucleus_key=key))
        ids = itertools.count(1)
        scope = {}

        def request(op, **args):
            number = next(ids)
            send(dict(op=op, id=number, **scope, **args))
            buf = bytearray()
            while b"\n" not in buf:
                chunk = ws.recv()
                if not chunk or not isinstance(chunk, bytes) or len(buf)+len(chunk)>16777216:
                    raise ConnectionError("invalid runtime response")
                buf.extend(chunk)
            reply = json.loads(buf)
            if reply["id"] != number or "ok" not in reply:
                raise ConnectionError("runtime refused request")
            return reply["ok"]

        page = {}
        while True:
            result = request("projects.list", **page)
            if any(x["name"] == project for x in result["projects"]):
                break
            if not result.get("next"):
                scope["within"] = project
                break
            page = {"after": result["next"]}
        return release(request, project, session, seq, model)
