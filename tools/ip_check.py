"""Validate and classify IPv4 and IPv6 addresses.

Usage:
    python tools/ip_check.py 192.168.1.1 8.8.8.8 ::1
"""

import ipaddress
import sys


def describe(value):
    """Return a short description of an IP address, or None if invalid."""
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        return None
    kinds = []
    if address.is_private:
        kinds.append("private")
    if address.is_global:
        kinds.append("global")
    if address.is_loopback:
        kinds.append("loopback")
    if address.is_multicast:
        kinds.append("multicast")
    if address.is_reserved:
        kinds.append("reserved")
    if not kinds:
        kinds.append("special")
    return f"IPv{address.version}, {', '.join(kinds)}"


def main(argv):
    if len(argv) < 2:
        print("Usage: python tools/ip_check.py <ip> [<ip> ...]")
        return 2
    all_valid = True
    for value in argv[1:]:
        description = describe(value)
        if description is None:
            all_valid = False
            print(f"{value}: invalid IP address")
        else:
            print(f"{value}: {description}")
    return 0 if all_valid else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
