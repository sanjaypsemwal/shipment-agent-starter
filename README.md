# Shipment Agent Starter (Python + Spring Boot)

A production-ready starter to build a retrieval-grounded shipment-tracking agent: FastAPI agent service with tool allowlisting, schema-validated actions, TF‑IDF retrieval over your docs, a mock order-status tool, eval harness, Dockerfile, and a Spring Boot client that calls the agent.

## Architecture

```
User → Spring Boot API (Java) → Agent Service (FastAPI, Python)
                                    ├── Tool: get_order_status(order_id)
                                    └── Tool: rag_search(query) over local docs
```

- Agent loop follows **Plan → Act → Reflect** with a **hard step cap**.
- **Allowlisted tools** with **JSON schema validation**.
- **Grounded answers**: the agent must cite passages returned by `rag_search`.
- **Deterministic fallback**: if no LLM key, a heuristic model runs end‑to‑end for demo.

## Quickstart

### 1) Python Agent

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r agent_service/requirements.txt
# (Optional) export OPENAI_API_KEY=...  # or leave unset to use heuristic model
python agent_service/rag.py --rebuild-index
uvicorn agent_service.app:app --reload --port 8000
```

### 2) Spring Boot Client

```bash
cd shipment-agent-client
./mvnw spring-boot:run
```

Test:
```bash
curl 'http://localhost:8080/orders/ORD-1001/ask?q=Where is my package and ETA?'
```

### 3) Docker (optional)
```bash
docker build -t shipment-agent:latest agent_service
docker run -p 8000:8000 -e OPENAI_API_KEY=$OPENAI_API_KEY shipment-agent:latest
```

## File tree

```
.
├── README.md
├── data/
│   ├── docs/
│   │   ├── policies.md
│   │   ├── carriers.md
│   │   └── faq.md
│   └── orders.json
├── agent_service/
│   ├── app.py
│   ├── policy.py
│   ├── tools.py
│   ├── rag.py
│   ├── schemas.py
│   ├── eval.py
│   ├── requirements.txt
│   └── Dockerfile
└── shipment-agent-client/
    ├── pom.xml
    └── src/main/java/com/example/agentclient/
        ├── AgentClientApplication.java
        ├── AgentClient.java
        └── OrderController.java
```

## Security & Ops Notes

- Tools are **allowlisted** in `agent_service/tools.py`.
- Output JSON is validated by Pydantic models.
- Step cap defaults to **5**; adjustable per request.
- Logs: FastAPI/uvicorn stdout; add OpenTelemetry as needed.
- Secrets: use env vars; the demo runs without any external keys.

## Extending this starter

- Replace `HeuristicModel` with your LLM provider wrapper (JSON output mode or function-calling).
- Swap TF‑IDF with hybrid retrieval (BM25 + embeddings) and add re‑ranking.
- Add more tools (e.g., carrier APIs: UPS/FedEx/USPS) with strict JSON schemas and auth scopes.
- Implement per-tenant indices and auth.
- Add evals: expand `eval.py` with golden tasks and assertions on fields.

## Example queries to try

- Where is my package and when will it arrive?
- Why can "In transit" last for 2 days without scans?
- Status for ORD-1001?

## Troubleshooting

- **Order not found**: check `data/orders.json` or change the ID.
- **Index missing**: run `python agent_service/rag.py --rebuild-index`.
- **CORS**: add FastAPI middleware if calling from a browser UI.
