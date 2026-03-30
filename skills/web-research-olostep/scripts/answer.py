#!/usr/bin/env python3
import argparse
import os
import sys
from olostep import Olostep, Olostep_BaseError

parser = argparse.ArgumentParser()
parser.add_argument("--task", required=True)
args = parser.parse_args()

api_key = os.getenv("OLOSTEP_API_KEY")
if not api_key:
    print("Error: OLOSTEP_API_KEY not set.", file=sys.stderr)
    sys.exit(1)

try:
    client = Olostep(api_key=api_key)

    answer = client.answers.create(
        task=args.task
    )

    print(answer.answer)
except Olostep_BaseError as e:
    print(f"Olostep error: {e}", file=sys.stderr)
    sys.exit(1)
