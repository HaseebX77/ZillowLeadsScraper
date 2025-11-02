Zillow Leads Scraper

Scrapy + SeleniumBase project to harvest real-estate agent leads from Zillow listing pages (agent profiles).
Builds a real-world, resume-ready demo that bypasses basic bot protection with SeleniumBase for rendering, and exports clean results to CSV and SQLite for easy analysis and sharing.

✅ Key features

Hybrid approach: Scrapy for project structure + pipeline management, SeleniumBase for headless browser rendering and bot-evasion (Cloudflare / JS heavy pages).

Scrapes agent profiles (name, phones, emails, broker address, company link, rating, about text).

Smart extraction: collects all text blocks from the profile info area and classifies lines into phone(s), email(s) and address parts (joins address parts).

Cleans noisy text (e.g. removes "See license information" lines).

Saves data to:

zillow_agents.csv (for quick preview / sharing)

zillow_agents.db (SQLite) — production-ready local DB for demos and queries

Configurable: pages to scan, number of profiles, delays, headless/headed mode.

Designed to be resume- and portfolio-friendly (small, reproducible runs — e.g., 10 pages).

