from __future__ import annotations

import argparse
import json
import sys

from kcengine.config import load_yaml, validate_content_pack
from kcengine.runtime.kdeck import goal_from_content_pack
from kcengine.runtime.workflow import run_content_pack


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="kcengine")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_validate = sub.add_parser("validate", help="Validate a content pack")
    p_validate.add_argument("pack")

    p_run = sub.add_parser("run", help="Run a content pack locally")
    p_run.add_argument("pack")
    p_run.add_argument("--dry-run", action="store_true")
    p_run.add_argument("--limit", type=int, default=None)

    p_goal = sub.add_parser("kdeck-goal", help="Render a kdeck goal for a content pack")
    p_goal.add_argument("pack")
    p_goal.add_argument("--function", required=True, help="RQ import path, e.g. my_jobs.publish_articles_job")
    p_goal.add_argument("--queue", default="auto")

    args = parser.parse_args(argv)
    pack = load_yaml(args.pack)

    if args.cmd == "validate":
        errors = validate_content_pack(pack)
        print(json.dumps({"ok": not errors, "errors": errors}, ensure_ascii=False, indent=2))
        return 0 if not errors else 1
    if args.cmd == "run":
        errors = validate_content_pack(pack)
        if errors:
            print(json.dumps({"ok": False, "errors": errors}, ensure_ascii=False, indent=2))
            return 1
        result = run_content_pack(pack, dry_run=args.dry_run, limit=args.limit)
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
        return 0 if result.ok else 1
    if args.cmd == "kdeck-goal":
        print(json.dumps(goal_from_content_pack(pack, args.function, args.queue), ensure_ascii=False, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
