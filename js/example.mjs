// Usage: node example.mjs https://www.facebook.com/barilla
import { ApifyClient } from 'apify-client';

if (!process.env.APIFY_TOKEN) throw new Error('Set APIFY_TOKEN first');
const urls = process.argv.slice(2);
if (!urls.length) urls.push('https://www.facebook.com/barilla');

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('lagenuina_agency/facebook-page-scraper').call({ startUrls: urls.map((url) => ({ url })), maxPosts: 12 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const page of items) {
    if (page.error) { console.log(`${page.url}: ${page.error}`); continue; }
    console.log(`${page.title}: ${page.followers} followers, ${page.postsCount} posts`);
    for (const p of page.posts) console.log(`  ${p.date?.slice(0, 10)} ${p.type} ${p.likes} likes, ${p.comments} comments, ${p.shares} shares`);
}
