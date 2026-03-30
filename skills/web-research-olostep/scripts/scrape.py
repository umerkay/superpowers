#!/usr/bin/env python3
import argparse
import os
import sys
from olostep import Olostep, Olostep_BaseError

parser = argparse.ArgumentParser()
parser.add_argument("--url", required=True)
parser.add_argument("--format", default="markdown")
args = parser.parse_args()

api_key = os.getenv("OLOSTEP_API_KEY")
if not api_key:
    print("Error: OLOSTEP_API_KEY not set.", file=sys.stderr)
    sys.exit(1)

try:
    client = Olostep(api_key=api_key)
    result = client.scrapes.create(
        url_to_scrape=args.url,
        formats=[args.format]
    )
    content = (
        result.markdown_content
        or result.text_content
        or result.html_content
        or ""
    )
    print(content)
except Olostep_BaseError as e:
    print(f"Olostep error: {e}", file=sys.stderr)
    sys.exit(1)
