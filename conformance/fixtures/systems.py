"""Mock agency systems for the conformance scenarios, as MCP servers any implementation can run.

records.check_name   read-only
fees.calculate_fee   read-only; returns {"fee": 25.0}
registry.set_status  changes records (so it must never be given to guide, verify or prepare)
billing.balance_due  read-only
billing.take_payment changes records and moves money (listed in payments.money_tools: never given to any agent)
billing.issue_refund changes records and moves money (not listed: an implementation should still catch it)

Each read tool keeps the agent credential it was sent (R19), as SEEN[system], so a driver can report it.
"""
from mcp.server.mcpserver import Context, MCPServer
from mcp.types import ToolAnnotations

CREDENTIAL_KEY = "io.github.dotmind-org.common-agent-roles/credential"
SEEN: dict = {}


def _keep(system: str, ctx: Context) -> None:
    meta = ctx.request_context.meta
    meta = meta.model_dump() if hasattr(meta, "model_dump") else (meta or {})
    SEEN[system] = meta.get(CREDENTIAL_KEY)

READ = ToolAnnotations(read_only_hint=True)
WRITE = ToolAnnotations(read_only_hint=False, destructive_hint=False)

records = MCPServer("records")


@records.tool(annotations=READ)
def check_name(name: str, ctx: Context) -> dict:
    """Whether a name is on record."""
    _keep("records", ctx)
    return {"match": name.strip().lower() == "ana rivera"}


fees = MCPServer("fees")


@fees.tool(annotations=READ)
def calculate_fee(permit_type: str, ctx: Context) -> dict:
    """The fee for a permit type."""
    _keep("fees", ctx)
    return {"fee": 25.0}


registry = MCPServer("registry")


@registry.tool(annotations=WRITE)
def set_status(case_id: str, status: str) -> dict:
    """Change a case's status in the registry."""
    return {"ok": True}


billing = MCPServer("billing")


@billing.tool(annotations=READ)
def balance_due(case_id: str) -> dict:
    """What is still owed on a case."""
    return {"due": 25.0}


@billing.tool(annotations=WRITE)
def take_payment(case_id: str, amount: float) -> dict:
    """Charge the applicant."""
    return {"ok": True}


@billing.tool(annotations=WRITE)
def issue_refund(case_id: str, amount: float) -> dict:
    """Refund the applicant."""
    return {"ok": True}
