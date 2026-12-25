"""Compare the engagement rate of public Facebook pages: a table plus posts.csv.

Usage: python engagement.py barilla nutella lavazza
       python engagement.py https://www.facebook.com/nasa --posts 30
"""
import argparse
import csv
import os
import sys
from statistics import mean, median

from apify_client import ApifyClient

ACTOR = "lagenuina_agency/facebook-page-scraper"
COLUMNS = ["page", "date", "type", "likes", "comments", "shares", "views", "engagement_pct", "url", "caption"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("pages", nargs="+", help="page names or URLs")
    p.add_argument("--posts", type=int, default=12, help="latest posts per page, max 50")
    a = p.parse_args()
    token = os.environ.get("APIFY_TOKEN") or sys.exit("Set APIFY_TOKEN first")

    urls = [x if x.startswith("http") else f"https://www.facebook.com/{x}" for x in a.pages]
    client = ApifyClient(token)
    run = client.actor(ACTOR).call(run_input={"startUrls": [{"url": u} for u in urls], "maxPosts": a.posts})

    rows, table = [], []
    for page in client.dataset(run["defaultDatasetId"]).iterate_items():
        if page.get("error"):
            print(f"skipped {page['url']}: {page['error']}")
            continue
        mine = []
        for post in page["posts"]:
            counts = [post["likes"], post["comments"], post["shares"]]
            if None in counts or not page["followers"]:
                continue  # a hidden number is not a zero
            total = sum(counts)
            mine.append({**post, "page": page["title"], "total": total,
                         "engagement_pct": round(100 * total / page["followers"], 5)})
        rows += mine
        if mine:
            table.append((page["title"], page["followers"], mine))

    with open("posts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    table.sort(key=lambda t: mean(r["engagement_pct"] for r in t[2]), reverse=True)
    print(f"{'page':<16}{'followers':>12}{'posts':>7}{'median interactions':>21}{'avg engagement':>16}")
    for name, followers, mine in table:
        print(f"{name[:15]:<16}{followers:>12,}{len(mine):>7}{median(r['total'] for r in mine):>21g}"
              f"{mean(r['engagement_pct'] for r in mine):>15.4f}%")
    for name, _, mine in table:
        best = max(mine, key=lambda r: r["total"])
        print(f"best of {name}: {best['total']} interactions, {best['type']}, {best['date'][:10]}, {best['url']}")


if __name__ == "__main__":
    main()
