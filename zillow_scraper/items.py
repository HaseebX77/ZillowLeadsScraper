# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class ZillowScraperItem(scrapy.Item):
    name = scrapy.Field()
    phone_number = scrapy.Field()
    email = scrapy.Field()
    broker_address = scrapy.Field()
    company_link = scrapy.Field()
    rating = scrapy.Field()
    about_agent = scrapy.Field()
