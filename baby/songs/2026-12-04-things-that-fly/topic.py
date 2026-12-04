"""Topic file for ONE song: "Up, Up, Who Can Fly?" (things that fly)."""
import math
from PIL import Image, ImageDraw
from chars import canvas, face, finish

TITLE = 'Up, Up, Who Can Fly?'
TOPIC = 'things that fly'
VOICE = 'af_heart'
INTRO_LINE = "Hi friends! It's Tavo! It's a windy day and my kite wants to fly. Who else is up in the sky? Let's sing!"
OUTRO_LINE = "Bye bye, friends! Wave goodbye to the sky! See you next time with Tavo!"
CHORUS_TITLE = 'Up, up, high!'
OUTRO_TITLE = 'Bye bye, sky!'

SKY = dict(top=(120, 190, 255), bot=(215, 238, 255), col=(60, 120, 220), scene='sky')
THEMES = {
    'title':   SKY,
    'kite':    dict(SKY, col=(235, 90, 60)),
    'balloon': dict(SKY, col=(220, 40, 70)),
    'bird':    dict(SKY, col=(40, 130, 220)),
    'plane':   dict(SKY, col=(110, 90, 200)),
    'fly':     SKY,
    'end':     SKY,
}

VERSES = [
    dict(guest='kite', word='KITE', theme='kite', motion='fly'),
    dict(guest='balloon', word='BALLOON', theme='balloon', motion='bounce'),
    dict(guest='bird', word='BIRD', theme='bird', motion='fly'),
    dict(guest='plane', word='PLANE', theme='plane', motion='fly'),
]

THUMB = dict(lines=['Up, Up,', 'Who Can Fly?'], theme='title')


def kite(mouth_open=False, blink=False, size=440):
    """Diamond kite in four colour panels with a wavy tail and little bows."""
    S = 880; im, d = canvas(S); c = S / 2
    T, B, Lx, Rx = (c, c - S * 0.42), (c, c + S * 0.26), (c - S * 0.30, c - S * 0.12), (c + S * 0.30, c - S * 0.12)
    M = (c, c - S * 0.12)
    d.polygon([T, Rx, M], fill=(255, 120, 80)); d.polygon([Rx, B, M], fill=(255, 200, 60))
    d.polygon([B, Lx, M], fill=(255, 120, 80)); d.polygon([Lx, T, M], fill=(255, 200, 60))
    d.line([T, Rx, B, Lx, T], fill=(190, 70, 40), width=9, joint='curve')
    pts = [(c + S * 0.06 * math.sin(k / 3.0), B[1] + k * S * 0.012) for k in range(16)]
    d.line(pts, fill=(120, 80, 160), width=8)
    for k in (5, 11):
        x, y = pts[k]
        d.polygon([(x, y), (x - 26, y - 16), (x - 26, y + 16)], fill=(90, 190, 110))
        d.polygon([(x, y), (x + 26, y - 16), (x + 26, y + 16)], fill=(90, 190, 110))
    face(d, c, c - S * 0.10, S * 0.15, mouth_open, blink)
    return finish(im, size)


def balloon(mouth_open=False, blink=False, size=440):
    """Round red balloon with a shine, a little knot and a curly string."""
    S = 880; im, d = canvas(S); c = S / 2
    R, RD = (235, 60, 80), (170, 30, 50)
    d.ellipse([c - S * 0.32, c - S * 0.42, c + S * 0.32, c + S * 0.24], fill=R, outline=RD, width=9)
    d.polygon([(c, c + S * 0.22), (c - S * 0.05, c + S * 0.30), (c + S * 0.05, c + S * 0.30)], fill=RD)
    pts = [(c + S * 0.04 * math.sin(k / 2.0), c + S * 0.30 + k * S * 0.011) for k in range(16)]
    d.line(pts, fill=(90, 90, 110), width=6)
    d.ellipse([c - S * 0.22, c - S * 0.32, c - S * 0.12, c - S * 0.16], fill=(255, 190, 200))
    face(d, c, c - S * 0.06, S * 0.18, mouth_open, blink)
    return finish(im, size)


def bird(mouth_open=False, blink=False, size=440):
    """Round little blue bird with a yellow beak, a wing and two tail feathers."""
    S = 880; im, d = canvas(S); c = S / 2
    Bl, BD = (90, 170, 240), (40, 110, 190)
    d.polygon([(c + S * 0.26, c + S * 0.02), (c + S * 0.44, c - S * 0.12), (c + S * 0.42, c + S * 0.10)], fill=BD)
    d.ellipse([c - S * 0.34, c - S * 0.30, c + S * 0.34, c + S * 0.34], fill=Bl, outline=BD, width=9)
    d.ellipse([c - S * 0.20, c + S * 0.02, c + S * 0.18, c + S * 0.30], fill=(220, 240, 255))
    d.ellipse([c + S * 0.02, c - S * 0.02, c + S * 0.32, c + S * 0.18], fill=BD)
    d.polygon([(c - S * 0.34, c - S * 0.02), (c - S * 0.46, c + S * 0.03), (c - S * 0.33, c + S * 0.08)], fill=(255, 190, 40))
    d.ellipse([c - S * 0.06, c - S * 0.40, c + S * 0.06, c - S * 0.26], fill=BD)
    face(d, c - S * 0.12, c - S * 0.06, S * 0.15, mouth_open, blink)
    return finish(im, size)


def plane(mouth_open=False, blink=False, size=440):
    """Folded white paper plane with a soft crease and a face on its body."""
    S = 880; im, d = canvas(S); c = S / 2
    W, WD, G = (250, 250, 255), (120, 130, 170), (215, 222, 240)
    nose, tailT, tailB, mid = (c + S * 0.44, c - S * 0.02), (c - S * 0.42, c - S * 0.32), (c - S * 0.40, c + S * 0.26), (c - S * 0.18, c + S * 0.02)
    d.polygon([nose, tailT, mid], fill=W, outline=WD)
    d.polygon([nose, mid, tailB], fill=G, outline=WD)
    d.polygon([nose, mid, (c - S * 0.24, c + S * 0.14)], fill=(195, 205, 232))
    d.line([nose, tailT, mid, nose, tailB, mid], fill=WD, width=8, joint='curve')
    face(d, c - S * 0.02, c - S * 0.07, S * 0.14, mouth_open, blink)
    return finish(im, size)


GUESTS = {'kite': kite, 'balloon': balloon, 'bird': bird, 'plane': plane}

if __name__ == '__main__':
    sheet = Image.new('RGBA', (1800, 480), (215, 238, 255, 255))
    for k, f in enumerate([kite, balloon, bird, plane]):
        sheet.alpha_composite(f(k % 2 == 0, False, 440), (k * 450, 20))
    sheet.convert('RGB').save('guests.jpg', quality=88)
