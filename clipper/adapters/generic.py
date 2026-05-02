from .base import BaseAdapter

class GenericAdapter(BaseAdapter):
    def match(self, url): return True
