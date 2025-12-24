---
name: ainews-blog
description: Generate SEO blog post (English only) from existing research. Use when you want a deep-dive article on a specific topic.
---

Generate a blog post from existing research:

## Step 1: Load Research

Read the most recent research file from: `metrics/research-YYYY-MM-DD.json`

If $ARGUMENTS provided, use that as the topic focus.

## Step 2: Select Topic

From the research, identify the topic with:
- Highest blog potential score
- Enough depth for 1200-2000 words
- Clear angle that adds value beyond news coverage

If user specified a topic in arguments, use that.

## Step 3: Generate Blog Post

Use the Task tool to launch **channel-writer** subagent:

```
Create ONE comprehensive blog post (English only) based on research.

Topic: [selected topic or $ARGUMENTS]

Generate a blog post with:

1. SEO-OPTIMIZED TITLE
   - Include primary keyword
   - Under 60 characters
   - Clear value proposition

2. META DESCRIPTION
   - 150-160 characters
   - Include keyword
   - Compelling summary

3. CONTENT (1200-2000 words)
   - Introduction with hook (100-150 words)
   - 3-5 sections with H2 headings
   - Code examples if relevant to the topic
   - Specific details: version numbers, pricing, benchmarks
   - Key takeaways section
   - Conclusion with next steps

Save to: content/blog/post-YYYY-MM-DD.md

Follow blog structure from channel-formats skill.
Follow brand-voice skill for tone.
```

## Step 4: Report

Provide:

### Blog Post Created
- File: content/blog/post-YYYY-MM-DD.md
- Title: [title]
- Word count: [count]

### SEO Summary
- **Title:** [title]
- **Meta description:** [description]
- **Primary keyword:** [keyword]

### Outline Preview
```
# [Title]

## [Section 1]
## [Section 2]
## [Section 3]
## Key Takeaways
## Conclusion
```

---

Blog post generated! Review at content/blog/post-YYYY-MM-DD.md
