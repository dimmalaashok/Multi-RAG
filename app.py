import logging
import sys
import time
import uuid

from graph.main_graph import app
from graph.turn_input import build_turn_input

for name in ("httpx", "httpx2"):
    logging.getLogger(name).setLevel(logging.WARNING)

question = " ".join(sys.argv[1:]) or "How many days of annual leave do employees get?"

config = {"configurable": {"thread_id": str(uuid.uuid4())}}
began = time.time()
result = app.invoke(build_turn_input(question), config=config)

steps = " > ".join(e.get("node", "?") for e in result.get("trace_log", []))
rewrites = [e for e in result.get("node_trace", []) if e.get("node") == "query_rewrite"]

print("Question:", question)
print("Steps:   ", steps)
print("Mode:    ", result.get("mode"), "| retries:", result.get("retries"),
      "| confidence:", result.get("confidence"),
      "| time: %.1fs" % (time.time() - began))
for task in result.get("tasks", []):
    print("Task:    ", task.domain, "->", task.query)
for entry in rewrites:
    print("Rewrite: ", entry.get("old_query"), "->", entry.get("new_query"))
print()
print(result["answer"])