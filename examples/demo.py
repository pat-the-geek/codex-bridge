"""Simule le serveur stdio avec des données fictives, sans accès à Codex."""
import json
import sys


def receive(method):
    request = json.loads(input())
    if request["method"] != method:
        raise ValueError("Méthode inattendue")
    return request


def emit(**message):
    print(json.dumps(message), flush=True)


if sys.argv[1:] != ["app-server", "--listen", "stdio://"]:
    sys.exit(2)
init = receive("initialize")
emit(id=init["id"], result={})
receive("initialized")
query = json.loads(input())
if query["method"] == "thread/list":
    emit(id=query["id"], result={"data": [{"id": "demo", "updatedAt": 100}]})
    sys.exit()
params = query["params"]
scenario = params.pop("threadId")
if query["method"] != "thread/turns/list" or params != {
    "limit": 1, "sortDirection": "desc", "itemsView": "full"
}:
    sys.exit(3)
emit(method="progress", params={})
emit(id=999, result={})
if scenario == "closed":
    sys.exit()
if scenario == "error":
    emit(id=query["id"], error={"code": -1, "message": "contenu masqué"})
elif scenario == "empty":
    emit(id=query["id"], result={"data": []})
elif scenario in ("interrupted", "missing", "zero"):
    turn = {"status": "interrupted", "items": []}
    if scenario != "missing":
        turn["durationMs"] = 0 if scenario == "zero" else None
    emit(id=query["id"], result={"data": [turn]})
else:
    draft = "x" * (128 * 1024) if scenario == "large" else "brouillon"
    items = [
        {"type": "agentMessage", "phase": "commentary", "text": draft},
        {"type": "userMessage", "phase": "final_answer", "text": "question"},
        {"type": "agentMessage", "phase": "final_answer", "text": "BRIDGE_OK"},
    ]
    emit(id=query["id"], result={"data": [
        {"status": "completed", "durationMs": 1250, "items": items}]})
