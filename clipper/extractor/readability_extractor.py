from readability import Document
from .base import BaseExtractor

class ReadabilityExtractor(BaseExtractor):
    async def extract(self, page, url):
        html = await page.content()
        return Document(html).summary()
