#!/usr/bin/env python3
"""Save a memory and search for it with the Postaira REST API, using only the standard library.

Usage:
    export POSTAIRA_API_KEY=PASTE_YOUR_KEY_HERE   # from Settings > Connected AI tools > Create API key
    python3 examples/python/save_and_search.py
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = os.environ.get("POSTAIRA_BASE_URL", "https://member.postaira.com/api/agent/v1")


def api_key():
    key = os.environ.get("POSTAIRA_API_KEY")
    if not key:
        sys.exit("Set POSTAIRA_API_KEY to an API key from Settings > Connected AI tools.")
    return key


def call(method, path, *, query=None, body=None):
    """Send one request and return the decoded JSON. Raises SystemExit with the API's error code on failure."""
    url = BASE + path
    if query:
        # urlencode turns "#work" into "%23work", which the API needs for tags.
        url += "?" + urllib.parse.urlencode(query)
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + api_key())
    req.add_header("Accept", "application/json")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        detail = err.read().decode("utf-8", "replace")
        try:
            payload = json.loads(detail)
            detail = f"{payload.get('error')}: {payload.get('message', '')}".strip()
        except ValueError:
            pass
        if err.code == 429:
            detail += f" (retry after {err.headers.get('Retry-After', '?')} seconds)"
        raise SystemExit(f"{method} {path} failed with HTTP {err.code}: {detail}")


def main():
    memory = call("POST", "/memories", body={
        "content": "Prefers status updates as three bullet points.",
        "tags": ["#work#updates"],
        "stage": "long",
    })
    print(f"Saved memory {memory['id']} (version {memory['version']}).")

    found = call("GET", "/search", query={"q": "how should status updates look", "tags": "#work", "limit": 5})
    print(f"Search mode: {found['searchMode']}")
    for result in found["results"]:
        print(f"- {result['type']} {result['id']} {' '.join(result['tags'])}: {result['snippet']}")


if __name__ == "__main__":
    main()
