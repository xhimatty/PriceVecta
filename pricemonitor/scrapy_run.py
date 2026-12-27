from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings


settings = get_project_settings()
process = CrawlerProcess(settings)

process.crawl('konga')
process.crawl('jumia')
process.crawl('solatonline')

process.start()