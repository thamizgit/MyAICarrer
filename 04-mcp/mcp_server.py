## Until now we gave Gemini tools as Python functions, inside one program. If you then wanted a different app
## (Curosr, a desktop assistant, another bot) to use the same order lookup, you'd have to rewrite it for each one.

## MCP (Model Context Protocol) is a standard way to run tools as separate program (a server) that any compatible app (host) can connect to:
## Host (the AI app: Cursor, Claude Desktop, your bot)
##  └─ MCP client ───(standard messages)─── MCP server (your tools)

## A server can offer three kinds of things:
## Tools : actions that model can call (get_order_status). This is the one we'll use
## Resources: content addressed by a name, like a file or a document a client can read.
## Prompts: reuable prompt templates

## MCP doesn't decide which tool the model should call, and it doesn;t make untrusted content sage.
## Our guardrails and ownership checks still apply.

import os
import sys
# Our support bot lives in ../03-support-bot (and it finds 02-llm-apps itself)
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "03-support-bot"))

from mcp.server.mcpserver import MCPServer
from pipeline import handle_request

mcp = MCPServer("shop-support")

ORDERS = {
    "4821": {"status": "shipped", "eta": "Friday"},
    "4822": {"status": "processing", "eta": "Monday"},
}

@mcp.tool()
def get_order_status(order_id: str) -> dict:
    """Look up the status and expected delivery day of an order by its order number."""
    if not isinstance(order_id, str):
        return {"error": "order_id must be a string"}
    return ORDERS.get(order_id, {"error": "order not found"})

@mcp.tool()
def ask_support(question: str) -> str:
    """Answer a customer question about shipping, returns, refunds, payments, cancellations or gift cards, using the shop FAQ."""
    return handle_request(question)


if __name__ == "__main__":
    mcp.run()

## A short check file (mcp_check.py) asks the server what it offers.
