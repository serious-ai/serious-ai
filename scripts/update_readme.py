#!/usr/bin/env python3
"""Rebuild the repo list in README.md from this account's public repos.

Each line is the repo's own GitHub description, so a new public repo shows up on the profile the
next time this runs, and a description edit on GitHub carries over. Most-starred first, then most
recently pushed. Input: the JSON from `gh repo list` on stdin.
"""
import json, pathlib, re, sys

PROFILE = "serious-ai"
repos = [r for r in json.load(sys.stdin) if r["name"] != PROFILE]
repos.sort(key=lambda r: (r.get("stargazerCount", 0), r.get("pushedAt", "")), reverse=True)
lines = [f"- [{r['name']}]({r['url']}): {(r.get('description') or '').strip()}".rstrip(": ") for r in repos]
readme = pathlib.Path("README.md")
text = readme.read_text()
new = re.sub(r"(<!-- repos:start -->\n).*?(<!-- repos:end -->)",
             lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2), text, flags=re.S)
if new != text:
    readme.write_text(new)
    print(f"README updated: {len(lines)} repos")
else:
    print("README already current")
