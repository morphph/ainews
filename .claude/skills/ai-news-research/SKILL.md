---
name: ai-news-research
description: Research and curate AI/LLM news from official X/Twitter accounts. Use when collecting AI news, analyzing tech trends, or researching LLM developments. Triggers on mentions of AI news, LLM updates, tech trends, or newsletter research.
---

# AI News Research Skill

## Overview

This skill provides expertise for researching AI and LLM news from official X/Twitter accounts of major AI providers.

## Primary Sources: X/Twitter Accounts

### Tier 1: Official Provider Accounts (MUST check)

| Provider | Account | Focus |
|----------|---------|-------|
| OpenAI | @OpenAI | GPT models, ChatGPT, API updates |
| Anthropic | @AnthropicAI | Claude models, safety research |
| Google | @GoogleAI | Gemini, AI research |
| Meta | @AIatMeta | Llama models, open source |
| Mistral | @MistralAI | Open-weight models |
| xAI | @xaborsky | Grok, xAI updates |

### Tier 2: Key Individual Voices (check for context)

| Person | Account | Why Follow |
|--------|---------|------------|
| Sam Altman | @sama | OpenAI CEO, industry direction |
| Dario Amodei | @DarioAmodei | Anthropic CEO, safety perspective |
| Demis Hassabis | @demaborsky | DeepMind CEO |
| Yann LeCun | @ylecun | Meta AI Chief, research insights |
| Andrej Karpathy | @karpathy | AI education, technical depth |

### Tier 3: Developer-Focused Accounts

| Account | Focus |
|---------|-------|
| @OpenAIDevs | API updates, developer news |
| @LangChainAI | LangChain framework |
| @llaborsky_index | LLM benchmarks |
| @huggingface | Open source models, datasets |

## Collection Guidelines

### What to Capture (Developer/Tech Audience Focus)

✅ **HIGH PRIORITY - Always Capture:**

1. **Model Releases & Updates**
   - New models (GPT, Claude, Gemini, Llama, Mistral, etc.)
   - Benchmark scores, performance metrics
   - Model capabilities and limitations
   - Version updates (GPT-4o, Claude 3.5, etc.)

2. **API/Platform Updates** (comprehensive)
   - New API endpoints (Realtime API, Batch API, Responses API, etc.)
   - Pricing changes (cost per token, tier changes)
   - Rate limit updates (TPM/RPM changes)
   - SDK releases (Python, JavaScript, etc.)
   - Authentication changes (API keys, OAuth)
   - Model availability via API
   - Context window changes
   - Function calling / tool use updates
   - Streaming/realtime features
   - Multimodal API (vision, audio, video)
   - Fine-tuning announcements
   - Embeddings model updates
   - Platform features (console, playground, dashboard)
   - Deprecation notices

3. **Developer Tools**
   - CLI tools (e.g., Mistral Vibe)
   - Frameworks (LangChain, LlamaIndex)
   - IDE integrations (Cursor, Windsurf, Copilot)
   - Coding AI updates (Codex, Cursor features)

4. **Consumer App Features**
   - ChatGPT feature updates
   - Claude app updates
   - Gemini app features
   - (Signals product direction for developers)

5. **Open Source Releases**
   - Model weights releases
   - Safety/evaluation tools (e.g., Bloom)
   - MIT/Apache 2.0 licensed tools
   - HuggingFace releases

6. **Pricing & Economics**
   - API cost changes
   - Free tier expansions
   - Cost arbitrage opportunities

7. **Research Papers**
   - Technical papers with practical implications
   - Only if actionable for developers

✅ **MEDIUM PRIORITY:**
- Feature previews or teasers
- Developer tips from official accounts

❌ **SKIP - Do Not Capture:**

1. **Government/Policy**
   - AI regulations, legislation (EU AI Act, executive orders)
   - Political commentary on AI
   - Policy debates

2. **Legal/Compliance**
   - Lawsuits, copyright cases
   - Unless directly affecting API usage

3. **Low-Signal Content**
   - Hiring posts, job openings
   - Conference announcements (unless major product launches)
   - Generic hype ("AI is transforming X")
   - Reposts without commentary
   - Old content being reshared
   - Investment/funding rounds (unless product implications)
   - Engagement bait without substance

### Engagement Thresholds

| Content Type | Minimum Engagement |
|--------------|-------------------|
| Breaking news | Any (from official accounts) |
| Feature updates | 100+ likes |
| Commentary/opinion | 500+ likes |
| Threads | 200+ likes on first tweet |

## Relevance Scoring

Score each story 1-10:

| Score | Criteria |
|-------|----------|
| 9-10 | New model release, major API change, breaking news |
| 7-8 | Significant feature update, important research |
| 5-6 | Useful developer info, minor updates |
| 3-4 | Commentary, opinions, context |
| 1-2 | Tangentially related, low impact |

### Scoring Factors

| Factor | Weight | Description |
|--------|--------|-------------|
| Recency | 25% | Published in last 7 days (recent = higher score) |
| Impact | 30% | Affects developers, products, or industry |
| Novelty | 25% | New information vs. rehash |
| Authority | 20% | Official account vs. commentary |

**Note**: For API/Platform updates, boost score by +1-2 points due to direct developer impact.

## Output Format

Save collected news to JSON:

```json
{
  "date": "YYYY-MM-DD",
  "collection_time": "ISO timestamp",
  "sources": [
    {
      "platform": "twitter",
      "account": "@OpenAI",
      "account_type": "official",
      "items": [
        {
          "id": "tweet_id",
          "content": "full tweet text",
          "url": "https://x.com/...",
          "timestamp": "ISO timestamp",
          "engagement": {
            "likes": 0,
            "retweets": 0,
            "replies": 0
          },
          "relevance_score": 8,
          "relevance_reason": "New API feature announcement",
          "is_thread": false,
          "thread_content": null
        }
      ]
    }
  ],
  "summary": {
    "total_items": 0,
    "high_priority": 0,
    "by_provider": {}
  }
}
```

See [templates/research-output.json](templates/research-output.json) for complete template.
