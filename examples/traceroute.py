"""Trace the route to one host and print each hop."""

import sys

from icmpx import Client


def main(host: str) -> None:
    with Client() as client:
        for hop in client.traceroute(host, resolve_dns=True):
            print(hop)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "1.1.1.1")
