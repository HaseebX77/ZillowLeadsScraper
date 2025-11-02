# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

import sqlite3
import csv

class ZillowScraperPipeline:
    def open_spider(self, spider):
        # SQLite setup
        self.conn = sqlite3.connect('zillow_agents.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS agents (
                name TEXT,
                phone_number TEXT,
                email TEXT,
                broker_address TEXT,
                company_link TEXT,
                rating TEXT,
                about_agent TEXT
            )
        ''')
        self.conn.commit()

        # CSV setup
        self.csv_file = open('zillow_agents.csv', 'w', newline='', encoding='utf-8')
        self.csv_writer = csv.writer(self.csv_file)
        self.csv_writer.writerow(['name','phone_number','email','broker_address','company_link','rating','about_agent'])

    def close_spider(self, spider):
        self.conn.close()
        self.csv_file.close()

    def process_item(self, item, spider):
        # Join broker address if it's a list
        broker_address = ' '.join(item.get('broker_address', [])) if isinstance(item.get('broker_address'), list) else item.get('broker_address', '')

        # Insert into SQLite
        self.cursor.execute('''
            INSERT INTO agents (name, phone_number, email, broker_address, company_link, rating, about_agent)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            item.get('name'),
            item.get('phone_number'),
            item.get('email'),
            broker_address,
            item.get('company_link'),
            item.get('rating'),
            item.get('about_agent')
        ))
        self.conn.commit()

        # Write to CSV
        self.csv_writer.writerow([
            item.get('name'),
            item.get('phone_number'),
            item.get('email'),
            broker_address,
            item.get('company_link'),
            item.get('rating'),
            item.get('about_agent')
        ])

        return item
