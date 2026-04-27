from tools.local_tools import list_files, read_file, search_text
from tools.validators import validate
from mcp.client import call_mcp

class ToolRouter:

    def execute(self, tool, args):

        # local tools
        if tool == "list_files":
            validate(tool, args)
            return list_files(**args)

        if tool == "read_file":
            validate(tool, args)
            return read_file(**args)

        if tool == "search_text":
            validate(tool, args)
            return search_text(**args)

        # MCP tools
        if tool.startswith("mcp."):
            return call_mcp(tool, args)

        raise Exception("Unknown tool")