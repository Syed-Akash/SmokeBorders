"""Renders thumb-<id>.html's #a/#b/#c to thumb-<id>-a.png etc. (1280x720). Usage: make_thumb.py helmsley"""
import asyncio, os, sys
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); sid = sys.argv[1]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1400, 'height': 2400})
        await pg.goto('file://' + os.path.join(HERE, f'thumb-{sid}.html')); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        for k in 'abc':
            if await pg.locator('#' + k).count(): await pg.locator('#' + k).screenshot(path=os.path.join(HERE, f'thumb-{sid}-{k}.png'))
        await b.close()
asyncio.run(main())
