import os
from playwright.async_api import async_playwright
from playwright_stealth import Stealth
from clipper.config import USER_AGENT

class BrowserManager:
    async def __aenter__(self):
        self.p = await async_playwright().start()
        
        user_data_dir = os.path.join(os.getcwd(), "browser_data")
        
        self.context = await self.p.chromium.launch_persistent_context(
            user_data_dir,
            headless=True,
            args=['--disable-blink-features=AutomationControlled'],
            user_agent=USER_AGENT,
            viewport={'width': 1920, 'height': 1080}
        )
        await Stealth().apply_stealth_async(self.context)
        return self.context

    async def new_page(self):
        page = await self.context.new_page()
        return page

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.context.close()
        await self.p.stop()
