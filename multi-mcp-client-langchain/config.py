from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent

SERVERS={
    "mcpServers":{
        "calculator":{
            "command":sys.executable,
            "args":[
                str(
                    BASE_DIR
                    / "servers"
                    / "calculator_server.py"
                )
            ]
        },
        "sales": {
            "url": "http://127.0.0.1:8000/mcp"
        }
    }
}