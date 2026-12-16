# Status: Free AI Prompt Library for Authors

## What Was Built

A curated directory of free AI prompts specifically for authors, writers, and content creators. The library contains 5 categorized prompt categories:

- **Book descriptions** — 150-200 word book descriptions in a warm, friend-to-friend tone
- **Marketing copy** — Social media posts, blurbs, and promotional material for book promotion
- **Chapter outlines** — Structured outlines organized by need area, not technical depth (12-chapter outline for "The Massive AI Manual")
- **Blurbs** — 100-150 word book blurbs focusing on the reader's journey
- **KDP checklists** — Step-by-step Kindle Direct Publishing setup for first-time authors

Each prompt adheres to the principles: warm, plain English, "like a friend would explain"; education-focused; zero medical content; no advertising hype. All prompts are MIT-licensed with credit to Asdale Dynamics, LLC.

## How to Run It

No installation required. This is a static directory of prompts.

### Copy a Prompt

```bash
# Book descriptions
cat prompts/book-descriptions/prompt.md

# Marketing copy
cat prompts/marketing-copy/prompt.md

# Chapter outlines
cat prompts/chapter-outlines/prompt.md

# Blurbs
cat prompts/blurbs/prompt.md

# KDP checklists
cat prompts/kdp-checklists/prompt.md
```

### Run with a Local LLM (Ollama example)

```bash
ollama run llama2 "$(cat prompts/book-descriptions/prompt.md)"
```

### Run with Python

```bash
python3 -c "prompt = open('prompts/book-descriptions/prompt.md').read(); print(prompt)"
```

### Run the Test Suite

```bash
pytest
```

All 34 tests pass, confirming:
- All 5 prompt categories exist with prompt.md files
- Each prompt has non-empty content
- Each prompt mentions the "friend would explain" tone principle
- No medical content in any prompt
- Each prompt has required sections (heading + description)
- MIT LICENSE file exists with correct copyright
- README.md has Usage section with copy-paste commands
- README.md credits Asdale Dynamics, LLC
- All required documentation files exist (docs/overview.md, docs/usage.md, docs/categories.md)

## Verification Results

- **Test suite**: `pytest tests/test_prompts.py` — 34 passed, 0 failed
- **License check**: MIT LICENSE file present with `Copyright (c) 2026 Asdale Dynamics, LLC`
- **README check**: README.md present with Usage section and Asdale Dynamics, LLC credit
- **Documentation check**: All 3 docs exist (overview.md, usage.md, categories.md)
- **Prompt coverage**: 5 categories, each with complete prompt.md content
- **Medical content check**: No medical keywords found in any prompt

## Known Gaps

- No programmatic build step — this is a static directory; prompts are used by copying and running them with any AI tool
- No GitHub Actions CI workflow (per requirements — no `.github/workflows` files added)
- No remote repository (per requirements — git initialized locally only, no push, no remote)
- "Regular updates" is an ongoing maintenance goal, not a code feature
- Prompts are tailored to AI education assistants; no adapters for specific LLM APIs beyond copy-paste usage