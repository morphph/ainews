---
name: ainews
description: Execute full multi-channel AI content pipeline. Collects news from official release notes, researches trends, and generates content for newsletter (EN/ZH), blog (EN), and social media.
---

Execute the complete AINews multi-channel content pipeline:

## Step 1: Check Environment

Create output directories if they don't exist:
```
news/drafts/
metrics/
content/newsletter/
content/blog/
content/social/
```

## Step 2: Collect News from Official Sources

Use the Task tool to launch **web-fetcher** subagent:

```
Fetch AI news from official release notes and changelogs for today (YYYY-MM-DD).

Fetch from all providers (17 sources):

**Anthropic (3 sources):**
- Claude Apps release notes
- Developer Platform release notes
- Claude Code changelog

**OpenAI (6 sources):**
- ChatGPT release notes
- ChatGPT Atlas release notes
- ChatGPT Business release notes
- ChatGPT Enterprise/Edu release notes
- Codex changelog
- Model release notes

**Google (3 sources):**
- AI Blog
- Developers Blog
- DeepMind Blog

**Mistral AI (2 sources):**
- Changelog
- News

**Meta AI (2 sources):**
- AI Blog
- Llama Cookbook releases

For each URL:
1. Use WebFetch to retrieve content
2. Extract updates from the last 7 days
3. Capture: title, date, summary, source URL, category

Save to: news/drafts/releases-YYYY-MM-DD.json

Report: sources checked, items found, any issues.
```

Wait for web-fetcher to complete.

## Step 2.5: Validate Collection

**BEFORE proceeding to research, verify the collected data:**

1. Read `news/drafts/releases-YYYY-MM-DD.json`
2. Check that:
   - `collection_status` is "complete" or "partial" (not "failed")
   - At least 3 providers have items
   - Items have real source URLs
   - Total items > 3

3. If validation fails:
   - **DO NOT proceed with fabricated data**
   - Inform user: "Collection incomplete. Found [X] real items from [Y] providers."
   - Ask: "Should I retry collection, proceed with partial data, or stop?"

4. If collection_status is "failed" or data looks fabricated:
   - **STOP the pipeline**
   - Report what went wrong
   - Do not generate content from fake data

## Step 3: Research & Analyze

Use the Task tool to launch **content-researcher** subagent:

```
Analyze the collected news from news/drafts/releases-YYYY-MM-DD.json

Tasks:
1. Score and rank stories by impact, novelty, timeliness
2. Identify 3-5 top topics/themes
3. For each topic, identify:
   - Newsletter angle
   - Blog potential (high/medium/low)
   - Social media hook
4. List quick hits for brief mentions
5. Note any time-sensitive content

Save research to: metrics/research-YYYY-MM-DD.json
```

Wait for content-researcher to complete.

## Step 4: Generate Content

Use the Task tool to launch **channel-writer** subagent:

```
Create multi-channel content based on research in metrics/research-YYYY-MM-DD.json

Generate ALL of the following:

1. NEWSLETTER (EN) - 500-800 words
   - 3 subject line options
   - Hook + lead story + supporting stories
   - Quick hits section
   - Key takeaways
   Save to: content/newsletter/draft-YYYY-MM-DD-en.md

2. NEWSLETTER (ZH) - 500-800 words
   - Culturally adapted (NOT translated)
   - Natural Chinese flow
   - 3 subject line options in Chinese
   Save to: content/newsletter/draft-YYYY-MM-DD-zh.md

3. BLOG POST (EN) - 1200-2000 words (only if research shows high blog potential)
   - SEO-optimized title
   - Deep dive on one topic
   Save to: content/blog/post-YYYY-MM-DD.md

4. TWITTER THREAD (EN) - 5-12 tweets
   - Hook tweet + key points + CTA
   Save to: content/social/twitter-thread-YYYY-MM-DD.md

5. LINKEDIN (EN) - 150-300 words
   Save to: content/social/linkedin-YYYY-MM-DD-en.md

6. LINKEDIN (ZH) - 150-300 words (adapted)
   Save to: content/social/linkedin-YYYY-MM-DD-zh.md

Follow brand-voice and channel-formats skills for guidelines.
```

Wait for channel-writer to complete.

## Step 5: Report Completion

Provide a summary:

### Collection Summary
- Official sources checked: [list by provider]
- Items collected: [count]
- Time period covered: [range]
- Providers: Anthropic, OpenAI, Google, Mistral, Meta

### Research Summary
- Top topics identified: [list with scores]
- Lead story: [topic name]
- Blog topic: [if applicable]

### Content Generated
- [ ] Newsletter EN: content/newsletter/draft-YYYY-MM-DD-en.md
- [ ] Newsletter ZH: content/newsletter/draft-YYYY-MM-DD-zh.md
- [ ] Blog: content/blog/post-YYYY-MM-DD.md [if created]
- [ ] Twitter: content/social/twitter-thread-YYYY-MM-DD.md
- [ ] LinkedIn EN: content/social/linkedin-YYYY-MM-DD-en.md
- [ ] LinkedIn ZH: content/social/linkedin-YYYY-MM-DD-zh.md

### Subject Line Options (Newsletter)

**English:**
1. [Option 1]
2. [Option 2]
3. [Option 3]

**Chinese:**
1. [Option 1]
2. [Option 2]
3. [Option 3]

### Twitter Thread Preview
[First tweet / hook]

---

Pipeline complete! Review the outputs in the content/ directory.
