# Facebook Page API in Python and JavaScript: followers, posts and engagement rate

Get the **followers, latest posts, likes, comments, shares and engagement rate** of public Facebook pages from Python or JavaScript, without a Meta app, page token or login.

Powered by the [Facebook Page Scraper](https://apify.com/lagenuina_agency/facebook-page-scraper) actor on Apify. Step-by-step tutorial: [Facebook engagement rate in Python](https://assa83.github.io/facebook-engagement-rate-python/).

## Quickstart

1. Create a free Apify account and copy your API token from [Settings → Integrations](https://console.apify.com/settings/integrations).
2. `export APIFY_TOKEN=your_token` (never put it in code).
3. Run the example:

```bash
pip install -r python/requirements.txt
python python/engagement.py barilla nutella lavazza
```

Real output from 25 December 2026:

```text
page               followers  posts  median interactions  avg engagement
Lavazza            1,053,896     12                   52         0.0052%
Barilla            2,740,658     12                 12.5         0.0006%
Nutella           29,616,295     12                   72         0.0003%
```

It also writes `posts.csv` with one row per post. JavaScript: `cd js && npm install && node example.mjs https://www.facebook.com/barilla`

## cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/lagenuina_agency~facebook-page-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://www.facebook.com/barilla"}], "maxPosts": 12}'
```

Main inputs: `startUrls` (pages, or single posts, reels and videos) and `maxPosts` (0 to 50 latest posts per page).

## Pricing

$0.0143 per page with its latest posts, $0.0067 per single post URL, on every Apify plan, platform usage included. Pages that are missing or not public are free.

## Limits

Public pages only. Up to 50 recent posts per page, sometimes fewer; no date filter and no comment texts. Views exist only for reels and videos.

## Disclaimer

Independent, not affiliated with or endorsed by Meta. Use it in line with the applicable terms and laws.

## License

[MIT](LICENSE) © Quelli di Carne Genuina
