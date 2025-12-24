#!/usr/bin/env python3
"""
X/Twitter AI News Collector
Collects posts from AI provider accounts using browser automation
"""

import json
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any
import sys

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.chrome.options import Options
    from selenium.common.exceptions import TimeoutException, NoSuchElementException
except ImportError:
    print("ERROR: selenium not installed. Run: pip install selenium")
    sys.exit(1)


class TwitterCollector:
    """Collects AI news from Twitter accounts"""

    TIER1_ACCOUNTS = [
        "OpenAI",
        "AnthropicAI",
        "GoogleAI",
        "AIatMeta",
        "MistralAI"
    ]

    TIER2_ACCOUNTS = [
        "OpenAIDevs",
        "huggingface"
    ]

    def __init__(self, headless: bool = False):
        """Initialize the collector with Chrome driver"""
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)")

        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)
        self.collected_posts = []
        self.issues = []

    def extract_post_id(self, url: str) -> str:
        """Extract post ID from Twitter URL"""
        try:
            return url.split('/status/')[-1].split('?')[0]
        except:
            return "unknown"

    def parse_timestamp(self, time_element) -> str:
        """Parse timestamp from time element"""
        try:
            return time_element.get_attribute('datetime')
        except:
            return datetime.utcnow().isoformat() + 'Z'

    def extract_engagement(self, post_element) -> Dict[str, int]:
        """Extract likes, retweets, replies from post"""
        engagement = {"likes": 0, "retweets": 0, "replies": 0}

        try:
            # Twitter's engagement metrics are in aria-label attributes
            buttons = post_element.find_elements(By.CSS_SELECTOR, 'button[role="button"]')
            for button in buttons:
                aria_label = button.get_attribute('aria-label') or ''

                if 'like' in aria_label.lower():
                    likes = ''.join(filter(str.isdigit, aria_label.split()[0]))
                    engagement['likes'] = int(likes) if likes else 0

                elif 'repost' in aria_label.lower() or 'retweet' in aria_label.lower():
                    retweets = ''.join(filter(str.isdigit, aria_label.split()[0]))
                    engagement['retweets'] = int(retweets) if retweets else 0

                elif 'repl' in aria_label.lower():
                    replies = ''.join(filter(str.isdigit, aria_label.split()[0]))
                    engagement['replies'] = int(replies) if replies else 0
        except Exception as e:
            print(f"Warning: Could not extract engagement: {e}")

        return engagement

    def is_within_timeframe(self, timestamp: str, days: int = 7) -> bool:
        """Check if post is within the specified timeframe"""
        try:
            post_time = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            cutoff = datetime.utcnow() - timedelta(days=days)
            return post_time.replace(tzinfo=None) >= cutoff
        except:
            return True  # Include if we can't parse

    def calculate_relevance(self, content: str, engagement: Dict) -> tuple:
        """Calculate relevance score and reason (developer/tech audience focus)"""
        score = 5  # Base score
        reasons = []
        content_lower = content.lower()

        # EXCLUDE - Government/Policy content
        exclude_keywords = [
            'regulation', 'policy', 'legislation', 'congress', 'senate',
            'executive order', 'compliance', 'lawsuit', 'copyright',
            'hiring', "we're hiring", 'job opening', 'conference',
            'funding', 'raised', 'valuation', 'investment round'
        ]

        for keyword in exclude_keywords:
            if keyword in content_lower:
                return 0, "Excluded: government/policy/low-signal content"

        # HIGH VALUE - Model releases, API updates
        high_value_keywords = [
            'introducing', 'launch', 'release', 'announcing', 'available now', 'shipped',
            'new model', 'gpt', 'claude', 'gemini', 'llama', 'mistral', 'codex',
            'api', 'endpoint', 'sdk', 'pricing', 'rate limit', 'function calling',
            'context window', 'streaming', 'realtime', 'multimodal', 'fine-tuning',
            'embeddings', 'playground', 'console', 'deprecation'
        ]

        # MEDIUM VALUE - Features, tools
        medium_value_keywords = [
            'update', 'feature', 'improvement', 'research', 'paper',
            'developer', 'cli', 'framework', 'integration', 'open source'
        ]

        # Check high value keywords (API/Platform get extra boost)
        for keyword in high_value_keywords:
            if keyword in content_lower:
                bonus = 3 if keyword in ['api', 'endpoint', 'sdk', 'pricing', 'function calling'] else 2
                score += bonus
                reasons.append(f"Contains '{keyword}'")
                break

        # Check medium value keywords
        for keyword in medium_value_keywords:
            if keyword in content_lower:
                score += 1
                break

        # Engagement-based scoring
        if engagement['likes'] > 1000:
            score += 2
        elif engagement['likes'] > 500:
            score += 1

        # Determine category (API/Platform prioritized)
        if any(word in content_lower for word in ['api', 'endpoint', 'sdk', 'pricing', 'rate limit', 'function calling']):
            category = "API/Platform update"
        elif any(word in content_lower for word in ['model', 'gpt', 'claude', 'gemini', 'llama', 'mistral']):
            category = "Model announcement"
        elif any(word in content_lower for word in ['cli', 'framework', 'cursor', 'copilot', 'codex']):
            category = "Developer tool"
        elif any(word in content_lower for word in ['research', 'paper']):
            category = "Research release"
        elif any(word in content_lower for word in ['feature', 'update']):
            category = "Feature update"
        else:
            category = "General announcement"

        reason = category + (f" ({', '.join(reasons)})" if reasons else "")

        return min(score, 10), reason

    def collect_account_posts(self, account: str, account_type: str = "official") -> List[Dict]:
        """Collect posts from a single account"""
        url = f"https://x.com/{account}"
        print(f"Collecting from @{account}...")

        try:
            self.driver.get(url)
            time.sleep(3)  # Wait for initial load

            # Scroll to load more posts
            for _ in range(3):
                self.driver.execute_script("window.scrollBy(0, 1000);")
                time.sleep(1)

            # Find all tweet articles
            posts = []
            articles = self.driver.find_elements(By.CSS_SELECTOR, 'article[data-testid="tweet"]')

            print(f"Found {len(articles)} posts")

            for article in articles[:20]:  # Limit to 20 most recent
                try:
                    # Extract post content
                    text_element = article.find_element(By.CSS_SELECTOR, 'div[data-testid="tweetText"]')
                    content = text_element.text

                    # Extract timestamp
                    time_element = article.find_element(By.CSS_SELECTOR, 'time')
                    timestamp = self.parse_timestamp(time_element)

                    # Check if within timeframe
                    if not self.is_within_timeframe(timestamp, hours=48):
                        continue

                    # Extract URL
                    links = article.find_elements(By.CSS_SELECTOR, 'a[href*="/status/"]')
                    post_url = links[0].get_attribute('href') if links else ""
                    post_id = self.extract_post_id(post_url)

                    # Extract engagement
                    engagement = self.extract_engagement(article)

                    # Check for media
                    has_media = len(article.find_elements(By.CSS_SELECTOR, 'img[alt="Image"]')) > 0

                    # Calculate relevance
                    relevance_score, relevance_reason = self.calculate_relevance(content, engagement)

                    # Check for thread
                    is_thread = 'Show this thread' in article.text or len(content) > 500

                    post_data = {
                        "account": f"@{account}",
                        "account_type": account_type,
                        "post_id": post_id,
                        "content": content,
                        "timestamp": timestamp,
                        "url": post_url,
                        "engagement": engagement,
                        "is_thread": is_thread,
                        "thread_content": [],
                        "has_media": has_media,
                        "links": [],
                        "relevance_score": relevance_score,
                        "relevance_reason": relevance_reason
                    }

                    posts.append(post_data)

                except NoSuchElementException:
                    continue
                except Exception as e:
                    print(f"Error extracting post: {e}")
                    continue

            return posts

        except TimeoutException:
            self.issues.append({
                "account": f"@{account}",
                "issue": "Page load timeout",
                "timestamp": datetime.utcnow().isoformat() + 'Z'
            })
            return []
        except Exception as e:
            self.issues.append({
                "account": f"@{account}",
                "issue": str(e),
                "timestamp": datetime.utcnow().isoformat() + 'Z'
            })
            return []

    def collect_all(self) -> Dict[str, Any]:
        """Collect from all accounts and return structured data"""
        all_posts = []
        accounts_checked = []

        # Collect from Tier 1
        for account in self.TIER1_ACCOUNTS:
            posts = self.collect_account_posts(account, "official")
            all_posts.extend(posts)
            accounts_checked.append(f"@{account}")
            time.sleep(2)  # Rate limiting

        # Collect from Tier 2
        for account in self.TIER2_ACCOUNTS:
            posts = self.collect_account_posts(account, "developer")
            all_posts.extend(posts)
            accounts_checked.append(f"@{account}")
            time.sleep(2)

        # Sort by timestamp (newest first)
        all_posts.sort(key=lambda x: x['timestamp'], reverse=True)

        # Generate summary
        by_account = {}
        for post in all_posts:
            account = post['account']
            by_account[account] = by_account.get(account, 0) + 1

        high_priority = sum(1 for post in all_posts if post['relevance_score'] >= 7)

        return {
            "collection_date": datetime.utcnow().strftime("%Y-%m-%d"),
            "collection_time": datetime.utcnow().isoformat() + 'Z',
            "platform": "twitter",
            "accounts_checked": accounts_checked,
            "items": all_posts,
            "collection_summary": {
                "total_items": len(all_posts),
                "by_account": by_account,
                "high_priority_count": high_priority,
                "time_range": f"Last 48 hours from {datetime.utcnow().strftime('%Y-%m-%d')}"
            },
            "issues": self.issues
        }

    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()


def main():
    """Main execution function"""
    collector = TwitterCollector(headless=False)

    try:
        print("Starting X/Twitter AI News Collection...")
        print("=" * 50)

        data = collector.collect_all()

        # Save to file
        today = datetime.utcnow().strftime("%Y-%m-%d")
        output_file = f"/Users/bytedance/Desktop/ainews_1221/news/drafts/social-{today}.json"

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print("\n" + "=" * 50)
        print("Collection Complete!")
        print(f"Output saved to: {output_file}")
        print(f"\nSummary:")
        print(f"- Accounts checked: {len(data['accounts_checked'])}")
        print(f"- Total posts collected: {data['collection_summary']['total_items']}")
        print(f"- High priority items (score ≥7): {data['collection_summary']['high_priority_count']}")
        print(f"\nPosts by account:")
        for account, count in data['collection_summary']['by_account'].items():
            print(f"  {account}: {count}")

        if data['issues']:
            print(f"\nIssues encountered: {len(data['issues'])}")
            for issue in data['issues']:
                print(f"  - {issue['account']}: {issue['issue']}")

    except KeyboardInterrupt:
        print("\n\nCollection interrupted by user")
    except Exception as e:
        print(f"\nError during collection: {e}")
        import traceback
        traceback.print_exc()
    finally:
        collector.close()


if __name__ == "__main__":
    main()
