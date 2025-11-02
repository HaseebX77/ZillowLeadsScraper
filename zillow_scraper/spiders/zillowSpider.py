import scrapy
import time
import random
import re
from seleniumbase import SB
from ..items import ZillowScraperItem

class ZillowspiderSpider(scrapy.Spider):
    name = "zillow_agents_selenium"

    start_urls = [
        "https://www.zillow.com/professionals/real-estate-agent-reviews/downtown-los-angeles-ca/?specialties=buyers-agent&page=1"
    ]

    def start_requests(self):
        yield scrapy.Request(url=self.start_urls[0], callback=self.parse_with_selenium)

    def parse_with_selenium(self, response):
        with SB(uc=True, test=False, headed=False) as sb:
            all_agent_links = []

            # --- STEP 1: Loop through first 10 pages ---
            for page in range(1, 11):
                url = f"https://www.zillow.com/professionals/real-estate-agent-reviews/downtown-los-angeles-ca/?specialties=buyers-agent&page={page}"
                self.logger.info(f"📄 Visiting page {page}: {url}")
                sb.uc_open_with_reconnect(url, 4)
                time.sleep(random.uniform(4, 7))

                agent_links = sb.find_elements('//a[contains(@class, "StyledCard") and @href]')
                self.logger.info(f"🔍 Found {len(agent_links)} agent links on page {page}")

                for link_elem in agent_links:
                    href = link_elem.get_attribute("href")
                    if href and "zillow.com/profile" in href:
                        all_agent_links.append(href)

            self.logger.info(f"✅ Collected total {len(all_agent_links)} agent links.\n")

            # --- STEP 2: Visit each agent profile ---
            for idx, link in enumerate(all_agent_links, start=1):
                self.logger.info(f"➡️ Visiting agent {idx}/{len(all_agent_links)}: {link}")
                try:
                    sb.uc_open_with_reconnect(link, 4)
                    time.sleep(random.uniform(3, 6))

                    item = ZillowScraperItem()
                    item["company_link"] = link

                    # --- Basic info ---
                    item["name"] = sb.get_text("//h1") if sb.is_element_visible("//h1") else ""
                    item["about_agent"] = (
                        sb.get_text('//div[@class="GetToKnowMe__StyledLinkContainer-sc-d3463a-0 ZVqzL"]')
                        if sb.is_element_visible('//div[@class="GetToKnowMe__StyledLinkContainer-sc-d3463a-0 ZVqzL"]')
                        else ""
                    )

                    # --- Rating ---
                    item["rating"] = sb.get_text(".kwCbKi .gaCWqj") if sb.is_element_visible(".kwCbKi .gaCWqj") else ""

                    # --- Full info block ---
                    try:
                        full_block = sb.get_text('//div[@class="Flex-c11n-8-107-0__sc-n94bjd-0 cJVBTO"]')
                    except:
                        full_block = ""

                    phones, emails, address_parts = [], [], []

                    if full_block:
                        for line in full_block.split("\n"):
                            line = line.strip()
                            if not line or "See license information" in line:
                                continue
                            if re.search(r"\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}", line):
                                phones.append(line)
                            elif "@" in line:
                                emails.append(line)
                            else:
                                address_parts.append(line)

                    item["phone_number"] = ", ".join(phones)
                    item["email"] = ", ".join(emails)
                    item["broker_address"] = " ".join(address_parts)

                    self.logger.info(f"✅ Scraped: {item['name']}")
                    yield item

                except Exception as e:
                    self.logger.error(f"❌ Error visiting {link}: {e}")
