---
name: channel-formats
description: Content formatting for different publishing channels. Use when writing newsletters, blog posts, Twitter threads, LinkedIn posts, or any multi-channel content. Provides templates, structure guidelines, and channel-specific best practices.
---

# Channel Formats Skill

## Overview

This skill provides formatting guidelines and templates for multi-channel content publishing.

## Supported Channels

| Channel | Languages | Length | Tone |
|---------|-----------|--------|------|
| Newsletter | EN + ZH | 500-800 words | Conversational |
| Blog | EN only | 1200-2000 words | Authoritative |
| Twitter/X | EN | 5-12 tweets | Punchy |
| LinkedIn | EN + ZH | 150-300 words | Professional |

## Channel Details

### Newsletter (EN/ZH)

**Purpose:** Weekly digest of AI news with insights

**Structure:**
1. **Hook** (1-2 sentences) - Grab attention with the week's biggest story
2. **Main stories** (3-5 items) - Key developments with analysis
3. **Quick hits** (3-5 items) - Brief mentions of other news
4. **Takeaways** (3-5 bullets) - Actionable insights
5. **CTA** (optional) - Only if natural

**Length:** 500-800 words

**Tone:** Like an email from a knowledgeable friend

See [newsletter/structure.md](newsletter/structure.md) for detailed guidelines.

---

### Blog Post (EN)

**Purpose:** Deep-dive analysis or tutorial

**Structure:**
1. **Title** - SEO-optimized, clear value proposition
2. **Meta description** - 150-160 characters
3. **Intro** (100-150 words) - Hook + what reader will learn
4. **Body** (3-5 sections with H2s) - Main content
5. **Conclusion** - Summary + next steps
6. **Related links** - Internal/external resources

**Length:** 1200-2000 words

**Tone:** Authoritative but accessible

See [blog/structure.md](blog/structure.md) for detailed guidelines.

---

### Twitter/X Thread (EN)

**Purpose:** High-signal summary for social reach

**Structure:**
1. **Hook tweet** - Strongest insight, creates curiosity
2. **Context** (1-2 tweets) - Why this matters
3. **Key points** (3-7 tweets) - Main content
4. **Summary** - Recap the value
5. **CTA** - Follow, share, or link to full content

**Length:** 5-12 tweets, each under 280 characters

**Tone:** Punchy, direct, high signal-to-noise

See [twitter/thread-format.md](twitter/thread-format.md) for detailed guidelines.

---

### LinkedIn Post (EN/ZH)

**Purpose:** Professional insight sharing

**Structure:**
1. **Hook line** - First line visible before "see more"
2. **Story/insight** - Main content
3. **Takeaway** - Clear conclusion
4. **Engagement prompt** (optional) - Question or invitation

**Length:** 150-300 words

**Tone:** Professional but personable

See [linkedin/post-format.md](linkedin/post-format.md) for detailed guidelines.

---

## Channel Selection Matrix

When deciding what content goes where:

| Story Type | Newsletter | Blog | Twitter | LinkedIn |
|------------|------------|------|---------|----------|
| Breaking news | ✅ Brief mention | ❌ | ✅ Quick thread | ✅ Hot take |
| Model release | ✅ Analysis | ✅ Deep dive | ✅ Key features | ✅ Implications |
| API update | ✅ Include | ✅ Tutorial | ✅ Announce | ✅ Developer angle |
| Research paper | ✅ Summary | ✅ Explainer | ✅ Key findings | ✅ Business impact |
| Trend/pattern | ✅ Analysis | ✅ Thought piece | ✅ Hot take | ✅ Discussion |

## Templates

Use templates in `templates/` directory:

- `newsletter-en.md` - English newsletter
- `newsletter-zh.md` - Chinese newsletter
- `blog-post.md` - SEO-optimized blog
- `twitter-thread.md` - Thread structure
- `linkedin-en.md` - English LinkedIn
- `linkedin-zh.md` - Chinese LinkedIn
