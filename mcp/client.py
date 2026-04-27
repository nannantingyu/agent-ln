import requests
from config import MCP_SERVERS

def call_mcp(tool: str, args: dict):

    if tool == "mcp.ai.summarize":
        return requests.post(
            MCP_SERVERS["ai"] + "/summarize",
            json=args
        ).json()

    if tool == "mcp.web.fetch":
        return requests.get(
            MCP_SERVERS["web"] + "/fetch",
            params=args
        ).text

    if tool == "mcp.file.list":
        return requests.get(
            MCP_SERVERS["file"] + "/list",
            params=args
        ).json()