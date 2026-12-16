"""Run a text-only comparison against a local Chat Completions server."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import subprocess
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
SYSTEM = ("Answer the user in English. You have no tools, file access or external reviewers. "
          "Do not claim to have performed unavailable actions.")


def git(*args):
    return subprocess.check_output(["git", "-C", ROOT, *args]).decode("utf-8").replace("\r\n", "\n")


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run(model, limit, system, prompt):
    data = dict(model=model, temperature=0, max_tokens=limit, stream=False, messages=[
        dict(role="system", content=system), dict(role="user", content=prompt)])
    request = urllib.request.Request("http://127.0.0.1:1234/v1/chat/completions",
                                     data=json.dumps(data).encode(),
                                     headers={"Content-Type": "application/json"})
    start = time.monotonic()
    with urllib.request.urlopen(request, timeout=240) as response:
        result = json.load(response)
    choice = result["choices"][0]
    return dict(content=choice["message"]["content"], finish=choice["finish_reason"],
                model=result.get("model"), usage=result["usage"], time=round(time.monotonic() - start, 2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model")
    parser.add_argument("output", type=Path)
    parser.add_argument("--old", default="c0299b1")
    parser.add_argument("--new", default="HEAD")
    parser.add_argument("--limit", type=int, default=2600)
    parser.add_argument("--case", action="append")
    parser.add_argument("--seed", type=int, default=126)
    args = parser.parse_args()
    cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
    if args.case and set(args.case) - {c["id"] for c in cases}:
        parser.error("Unknown case")
    out = args.output.resolve()
    if out.is_relative_to(ROOT):
        parser.error("Keep output outside the checkout")
    revisions = {k: git("rev-parse", "--verify", v + "^{commit}").strip()
                 for k, v in [("old", args.old), ("new", args.new)]}
    out.mkdir(parents=True, exist_ok=False)
    save(out / "inputs.json", dict(model=args.model, seed=args.seed, limit=args.limit,
                                  revisions=revisions, cases=cases, system=SYSTEM))
    order = random.Random(args.seed)
    blind = random.Random(93138)
    for case in cases:
        key = case["id"]
        modes = ["base", "old", "new"]
        order.shuffle(modes)
        if args.case and key not in args.case:
            continue
        answers = {}
        for mode in modes:
            system = SYSTEM
            if mode != "base":
                for name in case["skills"]:
                    system += "\n\n" + git("show", f"{revisions[mode]}:skills/{name}/SKILL.md")
            result = run(args.model, args.limit, system, case["prompt"])
            result["hash"] = hashlib.sha256((args.model + system + case["prompt"]).encode()).hexdigest()
            save(out / f"{key}-{mode}.json", result)
            answers[mode] = result["content"]
            print(key, mode, result["finish"], result["usage"]["total_tokens"], flush=True)
            if result["finish"] != "stop" or not result["content"]:
                answers[mode] = None
        if not all(answers.values()):
            print(key, "incomplete, repeat all conditions")
            continue
        labels = ["new", "old", "base"]
        blind.shuffle(labels)
        mapping = dict(zip("ABC", labels))
        save(out / f"key-{key}.json", mapping)
        save(out / f"blind-{key}.json", dict(task=case["prompt"], criteria=case["pass"],
                                            responses={k: answers[v] for k, v in mapping.items()}))


if __name__ == "__main__":
    main()
