import asyncio, json, sys
from playwright.async_api import async_playwright
FR=json.load(open('/home/claude/b4/frames.json'))
only=sys.argv[1:]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=await b.new_page(viewport={"width":1500,"height":1000})
    await pg.goto("file:///home/claude/b4/all.html"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
    for fid,(w,h) in FR.items():
      if only and fid not in only: continue
      el=await pg.query_selector('#'+fid)
      await el.screenshot(path=f'/home/claude/b4/out/{fid}.png')
    await b.close()
asyncio.run(main())
