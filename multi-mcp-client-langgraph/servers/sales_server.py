
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError

mcp = FastMCP("Sales-Intelligence-Server")


ACCOUNTS = {
    "ACME123": {
        "company": "Acme Manufacturing",
        "industry": "Manufacturing",
        "propensity_score": 82
    },
    "TECH456": {
        "company": "Tech Solutions",
        "industry": "Technology",
        "propensity_score": 45
    }
}


@mcp.tool()
def get_account_score(account_id: str) -> dict:
    """Retrieve the sales propensity score of an account."""

    account = ACCOUNTS.get(account_id)

    if account is None:
        raise ToolError("Account not found")

    return {
        "account_id": account_id,
        "propensity_score": account["propensity_score"]
    }


@mcp.tool()
def get_account_profile(account_id: str) -> dict:
    """Retrieve the company profile of an account."""

    account = ACCOUNTS.get(account_id)

    if account is None:
        raise ToolError("Account not found")

    return account


@mcp.tool()
def get_status() -> str:
    """Return the sales intelligence server status."""

    return "Sales intelligence server is operational"


if __name__ == "__main__":
    mcp.run(transport="http", port=8001)
