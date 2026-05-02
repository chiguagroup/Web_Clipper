import trafilatura
from .base import BaseExtractor

class TrafilaturaExtractor(BaseExtractor):
    async def extract(self, page, url):
        html = await page.content()
        return trafilatura.extract(html, output_format="html")
