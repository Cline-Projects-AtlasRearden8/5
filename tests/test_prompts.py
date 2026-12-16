"""Tests for the Free AI Prompt Library for Authors."""

import os
import pytest

PROMPTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'prompts')

# Test that all prompt categories exist and have content
CATEGORIES = [
    "book-descriptions",
    "marketing-copy",
    "chapter-outlines",
    "blurbs",
    "kdp-checklists",
]


@pytest.mark.parametrize("category", CATEGORIES)
def test_prompt_category_exists(category):
    """Each prompt category directory exists and is readable."""
    category_path = os.path.join(PROMPTS_DIR, category)
    assert os.path.isdir(category_path), f"Category directory missing: {category_path}"


@pytest.mark.parametrize("category", CATEGORIES)
def test_prompt_file_exists(category):
    """Each prompt category has a prompt.md file."""
    prompt_path = os.path.join(PROMPTS_DIR, category, "prompt.md")
    assert os.path.isfile(prompt_path), f"Prompt file missing: {prompt_path}"


@pytest.mark.parametrize("category", CATEGORIES)
def test_prompt_has_content(category):
    """Each prompt.md file has non-empty content."""
    prompt_path = os.path.join(PROMPTS_DIR, category, "prompt.md")
    with open(prompt_path, "r") as f:
        content = f.read().strip()
    assert len(content) > 0, f"Prompt file is empty: {prompt_path}"


@pytest.mark.parametrize("category", CATEGORIES)
def test_prompt_mentions_tone(category):
    """Each prompt mentions the 'friend would explain' tone principle."""
    prompt_path = os.path.join(PROMPTS_DIR, category, "prompt.md")
    with open(prompt_path, "r") as f:
        content = f.read()
    assert "friend" in content.lower() or "plain english" in content.lower(), \
        f"Prompt missing tone guidance: {prompt_path}"


@pytest.mark.parametrize("category", CATEGORIES)
def test_no_medical_content(category):
    """Each prompt avoids medical content."""
    prompt_path = os.path.join(PROMPTS_DIR, category, "prompt.md")
    with open(prompt_path, "r") as f:
        content = f.read().lower()
    medical_keywords = ["medical", "hospital", "doctor", "pharmaceutical", "healthcare"]
    found = [kw for kw in medical_keywords if kw in content]
    assert len(found) == 0, f"Prompt contains medical keywords: {found} in {prompt_path}"


@pytest.mark.parametrize("category", CATEGORIES)
def test_has_required_sections(category):
    """Each prompt has required sections (description and prompt)."""
    prompt_path = os.path.join(PROMPTS_DIR, category, "prompt.md")
    with open(prompt_path, "r") as f:
        content = f.read()
    assert "#" in content, f"Prompt missing heading: {prompt_path}"
    assert "Description" in content or "description" in content, \
        f"Prompt missing description section: {prompt_path}"


def test_license_file_exists():
    """MIT LICENSE file exists with correct copyright."""
    license_path = os.path.join("LICENSE")
    assert os.path.isfile(license_path), "LICENSE file missing"
    with open(license_path, "r") as f:
        content = f.read()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content, \
        "LICENSE missing correct copyright line"


def test_readme_has_usage_section():
    """README.md has a Usage section with copy-paste commands."""
    readme_path = os.path.join("README.md")
    assert os.path.isfile(readme_path), "README.md missing"
    with open(readme_path, "r") as f:
        content = f.read()
    assert "Usage" in content, "README.md missing Usage section"
    assert "copy-paste" in content.lower() or "cat " in content, \
        "README.md Usage section lacks copy-paste commands"


def test_readme_credits_asdale():
    """README.md credits Asdale Dynamics, LLC."""
    readme_path = os.path.join("README.md")
    with open(readme_path, "r") as f:
        content = f.read()
    assert "Asdale Dynamics, LLC" in content, \
        "README.md missing credit to Asdale Dynamics, LLC"


def test_all_docs_exist():
    """All required documentation files exist."""
    required_docs = ["docs/overview.md", "docs/usage.md", "docs/categories.md"]
    for doc in required_docs:
        path = os.path.join(doc)
        assert os.path.isfile(path), f"Required doc missing: {doc}"