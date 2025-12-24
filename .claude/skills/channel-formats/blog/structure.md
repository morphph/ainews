# Blog Post Structure Guide

## Format Overview

```markdown
---
title: [SEO Title - 50-60 characters]
description: [Meta description - 150-160 characters]
date: YYYY-MM-DD
author: [Author name]
tags: [tag1, tag2, tag3]
---

# [H1 - Same or similar to title]

[Intro paragraph - hook the reader, 100-150 words]

[What they'll learn - brief overview]

## [H2 - First major section]

[Content with specific examples, code if relevant]

### [H3 - Subsection if needed]

[More detailed content]

## [H2 - Second major section]

[Content]

## [H2 - Third major section]

[Content]

## Key Takeaways

[Bullet points summarizing main insights]

## What's Next

[Future implications or next steps for reader]

---

**Related:**
- [Internal link 1]
- [Internal link 2]
```

## Section Guidelines

### Title (H1)

**SEO Best Practices:**
- Include primary keyword near the beginning
- Keep under 60 characters for full display in search
- Make it clear what the reader will learn

**Formula options:**
- How to [achieve outcome] with [tool/method]
- [Number] [things] about [topic] that [benefit]
- The Complete Guide to [topic]
- [Topic]: What [audience] Needs to Know

**Examples:**
- ✅ "Claude's New Memory Feature: A Developer's Guide"
- ✅ "5 GPT-4 API Changes That Affect Your Production App"
- ❌ "Some Thoughts on Recent AI Developments" (too vague)

### Meta Description

- 150-160 characters
- Include primary keyword
- Summarize the value proposition
- Create curiosity without clickbait

**Example:**
> Learn how Claude's new memory feature works, when to use it, and implementation patterns for your AI applications. Includes code examples.

### Introduction

**Structure:**
1. Hook (1-2 sentences) - Why should they care?
2. Problem/context (2-3 sentences) - What's the situation?
3. Promise (1-2 sentences) - What will they learn?

**Length:** 100-150 words

### Body Sections

Each H2 section should:
- Cover one main concept
- Include concrete examples
- Use code blocks for technical content
- Be 200-400 words

**Use H3s when:**
- A section has 3+ distinct sub-topics
- You need to break up a long section
- Creating a step-by-step guide

### Code Examples

```python
# Always include:
# 1. Context comment explaining what this does
# 2. Complete, runnable code (not fragments)
# 3. Expected output or result

from anthropic import Anthropic

client = Anthropic()

# Example: Basic message with the new feature
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.content[0].text)
# Output: "Hello! How can I help you today?"
```

### Takeaways Section

- 3-5 bullet points
- Each should be actionable
- Summarize, don't introduce new info

### Links

**Internal links:** 2-3 to related content
**External links:** Only to authoritative sources (official docs, research papers)

## Length Targets

| Section | Words |
|---------|-------|
| Introduction | 100-150 |
| Body (3-5 sections) | 800-1400 |
| Takeaways | 100-150 |
| Conclusion | 100-150 |
| **Total** | **1200-2000** |

## SEO Checklist

- [ ] Primary keyword in title
- [ ] Primary keyword in first paragraph
- [ ] Meta description includes keyword
- [ ] H2s include related keywords naturally
- [ ] Alt text for any images
- [ ] Internal links to related content
- [ ] External links to authoritative sources
