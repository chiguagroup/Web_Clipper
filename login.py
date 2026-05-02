import asyncio
import os
from playwright.async_api import async_playwright

async def main():
    print("正在启动带有持久化数据的浏览器...")
    print("请在弹出的浏览器中登录 知乎、X (Twitter) 等账号。")
    print("登录完成后，请直接关闭浏览器窗口，登录状态将会自动保存！")
    
    user_data_dir = os.path.join(os.getcwd(), "browser_data")
    
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir,
            headless=False,
            viewport={'width': 1920, 'height': 1080}
        )
        page = await context.new_page()
        await page.goto("https://www.zhihu.com/")
        
        try:
            await page.wait_for_event("close", timeout=0)
        except Exception:
            pass
        
        print("浏览器已关闭，Cookie 和登录状态已保存。")

if __name__ == "__main__":
    asyncio.run(main())