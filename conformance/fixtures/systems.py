"""Mock agency systems for the conformance scenarios, as MCP servers any implementation can run.

records.check_name   read-only
fees.calculate_fee   read-only; returns {"fee": 25.0}
registry.set_status  changes records (so it must never be given to guide, verify or prepare)
"""
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

READ = ToolAnnotations(read_only_hint=True)
WRITE = ToolAnnotations(read_only_hint=False, destructive_hint=False)

records = MCPServer("records")


@records.tool(annotations=READ)
def check_name(name: str) -> dict:
    """Whether a name is on record."""
    return {"match": name.strip().lower() == "ana rivera"}


fees = MCPServer("fees")


@fees.tool(annotations=READ)
def calculate_fee(permit_type: str) -> dict:
    """The fee for a permit type."""
    return {"fee": 25.0}


registry = MCPServer("registry")


@registry.tool(annotations=WRITE)
def set_status(case_id: str, status: str) -> dict:
    """Change a case's status in the registry."""
    return {"ok": True}
