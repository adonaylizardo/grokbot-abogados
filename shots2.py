import asyncio, glob
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h,d in [(1920,1080,'all'),(390,844,'phone')]:
      pg=await b.new_page(viewport={'width':w,'height':h})
      await pg.goto('http://127.0.0.1:8817/index.html#1'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
      n=await pg.evaluate('window.__deck.N')
      for i in range(n):
        await pg.evaluate(f'window.__deck.go({i})'); await pg.wait_for_timeout(120)
        await pg.screenshot(path=f'shots/{d}/slide-{i+1:02d}.png')
      await pg.close()
    await b.close()
asyncio.run(main())
def sheet(folder,out,cols,tw):
    fs=sorted(glob.glob(f'shots/{folder}/slide-*.png')); im0=Image.open(fs[0]); th=int(tw*im0.height/im0.width)
    rows=(len(fs)+cols-1)//cols; pad=16
    S=Image.new('RGB',(cols*(tw+pad)+pad,rows*(th+pad)+pad),(40,40,40))
    for k,f in enumerate(fs):
      S.paste(Image.open(f).convert('RGB').resize((tw,th),Image.LANCZOS),(pad+(k%cols)*(tw+pad),pad+(k//cols)*(th+pad)))
    S.save(out)
sheet('all','shots/contact-sheet.png',5,480); sheet('phone','shots/contact-sheet-phone.png',9,220)
