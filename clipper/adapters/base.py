class BaseAdapter:
    def match(self, url): return False
    async def preprocess(self, page): pass
    async def extract(self, page): return None
