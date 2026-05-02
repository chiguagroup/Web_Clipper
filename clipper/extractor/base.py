class BaseExtractor:
    async def extract(self, page, url):
        raise NotImplementedError
