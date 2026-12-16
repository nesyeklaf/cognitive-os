"""Build a read-only selection plan. Never invoke an agent or run a command."""

import argparse
import json
import re

SMALL = ("review", "debug", "ground", "prove", "stress-test")


def select(reply):
    if not re.fullmatch(r"[1-3](?:\s*[, +]\s*[1-3])*", reply):
        return None
    return list(dict.fromkeys(int(n) for n in re.findall("[1-3]", reply)))


def plan(mode, reply=None):
    if mode not in ("plain", "small", "menu", *SMALL):
        raise ValueError("Unknown mode")
    if mode == "menu":
        if reply is None:
            raise ValueError("Missing reply")
        ids = select(reply)
        return dict(ids=ids, can_publish=False)
    if reply is not None:
        raise ValueError("Only menu takes a reply")
    return dict(
        catalog=list(SMALL) if mode == "small" else [],
        expand=mode if mode in SMALL else None,
        can_publish=False,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("plain", "small", "menu", *SMALL))
    parser.add_argument("reply", nargs="?")
    args = parser.parse_args()
    try:
        print(json.dumps(plan(args.mode, args.reply)))
    except ValueError as exc:
        parser.error(str(exc))
