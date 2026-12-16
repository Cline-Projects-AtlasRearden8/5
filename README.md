# Free AI Prompt Library for Authors

A curated directory of free AI prompts specifically for authors, writers, and content creators. Education-focused, no medical content, MIT-licensed.

## Table of Contents

- [Quick Start](#quick-start)
- [Available Categories](#available-categories)
- [How to Use Prompts](#how-to-use-prompts)
- [License](#license)
- [Credit](#credit)

## Quick Start

No installation required. This is a static directory of prompts that you can copy and use with any AI tool.

### Copy a Prompt

Choose the category you need and copy the prompt text:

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

### Run with a Local LLM

Here's an example using Ollama:

```bash
ollama run llama2 "$(cat prompts/book-descriptions/prompt.md)"
```

### Run with Python

```bash
python3 -c "
from openai import OpenAI
client = OpenAI(api_key='your-key-here')
prompt = open('prompts/book-descriptions/prompt.md').read()
response = client.chat.completions.create(
    model='gpt-4o-mini',
    messages=[{'role': 'user', 'content': prompt}]
)
print(response.choices[0].message.content)
"
```

## Available Categories

- **Book descriptions** — Generate 150-200 word book descriptions in a warm, friend-to-friend tone
- **Marketing copy** — Create social media posts, blurbs, and promotional material
- **Chapter outlines** — Structure your book by need area, not technical depth
- **Blurbs** — Write 100-150 word book blurbs focusing on the reader's journey
- **KDP checklists** — Step-by-step Kindle Direct Publishing setup for first-time authors

## How to Use Prompts

1. Choose the category that matches your authoring task
2. Copy the prompt file content
3. Run it in your preferred AI tool (ChatGPT, Claude, local LLM, etc.)
4. Modify as needed for your specific book/project

All prompts are designed to be warm, plain-English, "like a friend would explain," education-focused, and zero medical content.

## Usage

Quick start with copy-paste commands:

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

Run with a local LLM (example using Ollama):

```bash
ollama run llama2 "$(cat prompts/book-descriptions/prompt.md)"
```

Run with Python (example):

```bash
python3 -c "
prompt = open('prompts/book-descriptions/prompt.md').read()
print(prompt)
```
"""

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See the [LICENSE](LICENSE) file for details.

## Credit

This project includes credit to Asdale Dynamics, LLC throughout. The founder, Dylan Asdale, is a registered nurse turned AI author and founder of Asdale Dynamics, LLC (formed Oct 2026). His book [The Massive AI Manual](https://dylanasdale.github.io) and hub site [dylanasdale.github.io](https://dylanasdale.github.io) explain AI "like a friend would": plain English, step by step, never condescending.

LLC focus: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.