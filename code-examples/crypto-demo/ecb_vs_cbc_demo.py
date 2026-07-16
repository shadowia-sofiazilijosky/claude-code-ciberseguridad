from PIL import Image, ImageDraw
import numpy as np
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

W, H = 240, 240
img = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(img)
# Original simple geometric graphic (not any existing logo/character)
d.rectangle([0,0,W,H], fill=(245,245,245))
d.ellipse([40,40,200,200], fill=(138,109,59))   # gold circle
d.ellipse([80,80,160,160], fill=(26,26,26))     # dark inner circle
d.rectangle([100,20,140,220], fill=(183,156,106))  # vertical bar
d.polygon([(20,220),(120,140),(220,220)], fill=(26,26,26))  # triangle base

img.save('original_plano.png')

data = img.tobytes()
key = b'0123456789ABCDEF'  # clave de demostración, 16 bytes

# ECB: mismo bloque de texto plano -> mismo bloque cifrado (patrones visibles)
cipher_ecb = AES.new(key, AES.MODE_ECB)
padded = pad(data, AES.block_size)
ecb_encrypted = cipher_ecb.encrypt(padded)
ecb_img_bytes = ecb_encrypted[:len(data)]
img_ecb = Image.frombytes('RGB', (W,H), ecb_img_bytes)
img_ecb.save('cifrado_ecb.png')

# CBC: con IV aleatorio, no se ven patrones
iv = b'ABCDEFGHIJKLMNOP'
cipher_cbc = AES.new(key, AES.MODE_CBC, iv)
cbc_encrypted = cipher_cbc.encrypt(padded)
cbc_img_bytes = cbc_encrypted[:len(data)]
img_cbc = Image.frombytes('RGB', (W,H), cbc_img_bytes)
img_cbc.save('cifrado_cbc.png')

# Compose a 3-panel comparison figure
combo = Image.new('RGB', (W*3+40, H+60), 'white')
combo.paste(img, (0,50))
combo.paste(img_ecb, (W+20,50))
combo.paste(img_cbc, (2*W+40,50))
d2 = ImageDraw.Draw(combo)
d2.text((W//2-60, 15), "Original", fill=(26,26,26))
d2.text((W+20+W//2-90, 15), "Cifrado ECB (patron visible)", fill=(26,26,26))
d2.text((2*W+40+W//2-90, 15), "Cifrado CBC (sin patron)", fill=(26,26,26))
combo.save('comparacion_ecb_cbc.png')
print("saved")
