"""Serveur stdio fictif pour les essais de dialogue."""
import json
import sys
import time


def send(**message):
    print(json.dumps(message), flush=True)


def receive(method):
    obj = json.loads(input())
    assert obj["method"] == method
    return obj


def reply(request, **result):
    send(id=request["id"], result=result)


def event(method, **params):
    send(method=method, params=dict(threadId="local", **params))


def finish(turn, status, items):
    event("turn/completed", turn=dict(id=turn, status=status, items=items,
                                      durationMs=0 if status == "completed" else None))


assert sys.argv[1:] == ["app-server", "--listen", "stdio://"]
reply(receive("initialize"))
receive("initialized")
reply(receive("model/list"), data=[dict(model="demo", isDefault=True)])
start = receive("thread/start")
assert start["params"]["model"] == "demo"
assert start["params"]["ephemeral"] and start["params"]["sandbox"] == "read-only"
assert start["params"]["approvalPolicy"] == "never"
reply(start, thread={"id": "local"})
for number, line in enumerate(sys.stdin, 1):
    req = json.loads(line)
    assert req["method"] == "turn/start"
    assert req["params"]["threadId"] == "local"
    text = req["params"]["input"][0]["text"]
    turn = str(number)
    if text == "/error":
        send(id=req["id"], error=dict(code=-1, message="secret"))
        continue
    reply(req, turn=dict(id=turn, status="inProgress", items=[]))
    if text == "/disconnect":
        break
    if text == "/approval":
        send(id=70, method="item/commandExecution/requestApproval", params={})
        assert "error" in json.loads(input())
        break
    if text in ("/wait", "/timeout"):
        cancel = receive("turn/interrupt")
        assert cancel["params"] == dict(threadId="local", turnId=turn)
        reply(cancel)
        if text == "/wait":
            finish(turn, "interrupted", [])
        continue
    if text == "/slow":
        time.sleep(0.15)
    item = dict(id="a", type="agentMessage", phase="final_answer",
                text=f"{number} — {text}")
    if text.startswith("CODEX_BRIDGE_QUALITY_V1\n"):
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from quality_simulator import simulate
        item["text"] = simulate(text)
    noise = dict(item, id="b", text="secret")
    event("item/completed", turnId="old", item=noise)
    send(method="item/completed", params=dict(threadId="other", turnId=turn, item=noise))
    event("item/completed", turnId=turn, item=dict(noise, phase="commentary"))
    event("item/agentMessage/delta", turnId=turn, delta="secret")
    items = [] if text == "/empty" else [item]
    if items and text != "/snapshot":
        for _ in range(2):
            event("item/completed", turnId=turn, item=item)
    for _ in range(2):
        finish(turn, "completed", [] if text == "/events" else items)
