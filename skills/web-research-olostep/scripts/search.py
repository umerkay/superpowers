#!/usr/bin/env python3
import argparse
import os
import sys
from olostep import Olostep, Olostep_BaseError

parser = argparse.ArgumentParser()
parser.add_argument("--query", required=True)
args = parser.parse_args()

api_key = os.getenv("OLOSTEP_API_KEY")
if not api_key:
    print("Error: OLOSTEP_API_KEY not set.", file=sys.stderr)
    sys.exit(1)

try:
    client = Olostep(api_key=api_key)

    # Uses Google search parser (official Olostep pattern)
    url = f"https://www.google.com/search?q={args.query}"

    result = client.scrapes.create(
        url_to_scrape=url,
        formats=["json"],
        parser={"id": "@olostep/google-search"}
    )

    print(result.json_content)
except Olostep_BaseError as e:
    print(f"Olostep error: {e}", file=sys.stderr)
    sys.exit(1)
