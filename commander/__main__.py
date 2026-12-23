"""Local CLI. Scope is provided by the phone's operator, not an agent."""
import argparse
import json
import sys

from .core import InventoryPolicy, PolicyError, doctor, inventory, plan


def main(argv=None):
    parser = argparse.ArgumentParser(prog="termux-commander")
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("doctor")
    planning = sub.add_parser("plan")
    planning.add_argument("capability")
    run = sub.add_parser("inventory")
    run.add_argument("--root", required=True, help="Operator-selected accessible directory")
    run.add_argument("--max-entries", type=int, default=10000)
    run.add_argument("--max-depth", type=int, default=20)
    args = parser.parse_args(argv)
    try:
        if args.action == "doctor":
            result = doctor()
        elif args.action == "plan":
            result = plan(args.capability)
        else:
            result = inventory(args.root, InventoryPolicy(args.max_entries, args.max_depth))
        print(json.dumps({"ok": True, "result": result}, ensure_ascii=False))
        return 0
    except (PolicyError, OSError):
        # Never print paths or OS error text from the selected root.
        print(json.dumps({"ok": False, "error": "policy_rejected_or_source_unavailable"}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
