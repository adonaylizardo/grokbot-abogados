"""QR for the signup slide: EC L, quiet zone 4, dark on light. Writes assets/qr-grokbot.svg + .png and decode-verifies."""
import qrcode, numpy as np, cv2
from PIL import Image
URL="https://grok.com/plans/referral/?sku=sku_iFHd43ge7daR&interval=MONTHLY&code=X3GF-G97A-Z6XF-2D0H#subscribe"
q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_L,box_size=1,border=0); q.add_data(URL); q.make(fit=True)
M=np.array(q.get_matrix(),dtype=bool); n=M.shape[0]; Q=4; S=n+2*Q
path=''.join(f'M{x+Q} {y+Q}h1v1h-1z' for y in range(n) for x in range(n) if M[y,x])
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" shape-rendering="crispEdges"><rect width="{S}" height="{S}" fill="#ffffff"/><path fill="#0a0a0a" d="{path}"/></svg>'
open('assets/qr-grokbot.svg','w').write(svg)
mod=20; img=np.full((S*mod,S*mod),255,np.uint8)
for y in range(n):
  for x in range(n):
    if M[y,x]: img[(y+Q)*mod:(y+Q+1)*mod,(x+Q)*mod:(x+Q+1)*mod]=10
Image.fromarray(img).save('assets/qr-grokbot.png')
v=cv2.QRCodeDetector().detectAndDecode(img)[0]
print('version',q.version,'modules',n,'cv2 decode ok:',v==URL)
try:
  from pyzbar.pyzbar import decode
  r=decode(Image.fromarray(img)); print('zbar decode ok:', bool(r) and r[0].data.decode()==URL)
except Exception as e: print('zbar unavailable:',e)
