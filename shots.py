import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
PORT=8817
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':1920,'height':1080})
    await pg.goto(f'http://127.0.0.1:{PORT}/index.html#1'); await pg.evaluate('document.fonts.ready')
    n=await pg.evaluate('window.__deck.N')
    for i in range(n):
      await pg.evaluate(f'window.__deck.go({i})'); await pg.wait_for_timeout(250)
      await pg.screenshot(path=f'shots/all/slide-{i+1:02d}.png')
    for w,h,tag in [(390,844,'phone'),(1440,600,'short'),(1366,768,'laptop')]:
      q=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2 if tag=='phone' else 1)
      await q.goto(f'http://127.0.0.1:{PORT}/index.html#1'); await q.evaluate('document.fonts.ready')
      for i in range(n):
        await q.evaluate(f'window.__deck.go({i})'); await q.wait_for_timeout(150)
        await q.screenshot(path=f'shots/{tag}/slide-{i+1:02d}.png')
    await b.close()
  # contact sheets
  def sheet(folder,out,cols,tw):
    import glob
    fs=sorted(glob.glob(f'shots/{folder}/slide-*.png')); im0=Image.open(fs[0]); th=int(tw*im0.height/im0.width)
    rows=(len(fs)+cols-1)//cols; pad=16
    S=Image.new('RGB',(cols*(tw+pad)+pad,rows*(th+pad)+pad),(40,40,40))
    for k,f in enumerate(fs):
      t=Image.open(f).convert('RGB').resize((tw,th),Image.LANCZOS); S.paste(t,(pad+(k%cols)*(tw+pad),pad+(k//cols)*(th+pad)))
    S.save(out)
  sheet('all','shots/contact-sheet.png',5,480)
  sheet('phone','shots/contact-sheet-phone.png',9,220)
asyncio.run(main())
