from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from pydantic import BaseModel


mcp = FastMCP('Sales-Scoring-Server')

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
    },
}

class AccountScore(BaseModel):
    account_id: str
    propensity_score: int

#Tool
@mcp.tool()
def get_account_score(account_id:str)->AccountScore:
    '''return the propensity score of the account'''
    account= ACCOUNTS.get(account_id)

    if account is None:
        raise ToolError(
            f"Account '{account_id}' not found"
        )

    return AccountScore(
        account_id= account_id,
        propensity_score=account["propensity_score"]
    )


@mcp.resource("crm://accounts/{account_id}")
def get_account_profile(account_id: str) -> dict:
    """Retrieve the CRM profile for an account."""
    return ACCOUNTS.get(account_id, {})


@mcp.prompt()
def prepare_account_briefing(account_id: str) -> str:
    """Generate instructions for a sales briefing."""

    return (
        f"Prepare a sales briefing for account {account_id}. "
        "Summarize its profile, opportunities, and risks."
    )


if __name__ == "__main__":
    mcp.run()
