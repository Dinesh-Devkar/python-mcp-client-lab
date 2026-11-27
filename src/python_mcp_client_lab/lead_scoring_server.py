
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel


mcp = MCPServer(
    "Sales-Scoring-Server",
    instructions="Use account information for sales analysis."
)

ACCOUNTS = {
    "ACME123": {
        "company": "Acme Manufacturing",
        "industry": "Manufacturing",
        "propensity_score": 82,
    },
    "TECH456": {
        "company": "Tech Solutions",
        "industry": "Technology",
        "propensity_score": 45,
    }
}


class AccountScore(BaseModel):
    account_id: str
    propensity_score: int


# TOOL
@mcp.tool()
def get_account_score(account_id: str) -> AccountScore:
    """Retrieve the sales propensity score of an account."""

    account = ACCOUNTS.get(account_id)

    if account is None:
        raise ToolError(f"Account {account_id} not found")

    return AccountScore(
        account_id=account_id,
        propensity_score=account["propensity_score"]
    )


# RESOURCE
@mcp.resource("crm://accounts/{account_id}")
def get_account_profile(account_id: str) -> dict:
    """Retrieve an account's CRM profile."""
    return ACCOUNTS.get(account_id, {})


# PROMPT
@mcp.prompt()
def prepare_account_briefing(account_id: str) -> str:
    """Generate instructions for a sales account briefing."""

    return (
        f"Prepare a sales briefing for {account_id}. "
        "Include account background, sales opportunity, "
        "potential risks and recommended next actions. "
        "Use verified account data only."
    )






if __name__ == "__main__":
    mcp.run()


