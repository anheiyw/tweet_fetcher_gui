#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Fetch tweet content from Twitter/X URL and save it
"""

import urllib.request
import urllib.error
import json
import ssl

def fetch_tweet(tweet_id):
    """Fetch tweet using FxTwitter API"""
    url = f"https://api.fxtwitter.com/status/{tweet_id}"
    
    try:
        # Create SSL context that doesn't verify certificates
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        with urllib.request.urlopen(url, context=ssl_context) as response:
            data = json.loads(response.read().decode('utf-8'))
            return data
    except Exception as e:
        print(f"Error fetching tweet: {e}")
        return None

def format_tweet(data):
    """Format tweet data into readable markdown"""
    if not data:
        return "Failed to fetch tweet"
    
    tweet = data.get('tweet', {})
    
    author = tweet.get('author', {})
    author_name = author.get('name', 'Unknown')
    author_username = author.get('screen_name', 'unknown')
    
    text = tweet.get('text', '')
    created_at = tweet.get('created_at', '')
    
    likes = tweet.get('likes', 0)
    retweets = tweet.get('retweets', 0)
    replies = tweet.get('replies', 0)
    views = tweet.get('views', 0)
    
    # Media
    media_list = tweet.get('media', {})
    all_media = media_list.get('all', [])
    
    markdown = f"""# Tweet by @{author_username}

**Author:** {author_name} (@{author_username})
**Posted:** {created_at}

## Content

{text}

## Engagement

- **Likes:** {likes:,}
- **Retweets:** {retweets:,}
- **Replies:** {replies:,}
- **Views:** {views:,}
"""
    
    if all_media:
        markdown += "\n## Media\n\n"
        for media in all_media:
            media_type = media.get('type', 'unknown')
            if media_type == 'photo':
                url = media.get('url', '')
                markdown += f"- [Photo]({url})\n"
            elif media_type == 'video':
                url = media.get('url', '')
                markdown += f"- [Video]({url})\n"
    
    markdown += f"\n\n[View original tweet](https://x.com/{author_username}/status/{tweet.get('id', '')})"
    
    return markdown

import sys
import re

def extract_tweet_id(url_or_id):
    """Extract tweet ID from URL or return the ID directly"""
    # Check if it's a full URL
    url_pattern = r'(?:https?://)?(?:www\.)?(?:x\.com|twitter\.com)/\w+/status/(\d+)'
    match = re.search(url_pattern, url_or_id)
    if match:
        return match.group(1)
    
    # If it's just the ID, return as is
    if url_or_id.isdigit():
        return url_or_id
    
    # Try to extract just the numbers from the string
    numbers = re.findall(r'\d+', url_or_id)
    if numbers:
        return numbers[-1]  # Take the last number (likely the ID)
    
    return url_or_id

if __name__ == "__main__":
    print("=" * 60)
    print("推文内容抓取工具 / Tweet Content Fetcher")
    print("=" * 60)
    
    # Get tweet URL or ID from command line or prompt user
    if len(sys.argv) > 1:
        url_or_id = sys.argv[1]
    else:
        url_or_id = input("请输入推文链接或ID (例如: https://x.com/user/status/123456 或直接输入ID): ")
    
    # Extract tweet ID
    tweet_id = extract_tweet_id(url_or_id)
    print(f"\n正在抓取推文: {tweet_id}")
    print("-" * 60)
    
    # Fetch tweet
    data = fetch_tweet(tweet_id)
    
    if not data:
        print("\n❌ 抓取失败，请检查链接是否正确")
        sys.exit(1)
    
    # Generate filename based on tweet ID
    base_filename = f"tweet_{tweet_id}"
    
    # Save raw JSON
    json_filename = f"{base_filename}.json"
    with open(json_filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"✓ 原始JSON数据已保存: {json_filename}")
    
    # Format and save as markdown
    markdown_filename = f"{base_filename}.md"
    markdown_content = format_tweet(data)
    with open(markdown_filename, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    print(f"✓ 格式化内容已保存: {markdown_filename}")
    
    print("-" * 60)
    print("\n✅ 完成！")
    print(f"\n原始链接: https://x.com/i/status/{tweet_id}")
