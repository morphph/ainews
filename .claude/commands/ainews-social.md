---
name: ainews-social
description: Generate social media content only (Twitter thread + LinkedIn) from existing research. Use when you only need social content, not full newsletter.
---

Generate social media content from existing research:

## Step 1: Load Research

Read the most recent research file from: `metrics/research-YYYY-MM-DD.json`

If no date specified, use the most recent file in the metrics/ directory.

## Step 2: Generate Social Content

Use the Task tool to launch **channel-writer** subagent:

```
Create social media content ONLY based on research in metrics/research-YYYY-MM-DD.json

Generate:

1. TWITTER THREAD (EN) - 5-12 tweets
   - Hook tweet with strongest insight
   - 3-7 key points
   - Summary and CTA
   Save to: content/social/twitter-thread-YYYY-MM-DD.md

2. LINKEDIN POST (EN) - 150-300 words
   - Strong hook line
   - Professional insight
   - Clear takeaway
   - 3-5 hashtags
   Save to: content/social/linkedin-YYYY-MM-DD-en.md

3. LINKEDIN POST (ZH) - 150-300 words
   - Culturally adapted version
   - Natural Chinese flow
   Save to: content/social/linkedin-YYYY-MM-DD-zh.md

Follow brand-voice skill for tone guidelines.
Follow channel-formats skill for structure.
```

## Step 3: Report

Provide:

### Generated Content
- [ ] Twitter thread: content/social/twitter-thread-YYYY-MM-DD.md
- [ ] LinkedIn EN: content/social/linkedin-YYYY-MM-DD-en.md
- [ ] LinkedIn ZH: content/social/linkedin-YYYY-MM-DD-zh.md

### Twitter Thread Preview
```
[First 3 tweets]
```

### LinkedIn Hook Lines
- **EN:** [first line]
- **ZH:** [first line]

---

Social content generated! Files saved to content/social/
