import requests
import time
import json
import os
from datetime import datetime

# -----------------------------
# Configuration
# -----------------------------
BASE_URL = "https://hacker-news.firebaseio.com/v0"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

MAX_PER_CATEGORY = 25
TOTAL_LIMIT = 122

# -----------------------------
# Helper Functions
# -----------------------------

def fetch_top_story_ids(limit=500):
    """Fetch top story IDs from HackerNews"""
    url = f"{BASE_URL}/topstories.json"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json()[:limit]
    except Exception as e:
        print(f"Error fetching top stories: {e}")
        return []


def fetch_story(story_id):
    """Fetch individual story details"""
    url = f"{BASE_URL}/item/{story_id}.json"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching story {story_id}: {e}")
        return None


def categorize_story(title):
    """Assign category based on keywords"""
    title_lower = title.lower()

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category
    return None


# -----------------------------
# Main Logic
# -----------------------------

def collect_stories():
    story_ids = fetch_top_story_ids()

    collected = []
    category_counts = {cat: 0 for cat in CATEGORIES}

    # -----------------------------
    # Phase 1: Fill category-wise (max 25 each)
    # -----------------------------
    for story_id in story_ids:
        if len(collected) >= TOTAL_LIMIT:
            break

        story = fetch_story(story_id)
        if not story or "title" not in story:
            continue

        assigned_category = categorize_story(story["title"])

        if assigned_category and category_counts[assigned_category] < MAX_PER_CATEGORY:
            data = {
                "post_id": story.get("id"),
                "title": story.get("title"),
                "category": assigned_category,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by", "unknown"),
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            collected.append(data)
            category_counts[assigned_category] += 1

    # Sleep after phase 1
    time.sleep(2)

    # -----------------------------
    # Phase 2: Fill remaining slots (fallback)
    # -----------------------------
    if len(collected) < TOTAL_LIMIT:
        print("\nFilling remaining slots...")

        for story_id in story_ids:
            if len(collected) >= TOTAL_LIMIT:
                break

            story = fetch_story(story_id)
            if not story or "title" not in story:
                continue

            # Avoid duplicates
            if any(s["post_id"] == story.get("id") for s in collected):
                continue

            assigned_category = categorize_story(story["title"])

            # Even if category full, allow filling
            if assigned_category:
                data = {
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": assigned_category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }

                collected.append(data)

    return collected[:TOTAL_LIMIT]

# -----------------------------
# Save Data
# -----------------------------

def save_to_json(data):
    if not os.path.exists("data"):
        os.makedirs("data")

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"\nCollected {len(data)} stories. Saved to {filename}")


# -----------------------------
# Run Script
# -----------------------------

if __name__ == "__main__":
    stories = collect_stories()
    save_to_json(stories)