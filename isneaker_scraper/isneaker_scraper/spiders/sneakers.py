import scrapy

class SneakersSpider(scrapy.Spider):
    name = "sneakers"
    allowed_domains = ["isneaker.eu"]
    start_urls = ["https://www.isneaker.eu/product-catalog/mens-shoes"]

    def parse(self, response):
        for product in response.css("div.product"):
            yield {
                "name": product.css("h3.product-title a::text").get(default="").strip(),
                "price": product.css("span.product-price::text").get(default="").strip(),
                "link": response.urljoin(product.css("h3.product-title a::attr(href)").get()),
            }

