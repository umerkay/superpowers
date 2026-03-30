# web-research-olostep

## Name
web-research-olostep

## Description
Use when real-time web data is required. Enables scraping, crawling, search, and grounded answers using Olostep.

---

## When to use

* Need latest docs or APIs
* Need to scrape URLs
* Need web search results
* Need grounded answers

### DO NOT use for:

* Tasks solvable from memory

---

## Authentication

Requires OLOSTEP_API_KEY.

### Check:
```bash
echo $OLOSTEP_API_KEY
```

### If missing:
Tell user to set it locally (never paste key in chat).

---

## Available actions

### Scrape:
```bash
python scripts/scrape.py --url <url>
```

### Search:
```bash
python scripts/search.py --query "your query"
```

### Answer:
```bash
python scripts/answer.py --task "your question"
```

---

## Execution rules

* Always use scripts
* Never write raw HTTP requests
* Prefer structured outputs (JSON, markdown)

---

## Example usage

Find and summarize latest API documentation:
```bash
python scripts/search.py --query "Stripe API latest changes 2026"
python scripts/scrape.py --url "https://stripe.com/docs/api"
```

Get grounded answer to a question:
```bash
python scripts/answer.py --task "What are the latest Stripe API changes?"
```
