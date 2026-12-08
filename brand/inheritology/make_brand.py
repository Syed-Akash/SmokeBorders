"""Renders Inheritology channel art from brand.html: logo.png 800x800, banner.png 2560x1440, watermark.png 150x150."""
import asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 2600, 'height': 3000})
        await pg.goto('file://' + os.path.join(HERE, 'brand.html')); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        for el, name in (('#logo', 'logo.png'), ('#banner', 'banner.png'), ('#mark', 'watermark.png')):
            await pg.locator(el).screenshot(path=os.path.join(HERE, name), omit_background=True)
        await b.close()
asyncio.run(main())
