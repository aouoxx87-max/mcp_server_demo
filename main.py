from __future__ import annotations

import platform
import socket
import sys
from typing import Any

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("host-info-demo")


def _get_primary_ip() -> str | None:
    """Best-effort resolution of the machine's primary outbound IP."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]
    except OSError:
        return None
    finally:
        sock.close()


def _get_resolved_ips(hostname: str) -> list[str]:
    ips: set[str] = set()
    try:
        for result in socket.getaddrinfo(hostname, None):
            address = result[4][0]
            if "%" in address:
                address = address.split("%", 1)[0]
            ips.add(address)
    except OSError:
        return []
    return sorted(ips)


@mcp.tool()
def get_host_info() -> dict[str, Any]:
    """Return basic information about the current host."""
    hostname = socket.gethostname()
    return {
        "hostname": hostname,
        "fqdn": socket.getfqdn(),
        "platform": platform.platform(),
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "python_version": sys.version.split()[0],
        "primary_ip": _get_primary_ip(),
        "resolved_ips": _get_resolved_ips(hostname),
    }


def main() -> None:
    """Run the MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()
