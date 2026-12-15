import sys,struct
from PIL import Image, ImageDraw, ImageFont
atlas, lsd, out = sys.argv[1], sys.argv[2], sys.argv[3]
K = 4                                                   # the new sheet is 4x sharper: 1024x1024
base = Image.open(atlas).convert('RGBA').resize((256*K, 256*K), Image.LANCZOS)
face = {c: Image.open(f"{lsd}/cus_button_{c}ps.tga").convert('RGBA') for c in 'abxy'}
def disc(n):
    im = Image.new('RGBA', (n, n), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.ellipse((1, 1, n-2, n-2), fill=(24,24,26,255), outline=(130,130,135,255), width=max(2, n//28)); return im, d
def label(t):
    def f(n):
        im, d = disc(n); fn = ImageFont.load_default(size=int(n*(0.42 if len(t) > 1 else 0.55)))
        b = d.textbbox((0,0), t, font=fn); d.text(((n-(b[2]-b[0]))/2-b[0], (n-(b[3]-b[1]))/2-b[1]), t, font=fn, fill=(235,235,235,255)); return im
    return f
def options(n):
    im, d = disc(n)
    for k in (-1, 0, 1): y = n/2 + k*n*0.15; d.rounded_rectangle((n*0.3, y-n*0.04, n*0.7, y+n*0.04), n*0.04, fill=(235,235,235,255))
    return im
def create(n):
    im, d = disc(n); w = max(2, int(n*0.07)); c = (235,235,235,255)
    d.line((n*.5, n*.28, n*.5, n*.45), fill=c, width=w); d.line((n*.3, n*.38, n*.4, n*.48), fill=c, width=w); d.line((n*.7, n*.38, n*.6, n*.48), fill=c, width=w)
    d.ellipse((n*.4, n*.5, n*.6, n*.7), outline=c, width=w); return im
def ps_logo(n):
    im, d = disc(n); fn = ImageFont.load_default(size=int(n*0.42)); b = d.textbbox((0,0), 'PS', font=fn)
    d.text(((n-(b[2]-b[0]))/2-b[0], (n-(b[3]-b[1]))/2-b[1]), 'PS', font=fn, fill=(90,160,255,255)); return im
def faceimg(c): return lambda n: face[c].resize((n, n), Image.LANCZOS)
# the Wii buttons' boxes on TFU2's 256x256 button sheet (x0, y0, x1, y1), measured from the game's own picture
# each Wii button's whole slot on the 256x256 sheet (cleared), and its centre and size for the new icon
slot = {'A': (0,0,27,33), 'B': (27,0,53,33), 'MINUS': (53,0,79,33), 'PLUS': (79,0,104,33), 'HOME': (104,0,129,33),
        'C': (0,64,33,96), 'TWO': (33,64,59,96), 'ONE': (59,64,87,96), 'Z': (87,64,128,96)}
mid = {'A': (12.5,12.5,22), 'B': (40.5,15.5,22), 'MINUS': (65.5,12.5,22), 'PLUS': (91,12,22), 'HOME': (116,12,22),
       'C': (17,82,23), 'TWO': (46.5,82,22), 'ONE': (72.5,82,22), 'Z': (106.5,80.5,26)}
menus = {'A': faceimg('a'), 'B': faceimg('b'), 'MINUS': label('L1'), 'PLUS': label('R1'), 'HOME': ps_logo,
         'C': faceimg('a'), 'TWO': create, 'ONE': options, 'Z': label('R1')}
play = dict(menus, A=faceimg('x'), B=faceimg('y'), MINUS=label('RS'), PLUS=label('RS'))
def make(table):
    im = base.copy(); clear = Image.new('RGBA', (1, 1), (0,0,0,0))
    for k, (x0, y0, x1, y1) in slot.items():
        im.paste(clear.resize(((x1-x0)*K, (y1-y0)*K)), (x0*K, y0*K))
        cx, cy, sz = mid[k]; n = int(sz*K); ic = table[k](n)
        im.alpha_composite(ic, (int(cx*K - n/2), int(cy*K - n/2)))
    return im
def bmp(im, path):
    w, h = im.size; px = im.tobytes('raw', 'BGRA', 0, -1)
    open(path, 'wb').write(b'BM' + struct.pack('<IHHI', 54+len(px), 0, 0, 54) + struct.pack('<IiiHHIIiiII', 40, w, h, 1, 32, 0, len(px), 2835, 2835, 0, 0) + px)
name = 'tex_256x256_1D6A141D0E68261D_6'
m, p = make(menus), make(play)
bmp(m, f"{out}/{name}.bmp"); bmp(p, f"{out}/{name}_play.bmp")
prev = Image.new('RGBA', (2*136*K//2, 100*K//2), (60,60,60,255))
prev.alpha_composite(m.crop((0,0,136*K,100*K)).resize((136*K//2,100*K//2)), (0,0)); prev.alpha_composite(p.crop((0,0,136*K,100*K)).resize((136*K//2,100*K//2)), (136*K//2,0))
prev.convert('RGB').save(sys.argv[4]); print('ok')
