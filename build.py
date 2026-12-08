"""Write data/feed.json, which index.html reads. Run: python3 build.py"""
import json

from jobfeed.feed import fresher_feed, load

feed = fresher_feed(load())
with open("data/feed.json", "w") as f:
    json.dump(feed, f, indent=1)
print(f"{len(feed)} fresher jobs written to data/feed.json")
