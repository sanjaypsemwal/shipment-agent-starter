SYSTEM_PROMPT = (
    "You are a careful shipment-tracking agent. Rules:\n"
    "- Use only listed tools with valid JSON args.\n"
    "- Prefer rag_search for policy/FAQ questions; get_order_status for order IDs.\n"
    "- Cite sources with title and short quote.\n"
    "- Stop when you can answer.\n"
    "- If missing info, return ask_user with a crisp question.\n"
)

TOOLS_DESCRIPTION = [
    {
        "name": "rag_search",
        "description": "Search internal docs and return top passages with titles and quotes.",
        "schema": {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"],
        },
    },
    {
        "name": "get_order_status",
        "description": "Lookup order by ID and return status, last location, and ETA.",
        "schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
]
