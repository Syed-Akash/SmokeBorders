"""Inheritology (was The Last Word), episode 1 (Leona Helmsley's will), rebuilt 7 Dec 2026 in the owner's reference style:
short punchy narration (Eric voice), documents and objects on a lit desk, people cut out of real photos under a spotlight,
props that pop in, dark tags and big yellow words, maps only where geography matters; real music and soft matched sounds.
Facts: lastword/helmsley/FACTS.md (sources listed in the story). Will text on screen is only wording quoted in the record.
Run: python3 tools/storyboard/lw_helmsley2.py   (writes studio/doc/stories/lw-helmsley.json)"""
import json, math, os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'studio', 'doc', 'stories', 'lw-helmsley.json')
OLD = json.load(open(OUT)) if os.path.exists(OUT) else {}

# ---------------------------------------------------------------- sizes, so the camera can frame things
SZ = {'collar': (640, 760), 'tiara': (700, 420), 'gavel': (520, 560), 'pen': (660, 70), 'glasses': (520, 200), 'cash': (720, 460), 'cal': (520, 600),
      'rose': (520, 260), 'candle': (260, 420), 'key': (640, 560), 'envelope': (1000, 560)}
def size(it):
    s = it.get('s', 1); k = it['k']
    if k in SZ: w, h = SZ[k]; return w * s, h * s
    w = it.get('w', 1100)
    if k == 'paper':
        ch = len(' '.join(it.get('lines', []))); fs = it.get('size') or (46 if ch < 160 and not it.get('head') else 40 if ch < 320 and not it.get('head') else 34)
        cpl = max(10, (w - 220) / (fs * (.6 if it.get('font') != 'serif' else .5))); n = sum(max(1, math.ceil(len(l) / cpl)) for l in it.get('lines', []))
        h = 120 + (230 if it.get('head') else 0) + (90 if it.get('title') else 0) + n * fs * 1.5 + len(it.get('lines', [])) * fs * .68 + (260 if it.get('sign') else 90)
        return w * s, max(h, w * (.7 if it.get('head') or it.get('sign') else .42)) * s
    if k == 'ledger': return w * s, (280 + len(it.get('rows', [])) * 120) * s
    if k == 'photo': return w * s, w * (1.35 if it.get('tall') else .8) * s
    if k == 'card': return w * s, w * .6 * s
    if k == 'book': return w * s, w * .62 * s
    if k == 'cheque': return w * s, w * .42 * s
    return w * s, 600 * s
def fit(it, margin=.8, tight=None):
    """Camera key [x, y, z] that shows the whole item with room around it (and above the subtitles)."""
    w, h = size(it); z = min(3200 * margin / w, 1800 * .7 / h, tight or 2.6)
    return [it['x'], it['y'] + 1800 / z * .05, round(z, 3)]

def vis(it, key):
    """Fraction of the item inside the frame for camera key [x, y, z] (16:9, table 3200 x 1800)."""
    w, h = size(it); x, y, z = key; vw, vh = 3200 / z, 1800 / z
    ix = max(0, min(x + vw / 2, it['x'] + w / 2) - max(x - vw / 2, it['x'] - w / 2)); iy = max(0, min(y + vh / 2, it['y'] + h / 2) - max(y - vh / 2, it['y'] - h / 2))
    return ix * iy / (w * h)
def ok(items, key, focus):
    for i, it in enumerate(items):
        f = vis(it, key)
        if i == focus and f < .985: return False
        if i != focus and .06 < f < .985: return False
    return True
def solve(items, key, focus):
    """The nearest framing to `key` where the focus item is whole and every other item is whole or clearly out."""
    if ok(items, key, focus): return key
    best = None
    for zm in (1, .95, 1.05, .9, 1.1, .85, 1.2, .8, 1.3, .75, .7, 1.45, .65, .6, 1.6, .55, .5):
        for dx in range(-900, 901, 75):
            for dy in range(-600, 601, 75):
                k = [key[0] + dx, key[1] + dy, round(key[2] * zm, 3)]
                if ok(items, k, focus):
                    cost = abs(1 - zm) * 4000 + abs(dx) + abs(dy)
                    if best is None or cost < best[0]: best = (cost, k)
        if best and best[0] < abs(1 - zm) * 4000 + 300: break
    return best[1] if best else key
def nearest(items, key): return min(range(len(items)), key=lambda i: (items[i]['x'] - key[0]) ** 2 + (items[i]['y'] - key[1]) ** 2)
def settle(d):
    """Run the framing solver on a desk shot's start and end camera."""
    items = d['items']; cam = d['cam']
    d['cam'] = [solve(items, cam[0], nearest(items, cam[0])), solve(items, cam[-1], nearest(items, cam[-1]))]
    return d

def T(items, cam=None, frm=0, to=None, bg='walnut', lamp=None, **k):
    """A desk shot. The camera frames item `frm` at the start and item `to` at the end (whole, with room)."""
    to = frm if to is None else to
    a, b = fit(items[frm]), fit(items[to])
    if frm == to: a = [a[0], a[1], round(a[2] * .9, 3)]   # one subject: a slow push in
    d = {"shot": "table", "bg": bg, "items": items, "cam": cam or [a, b], "focus": [items[frm]['x'], items[frm]['y']], "dof": k.pop('dof', .55)}
    if to != frm: d.update(focus2=[items[to]['x'], items[to]['y']], focusAt=k.pop('focusAt', 2.2))
    if lamp: d['lamp'] = lamp
    d.update(k); return settle(d)
def P(*lines, **k): d = {"k": "paper", "x": 1600, "y": 900, "w": 1150, "lines": list(lines), "r": -.02}; d.update(k); return d
def L(title, rows, **k): d = {"k": "ledger", "x": 1600, "y": 900, "w": 1600, "title": title, "rows": rows, "r": -.012}; d.update(k); return d
def R(who, note='', amount=None, at=0, **k): d = {"who": who, "note": note, "at": at}; (amount is not None and d.update(amount=amount)); d.update(k); return d
def C(text, sub='', **k): d = {"k": "card", "x": 1600, "y": 900, "w": 760, "text": text, "sub": sub, "r": -.03}; d.update(k); return d
def CAL(day, month, year, wd='', **k): d = {"k": "cal", "x": 1600, "y": 900, "day": day, "month": month, "year": year, "wd": wd, "r": -.05}; d.update(k); return d
def PH(img, cap='', **k): d = {"k": "photo", "img": img, "x": 1600, "y": 900, "w": 1000, "cap": cap, "r": -.04}; d.update(k); return d
def O(k_, x, y, **k): d = {"k": k_, "x": x, "y": y}; d.update(k); return d
def SO(k_, **k): d = {"k": k_}; d.update(k); return d   # a prop on a stage or map shot (x, y as screen fractions, or lon, lat)
def ST(**k): d = {"shot": "stage"}; d.update(k); return d
def SAT(**k): d = {"shot": "sat"}; d.update(k); return d
def BIG(text, at=.5, y=.2, x=.5): return {"x": x, "y": y, "text": text, "kind": "big", "at": at}
def TAG(text, at=.3, x=.5, y=.2): return {"x": x, "y": y, "text": text, "at": at}
LEO = lambda **k: dict({"img": "leona", "x": .5, "y": .87, "h": 560, "at": .15, "crop": .5}, **k)          # head and shoulders
LEOFULL = lambda **k: dict({"img": "leona", "x": .5, "y": .86, "h": 600, "at": .15}, **k)                    # the 1988 booking photo, placard and all
def B(say, scene, **k): d = {"say": say, "scene": scene}; d.update(k); return d

W_OPEN = "I, LEONA M. HELMSLEY, a resident of the State, City and County of New York, declare this to be my Last Will and Testament."
W_TOMB = "I direct that my Trustees arrange for the Mausoleums to be acid washed or steam cleaned at least once a year."
W_DOG = "I leave my dog Trouble, if she survives me, to my brother ALVIN ROSENTHAL, if he survives me,"
W_GRAVE = "unless such beneficiary visits the grave of my late son JAY PANZIRER, at least once each calendar year,"
W_REG = "My Trustees shall have placed in the Helmsley Mausoleum a register to be signed by each visitor"
W_12M = "I leave the sum of Twelve Million Dollars ($12,000,000) to the Trustees of the LEONA HELMSLEY JULY 2005 TRUST,"
W_BURY = "I direct that when my dog, Trouble, dies, her remains shall be buried next to my remains in the Helmsley Mausoleum"
W_OUT = "I have not made any provisions in this Will for my grandson CRAIG PANZIRER or my granddaughter MEEGAN PANZIRER for reasons which are known to them."
NY, GREEN, SAR, SLEEPY = [-73.97, 40.76], [-73.62, 41.03], [-82.53, 27.34], [-73.86, 41.09]
FAMILY = lambda at0=0: [  # the family on a cork board: index cards joined by red string
    C("LEONA", "1920 – 2007", x=1600, y=380, w=600, at=at0), C("JAY PANZIRER", "her only son · died 1982", x=1600, y=860, w=700, at=at0 + .6),
    C("DAVID", "grandson", x=640, y=1420, w=520, at=at0 + 1.2), C("WALTER", "grandson", x=1280, y=1420, w=520, at=at0 + 1.4),
    C("CRAIG", "grandson", x=1920, y=1420, w=520, at=at0 + 1.6), C("MEEGAN", "granddaughter", x=2560, y=1420, w=520, at=at0 + 1.8)]
STRINGS = lambda at0=0: [[1600, 470, 1600, 770, at0 + .5], [1600, 950, 640, 1330, at0 + 1.1], [1600, 950, 1280, 1330, at0 + 1.3], [1600, 950, 1920, 1330, at0 + 1.5], [1600, 950, 2560, 1330, at0 + 1.7]]
def board(**k): d = {"shot": "table", "bg": "cork", "items": FAMILY(k.pop('at0', 0)), "strings": STRINGS(k.pop('sat0', 0)), "cam": k.pop('cam', [[1600, 900, 1.0], [1600, 900, 1.08]]), "focus": [1600, 900], "dof": .2, "shaft": False}; d.update(k); return settle(d)

# ======================================================================= COLD OPEN
intro = [
 B("In July 2005, a very rich old woman signed her will.", T([CAL(15, "July", 2005, "Friday", x=1000, y=900), P(W_OPEN, x=2300, y=950, head=True, w=1100)], frm=0, to=1, focusAt=2.0),
   cam={"lon": -74, "lat": 40.7, "scale": 3000}),
 B("It tells you where she wants to be buried. And how often her tomb should be cleaned.", ST(bg={"img": "mausoleum", "dark": .35}, push=.1, tags=[TAG("SLEEPY HOLLOW CEMETERY", .6, y=.18)])),
 B("Once a year. With acid, or with steam.", T([P("[...]", W_TOMB, "[...]", hl=[1], hlAt=.2, rate=5)], tags=[BIG("ONCE A YEAR", 1.6, y=.17)])),
 B("It tells you which grandchildren get ten million dollars.", board(tags=[BIG("$10,000,000", 1.2, y=.16)])),
 B("And which get nothing at all.", board(at0=-9, sat0=-9, cam=[[1900, 1250, 1.6], [2240, 1350, 1.85]], items=FAMILY(-9) + [O("note", 1800, 1560, text="NOTHING", at=.6, size=70), O("note", 2440, 1560, text="NOTHING", at=1.1, size=70)], strings=STRINGS(-9))),
 B("But one line ended up on the front page of every paper in America.", T([P("[...]", W_DOG, "[...]", W_12M, "[...]", w=1200)], tags=[])),
 B("Twelve million dollars. For a dog.", T([P("[...]", W_12M, "[...]", x=1000, hl=[1], hlAt=.1, rate=6), O("collar", 2650, 950, name="TROUBLE", s=1.0, r=.25)], frm=0, to=1, focusAt=1.4, tags=[BIG("$12,000,000", 2.0, y=.17)])),
 B("A small white Maltese. Her name was Trouble.", T([PH("maltese", "a Maltese, like Trouble", x=1150, w=900, polaroid=True, bw=False, r=-.05), O("collar", 2450, 1000, name="TROUBLE", s=.85, r=.2)], frm=0, to=1, focusAt=2.2)),
 B("That's the joke everyone remembers.", ST(bg={"img": "parklane", "dark": .6}, tags=[BIG("THE RICHEST DOG IN NEW YORK?", .4, y=.45)])),
 B("But the dog was the small part. There were billions more.", ST(bg={"img": "helmsleybldg", "dark": .5}, props=[SO("cash", x=.5, y=.66, s=.75, at=.8, n=6)], tags=[BIG("$5–8 BILLION", 1.6, y=.18)])),
 B("And she had written down exactly where she wanted them to go.", T([P("1. the care of dogs", "2. medical care for poor people", "(the trust's first mission statement, 2003, summarised)", font="serif", title="MISSION STATEMENT", w=1150)])),
 B("Almost none of it went there.", ST(tags=[BIG("ALMOST NONE OF IT WENT THERE.", .2, y=.45)], push=.04)),
 B("This is Inheritology. We read real wills, line by line. Then we follow the money.", T([P(W_OPEN, head=True, w=1150, sign={"name": "Leona M. Helmsley", "date": "July 15, 2005", "at": 1.6})])),
 B("Tonight: Leona Helmsley. The Queen of Mean.", ST(bg={"img": "parklane", "dark": .55}, figs=[LEO(label="LEONA HELMSLEY")], tags=[BIG("THE QUEEN OF MEAN", 1.4, y=.17)])),
 B("And at the end, you decide who was right. Her, or the people who spent her money.", ST(bg={"img": "mausoleum", "dark": .5}, tags=[TAG("YOU DECIDE", 1.0, y=.2)], push=.08)),
 {"do": [{"logo": 1}], "pause": 3.0},
]

ch = []
# ======================================================================= 1
ch.append({"title": "The Hatmaker's Daughter", "years": "1920–1968", "mood": "uneasy", "beats": [
 B("She wasn't born Leona. And she wasn't born rich.", T([C("LENA MINDY ROSENTHAL", "born 4 July 1920", w=900)]), date="1920"),
 B("She was born Lena Rosenthal, on the Fourth of July, 1920. In Marbletown, New York.", T([CAL(4, "July", 1920, x=1000), C("MARBLETOWN, NEW YORK", "where she was born", x=2350, y=950, w=900)], frm=0, to=1)),
 B("Her father, Morris, made hats. Her mother, Ida, kept the house. Both came from Poland.", T([C("MORRIS ROSENTHAL", "hatmaker · from Poland", x=1000, w=820), C("IDA ROSENTHAL", "from Poland", x=2300, y=950, w=820)], frm=0, to=1)),
 B("When she was a girl, the family moved to Brooklyn.", SAT(cam=[[-74.6, 41.5, 3.4], [-74.0, 40.8, 2.6]], routes=[{"from": [-74.15, 41.83], "to": [-73.95, 40.65], "at": .6, "dur": 2.4}],
   tags=[{"lon": -74.15, "lat": 41.83, "text": "MARBLETOWN", "at": .2}, {"lon": -73.95, "lat": 40.65, "text": "BROOKLYN", "at": 2.8}])),
 B("She left high school without graduating.", ST(bg={"img": "brooklyn", "dark": .35, "blur": 2, "sat": 1}, tags=[TAG("BROOKLYN, AROUND 1920", .3, y=.17), TAG("ABRAHAM LINCOLN HIGH SCHOOL · LEFT BEFORE GRADUATING", 1.4, y=.27)], push=.1)),
 B("And then she did something very telling. She kept changing her name.", T([C("LEE ROBERTS", "", x=900, y=700, w=640, r=-.08), C("MINDY ROBERTS", "", x=1700, y=1000, w=640, r=.05, at=1.6), C("LENI ROBERTS", "", x=2450, y=760, w=640, r=-.03, at=2.4)], cam=[[1650, 880, 1.2], [1650, 880, 1.28]], dof=.15)),
 B("Lee Roberts. Mindy Roberts. Leni Roberts.", T([C("LEE ROBERTS", "", x=900, y=700, w=640, r=-.08), C("MINDY ROBERTS", "", x=1700, y=1000, w=640, r=.05), C("LENI ROBERTS", "", x=2450, y=760, w=640, r=-.03)], cam=[[900, 760, 2.4], [2450, 820, 2.4]], focus=[900, 700], focus2=[2450, 760], focusAt=1.4)),
 B("Until she found the one that sounded like money. Leona Roberts.", T([C("LEONA ROBERTS", "the name she kept", w=860, x=1600, y=900), O("pen", 2500, 1350, r=-.4)], frm=0, tags=[BIG("LEONA", 1.6, y=.17)])),
 B("In 1938 she married a lawyer, Leo Panzirer. They had one son. Jay.", T([C("1938", "married Leo Panzirer, a lawyer", x=1000, w=780), C("JAY PANZIRER", "her only son", x=2350, y=950, w=760)], frm=0, to=1), date="1938"),
 B("Remember Jay. The will comes back to him. And to his children.", board(cam=[[1600, 860, 2.2], [1600, 1100, 1.2]], focusAt=1.0)),
 B("That marriage ended. She married a garment executive, Joseph Lubin. Then divorced him. Then married him again.", T([C("JOSEPH LUBIN", "married · divorced · married again", w=980)], tags=[BIG("1 · 2 · 3", 2.6, y=.17)])),
 B("That ended too.", ST(tags=[BIG("THAT ENDED TOO.", .1, y=.45)], push=.04)),
 B("But somewhere in all that, she found what she was good at. Real estate.", ST(bg={"img": "esb", "dark": .35, "blur": 3}, tags=[BIG("REAL ESTATE", 2.4, y=.18)], push=.1)),
 B("She started in a sewing factory. She ended as a senior vice president at a big Manhattan brokerage.", T([C("BROWN HARRIS STEVENS", "senior vice president", w=900)], tags=[])),
 B("By then she was already a millionaire. Before the hotels. Before the tiara. Before the dog.", T([L("LEONA ROBERTS", [R("Her own money", "before Harry", None, .4, word="A millionaire", hl=True)], w=1500)], tags=[])),
 B("She made that money herself. In a business that did not hand it to women.", ST(bg={"img": "esb", "dark": .55}, figs=[LEO(at=.2)], push=.1)),
]})

# ======================================================================= 2
ch.append({"title": "Harry", "years": "1968–1972", "mood": "hope", "beats": [
 B("In 1968, she met Harry Helmsley.", T([C("HARRY HELMSLEY", "met Leona in 1968", w=860)]), date="1968"),
 B("If you've ever looked up at the Empire State Building, you've looked at a building Harry's company managed.", ST(bg={"img": "esb", "dark": .2, "blur": 1, "sat": 1}, tags=[TAG("EMPIRE STATE BUILDING · MANAGED BY HARRY'S COMPANY", .8, y=.17)], push=.12)),
 B("An office tower on Park Avenue. The Tudor City apartments. Buildings all over Manhattan.", ST(bg={"img": "helmsleybldg", "dark": .3}, tags=[TAG("THE HELMSLEY BUILDING · PARK AVENUE", .4, y=.17)], push=.14), do=[{"on": "Tudor", "scene": ST(bg={"img": "tudor", "dark": .25, "blur": 1, "sat": 1}, tags=[TAG("TUDOR CITY", .2, y=.17)], push=.1)}]),
 B("When he died, his estate was put at more than five billion dollars.", T([L("HARRY HELMSLEY", [R("His estate", "as estimated at his death", 5000000000, .6, hl=True)], w=1600)], tags=[])),
 B("He was also married. For thirty-three years.", T([C("HARRY'S FIRST MARRIAGE", "33 years", w=860)], tags=[BIG("33 YEARS", 1.4, y=.17)])),
 B("He divorced. And on the eighth of April, 1972, he married Leona.", T([CAL(8, "April", 1972, "Saturday", x=1000), O("rose", 2350, 1000, r=-.3, s=1.2)], frm=0, to=1), date="1972"),
 B("She was fifty-one. Together they built something new. Hotels.", ST(bg={"img": "parklane", "dark": .4}, tags=[BIG("HOTELS", 1.8, y=.18)], push=.12)),
]})

# ======================================================================= 3
ch.append({"title": "Where the Queen Stands Guard", "years": "1980s", "mood": "tension", "beats": [
 B("The jewel was the Helmsley Palace, on Madison Avenue.", ST(bg={"img": "palace", "dark": .25, "blur": 1, "sat": 1}, tags=[TAG("THE HELMSLEY PALACE · MADISON AVENUE", .5, y=.17), TAG("BUILT AROUND THE VILLARD HOUSES", 2.0, y=.27)], push=.1), date="1980s"),
 B("And the woman who ran it put herself in the ads.", T([PH("tiara", "a diamond tiara", w=1000, bw=False)], dof=.4)),
 B("Evening gowns. A tiara. A slogan.", T([PH("tiara", "", x=1100, y=950, w=820, bw=False), C("THE HELMSLEY PALACE", "the advertisements, 1980s", x=2350, y=900, w=860)], frm=0, to=1)),
 B("The only hotel in the world where the Queen stands guard.", T([P("“where the Queen stands guard.”", "(the Helmsley Palace advertisements, the 1980s)", font="serif", hl=[0], hlAt=.3, rate=3, w=1150, size=40)])),
 B("By early 1989 she ran twenty-three hotels.", ST(bg={"img": "parklane", "dark": .5}, tags=[BIG("23 HOTELS", .9, y=.18)], push=.1)),
 B("But to the people who worked for her, the Queen was not a slogan.", ST(bg={"img": "parklanefoyer", "dark": .6}, figs=[LEO(at=.3)], push=.1)),
 B("At her trial, former employees described a boss who terrified the staff and the executives alike.", T([P("Former employees described a boss who terrorized staff and executives alike.", "(trial testimony, 1989, summarised)", font="serif", w=1150, title="UNITED STATES v. HELMSLEY")])),
 B("The papers gave her a new title.", T([C("THE PRESS", "1980s", w=700)], tags=[])),
 B("The Queen of Mean.", ST(figs=[LEO(at=.05)], spot={"x": .5, "y": .87, "at": .2, "r": 240}, tags=[BIG("THE QUEEN OF MEAN", .5, y=.17)])),
 B("Now hold two things in your head at once. This story only works if you do.", ST(tags=[TAG("TWO THINGS", .4, y=.2)], push=.04)),
 B("She was, by many accounts, very hard to work for.", ST(bg={"img": "parklanefoyer", "dark": .65}, tags=[TAG("ONE", .2, y=.2)], push=.08)),
 B("And she was loyal. Fiercely. To Harry. And later, to a dog.", T([C("HARRY", "", x=1050, y=900, w=640), O("collar", 2350, 950, name="TROUBLE", s=.9)], frm=0, to=1, tags=[TAG("TWO", .2, y=.18)])),
 B("Both of those things are in the will.", T([P(W_OPEN, head=True, w=1150)])),
]})

# ======================================================================= 4
ch.append({"title": "Jay", "years": "1982", "mood": "grief", "beats": [
 B("On the thirty-first of March, 1982, her only son, Jay, died of a heart attack.", T([CAL(31, "March", 1982, "Wednesday", x=1000), C("JAY PANZIRER", "died 31 March 1982", x=2350, y=950, w=760)], frm=0, to=1), date="1982"),
 B("What happened next is on the public record. It's hard to read.", T([O("rose", 1600, 950, r=-.2, s=1.4)], bg='leather', night=True)),
 B("Jay's widow lived in a property the Helmsleys owned. Soon after the funeral, she was served an eviction notice.", T([P("Eviction notice served on Jay Panzirer's widow, 1982", "(an illustration: the notice itself is not public)", font="serif", w=1100, stamp="EVICTED", stampAt=4.5, stampOn=0)])),
 B("Then Leona sued her own son's estate.", ST(figs=[LEO(at=.1)], props=[SO("gavel", x=.74, y=.8, s=.4, at=1.2)], spot={"x": .5, "y": .87, "at": .4, "r": 240})),
 B("She said Jay owed her money and property. She wanted it back.", T([P("Leona Helmsley sued the estate of her son, Jay Panzirer", "Her claim: money and property she said Jay had borrowed (summary)", font="serif", w=1150, hl=[1], hlAt=1.4, rate=3.5)])),
 B("She won. The court gave her one hundred and forty-six thousand, ninety-two dollars.", T([L("JAY'S ESTATE", [R("Leona Helmsley", "awarded by the court", 146092, .8, hl=True)], w=1500)], tags=[BIG("$146,092", 2.6, y=.17)])),
 B("Jay left four children. Two grandsons, David and Walter. And Craig and Meegan.", board(at0=.6, sat0=.6)),
 B("Twenty-five years later, all four would be named in her will.", board(at0=-9, sat0=-9, cam=[[1600, 900, 1.0], [1600, 1200, 1.3]], items=FAMILY(-9), strings=STRINGS(-9))),
 B("Two would get ten million dollars each. The other two would get one sentence.", board(at0=-9, sat0=-9, cam=[[1100, 1350, 1.75], [2240, 1350, 1.75]], items=FAMILY(-9) + [O("note", 560, 1580, text="$10M", at=.9, size=70, col="#1a6a3a"), O("note", 1200, 1580, text="$10M", at=1.4, size=70, col="#1a6a3a"),
   O("note", 1800, 1580, text="1 sentence", at=3.0, size=62), O("note", 2440, 1580, text="1 sentence", at=3.4, size=62)], strings=STRINGS(-9))),
]})

# ======================================================================= 5
ch.append({"title": "The House in Greenwich", "years": "1983–1985", "mood": "uneasy", "beats": [
 B("In 1983 the Helmsleys bought a country house. Dunnellen Hall, in Greenwich, Connecticut.", SAT(cam=[[-74.0, 40.85, 4.2], [-73.8, 40.9, 3.4]], routes=[{"from": NY, "to": GREEN, "at": .8, "dur": 2.0, "bend": .1}],
   tags=[{"lon": NY[0], "lat": NY[1] - .12, "text": "MANHATTAN", "at": .3}, {"lon": GREEN[0], "lat": GREEN[1] + .12, "text": "DUNNELLEN HALL, GREENWICH", "at": 2.6}]), date="1983"),
 B("More than twenty rooms. Eleven million dollars.", T([L("DUNNELLEN HALL", [R("The house", "bought in 1983", 11000000, .4, hl=True)], w=1500), O("key", 2700, 1350, tag="DUNNELLEN", s=.7, r=.3)], frm=0)),
 B("Then they renovated it.", ST(bg={"img": "greenwich", "dark": .35, "blur": 2, "sat": 1}, tags=[TAG("GREENWICH, CONNECTICUT", .3, y=.17)], push=.1)),
 B("A dance floor. It cost a million dollars on its own.", T([L("THE RENOVATION", [R("A dance floor", "on its own", 1000000, .4, hl=True)], w=1500)], tags=[BIG("$1,000,000", 1.6, y=.17)])),
 B("A silver clock. A mahogany card table. By the end, the bills came to about eight million dollars.", T([L("THE RENOVATION", [R("A dance floor", "", 1000000, 0), R("A silver clock", "", None, .9, word="on the bills"), R("A mahogany card table", "", None, 1.6, word="on the bills"), R("All of it", "about", 8000000, 3.4, hl=True)], w=1600)])),
 B("Here's the problem. Many of those bills weren't paid.", T([L("THE RENOVATION", [R("The contractors' bills", "", None, .5, word="Unpaid", hl=True)], w=1500)])),
 B("And the ones that were paid, the contractors said, were paid by the hotels.", T([P("Work at Dunnellen Hall, Greenwich", "billed to: the Helmsley hotels (as the contractors alleged)", font="serif", w=1150, hl=[1], hlAt=1.8, rate=3.4)])),
 B("As if a private house were a business expense.", T([P("Work at Dunnellen Hall, Greenwich", "billed to: the Helmsley hotels (as the contractors alleged)", font="serif", w=1150, stamp="BUSINESS EXPENSE?", stampAt=1.2, stampOn=1)])),
 B("In 1985, copies of those invoices were sent to the New York Post.", T([O("envelope", 1600, 900, to="New York Post", s=1.2)]), date="1985"),
 B("A tabloid. With hundreds of invoices. You can guess the rest.", ST(bg={"img": "skyline80s", "dark": .45, "blur": 2, "sat": 1}, tags=[TAG("NEW YORK, THE 1980s", .2, y=.17), BIG("THE NEW YORK POST, 1985", .9, y=.45)], push=.08)),
 B("But there's a smaller story that says even more.", T([O("glasses", 1600, 950, s=1.3)], tags=[])),
 B("She once had a jeweller rewrite a bill to dodge the sales tax.", T([P("A jeweller's bill, rewritten to avoid the sales tax", "(as reported in her obituary, The Irish Times)", font="serif", w=1100, hl=[0], hlAt=.6, rate=4)])),
 B("The tax came to four dollars.", T([L("THE SALES TAX", [R("The tax she avoided", "one jewellery bill", 4, .4, hl=True)], w=1400)], tags=[BIG("$4", 1.2, y=.17)])),
 B("Her explanation, as the paper reported it: that's how the rich get richer.", T([P("“That's how the rich get richer.”", "(Leona Helmsley, as reported in her obituary, The Irish Times)", font="serif", w=1150, size=40, hl=[0], hlAt=2.8, rate=3)])),
 B("Four dollars. For a woman with a five-billion-dollar empire.", T([L("THE SALES TAX", [R("The tax she avoided", "", 4, .2), R("The empire", "Harry's estate, as estimated", 5000000000, 1.4, hl=True)], w=1600)])),
]})

# ======================================================================= 6
ch.append({"title": "The Little People", "years": "1988–1994", "mood": "tension", "beats": [
 B("In 1988, the United States Attorney in Manhattan charged the Helmsleys. His name was Rudolph Giuliani.", T([P("UNITED STATES v. HELMSLEY", "Indictment, Southern District of New York, 1988", "Charges (summary): conspiracy, tax evasion, false tax returns, mail fraud", font="serif", w=1150, hl=[2], hlAt=2.4, rate=4)],
   tags=[TAG("RUDOLPH GIULIANI · US ATTORNEY", 4.6, y=.17)]), date="1988"),
 B("This is Leona's booking photo. The twenty-first of April, 1988.", T([PH("leonaprint", "21 April 1988", w=900, tall=True)], dof=.45)),
 B("Harry never stood trial. He was old, he'd had a stroke, and the court found him unfit.", T([C("HARRY HELMSLEY", "found unfit to stand trial", w=860)], tags=[BIG("UNFIT FOR TRIAL", 2.4, y=.17)])),
 B("So in the summer of 1989, Leona sat in court alone.", ST(figs=[LEOFULL(at=.1)], spot={"x": .5, "y": .86, "at": .3, "r": 250}, date="1989"), date="1989"),
 B("The prosecution called her former employees, one by one.", T([P("Witnesses for the prosecution: former Helmsley employees", "(trial, summer 1989, summarised)", font="serif", w=1100)])),
 B("One of them was a former housekeeper. Elizabeth Baum.", T([C("ELIZABETH BAUM", "former housekeeper · witness", w=900)])),
 B("She told the jury what she said she'd heard her boss say.", T([PH("leonaprint", "", x=1000, w=820, tall=True), P("Elizabeth Baum, former housekeeper, told the jury she heard her employer say:", "“We don't pay taxes. Only the little people pay taxes.”", font="serif", x=2380, y=950, w=1100)], frm=0, to=1, focusAt=1.8)),
 B("We don't pay taxes. Only the little people pay taxes.", T([P("Elizabeth Baum, former housekeeper, told the jury she heard her employer say:", "“We don't pay taxes. Only the little people pay taxes.”", font="serif", w=1150, hl=[1], hlAt=.2, rate=3.2)], tags=[BIG("THE LITTLE PEOPLE", 3.2, y=.17)])),
 B("Leona said she never said it. She denied it for the rest of her life.", ST(figs=[LEO(at=.1)], spot={"x": .5, "y": .87, "at": .2, "r": 240}, tags=[TAG("SHE DENIED IT", 1.4, y=.2)])),
 B("It didn't matter. That sentence stuck to her name like a price tag.", T([P("“We don't pay taxes. Only the little people pay taxes.”", "(as Elizabeth Baum testified, 1989)", font="serif", w=1150, size=40, stamp="FOREVER", stampAt=2.4, stampOn=0)])),
 B("On the thirtieth of August, 1989, the jury came back.", T([CAL(30, "August", 1989, "Wednesday")])),
 B("Guilty. Thirty-three counts.", ST(figs=[LEOFULL(at=.05, label="GUILTY")], spot={"x": .5, "y": .86, "at": .1, "r": 250}, props=[SO("gavel", x=.76, y=.8, s=.42, at=.5)], tags=[BIG("33 COUNTS", 1.0, y=.16)])),
 B("Conspiracy. Tax evasion. False tax returns. Mail fraud. More than a million dollars in taxes evaded.", T([P("Guilty on 33 counts:", "conspiracy · tax evasion · false tax returns · mail fraud", "Taxes evaded: more than $1 million", font="serif", w=1150, hl=[1, 2], hlAt=.6, rate=3.5)])),
 B("In December she was sentenced. Four years in prison. Seven hundred and fifty hours of community service. A fine of seven point one million dollars.",
   T([L("THE SENTENCE", [R("Prison", "", None, .8, word="4 years"), R("Community service", "", None, 2.6, word="750 hours"), R("The fine", "", 7100000, 4.6, hl=True)], w=1500)])),
 B("The appeals took time. She reported to federal prison on the fifteenth of April, 1992.", T([CAL(15, "April", 1992, "Wednesday")]), date="1992"),
 B("In case you're not American: April the fifteenth is Tax Day.", T([CAL(15, "April", 1992, "Wednesday", x=1100), C("TAX DAY", "the day Americans file their taxes", x=2400, y=950, w=820)], frm=0, to=1, focusAt=1.4)),
 B("I'm not saying anyone planned that. I'm saying it happened.", ST(tags=[BIG("TAX DAY.", .3, y=.45)], push=.04)),
 B("She came out in January 1994. With house arrest at the end, about twenty-one months.", T([L("TIME SERVED", [R("Released", "January 1994", None, .6, word="Out"), R("In all", "with house arrest at the end", None, 2.4, word="21 months", hl=True)], w=1500)]), date="1994"),
]})

# ======================================================================= 7
ch.append({"title": "Trouble", "years": "1997–2005", "mood": "grief", "beats": [
 B("Harry died in 1997. They had been married almost twenty-five years.", ST(bg={"img": "mausoleum", "dark": .5}, props=[SO("rose", x=.5, y=.78, s=.5, at=.6)], tags=[TAG("HARRY HELMSLEY · DIED 1997", 1.2, y=.18)]), date="1997"),
 B("Leona started selling the empire almost at once. Building after building.", ST(bg={"img": "helmsleybldg", "dark": .4}, tags=[BIG("SOLD", 1.6, y=.18)], push=.12)),
 B("Turning bricks into money. And that money was going somewhere very specific.", ST(bg={"img": "helmsleybldg", "dark": .55}, props=[SO("cash", x=.5, y=.68, s=.75, at=.6, n=6)])),
 B("She was in her late seventies now. No husband. Her son long dead.", ST(bg={"img": "parklanefoyer", "dark": .6}, figs=[LEO(at=.2)], push=.08)),
 B("A family she wasn't close to. With a few exceptions. Her brother, Alvin. And Jay's boys, David and Walter.", T([C("ALVIN ROSENTHAL", "her brother", x=900, y=800, w=640, r=-.05), C("DAVID", "grandson", x=1650, y=1000, w=520), C("WALTER", "grandson", x=2400, y=820, w=520, r=.04)], cam=[[1650, 900, 1.25], [1650, 900, 1.32]], dof=.15)),
 B("And after Harry was gone, she got a dog.", T([O("collar", 1600, 950, name="TROUBLE", s=1.2)])),
 B("A small white Maltese named Trouble.", T([PH("maltese", "a Maltese, like Trouble", w=900, polaroid=True, bw=False, r=.04)], dof=.4)),
 B("Trouble even appeared in ads for the Helmsley hotels. The way Leona once had.", ST(bg={"img": "parklane", "dark": .45}, props=[SO("collar", x=.66, y=.66, s=.5, name="TROUBLE", at=.4)], push=.08)),
 B("In January 2003, a news photographer caught them together at the Park Lane Hotel. Leona was eighty-two.", ST(bg={"img": "parklanefoyer", "dark": .4}, figs=[LEO(x=.4, at=.2)], props=[SO("collar", x=.66, y=.72, s=.42, name="TROUBLE", at=.9)], tags=[TAG("PARK LANE HOTEL · JANUARY 2003", 1.4, y=.17)]), date="2003"),
 B("The queen from the tiara ads. And the one companion she had left.", T([C("THE QUEEN", "the hotel ads, 1980s", x=1100, y=900, w=820), O("collar", 2350, 950, name="TROUBLE", s=.9)], frm=0, to=1)),
 B("Two years later, she signed the will.", T([P(W_OPEN, head=True, w=1150, sign={"name": "Leona M. Helmsley", "date": "July 15, 2005", "at": 1.0})])),
]})

# ======================================================================= 8
ch.append({"title": "The Will", "years": "15 July 2005", "mood": "clock", "beats": [
 B("Let's read it. Not all of it. The parts that matter.", T([P(W_OPEN, head=True, w=1150), O("glasses", 2600, 1350, s=.8, r=.2)], frm=0), date="15 JULY 2005"),
 B("Friday, the fifteenth of July, 2005. 36 Central Park South. One of her own hotels, the Park Lane.", ST(bg={"img": "parklane", "dark": .4}, tags=[TAG("36 CENTRAL PARK SOUTH", .6, y=.17), TAG("THE PARK LANE HOTEL", 2.6, y=.27)], push=.1)),
 B("Her lawyer, Sandor Frankel, ran the signing. Three witnesses signed underneath.", T([P(W_OPEN, head=True, w=1150, sign={"name": "Leona M. Helmsley", "date": "July 15, 2005", "at": .4})], tags=[TAG("SANDOR FRANKEL · HER LAWYER", .8, y=.16)])),
 B("It starts the way a careful old woman would start. With her burial.", T([P(W_OPEN, "[...]", head=True, w=1150, hl=[0], hlAt=.3, rate=7)])),
 B("She wanted to lie with Harry, and with her son Jay, in the family mausoleum at Sleepy Hollow Cemetery.", ST(bg={"img": "mausoleum", "dark": .3}, tags=[TAG("THE HELMSLEY MAUSOLEUM", .8, y=.17), TAG("SLEEPY HOLLOW, NEW YORK", 2.6, y=.27)], push=.1)),
 B("Stained glass windows that show the Manhattan skyline. It cost one point four million dollars.", ST(bg={"img": "mausoleum", "dark": .45, "blur": 2}, tags=[BIG("$1,400,000", 2.4, y=.18)], push=.16)),
 B("For its upkeep, three million dollars. And instructions.", T([L("THE MAUSOLEUM", [R("Upkeep, in trust", "for the tomb", 3000000, .4, hl=True)], w=1500)])),
 B("Acid washed or steam cleaned. At least once a year.", T([P("[...]", W_TOMB, "[...]", hl=[1], hlAt=.1, rate=3.4, stamp="ONCE A YEAR", stampAt=3.4, stampOn=1)])),
 B("Next, her brother, Alvin.", T([C("ALVIN ROSENTHAL", "her brother", w=760)])),
 B("Five million outright. Ten million more in trust, paying him five percent a year for life. Fifteen million in all.", T([L("ALVIN ROSENTHAL", [R("Outright", "", 5000000, .4), R("In trust", "pays 5% a year, for life", 10000000, 2.0), R("In all", "", 15000000, 5.2, hl=True)], w=1500)])),
 B("And one more thing for Alvin. The dog.", T([P("[...]", W_DOG, "[...]", hl=[1], hlAt=.4, rate=4, x=1100), O("collar", 2500, 950, name="TROUBLE", s=.9)], frm=0, to=1, focusAt=2.2)),
 B("Her chauffeur, Nicholas Celea. One hundred thousand dollars.", T([L("THE CHAUFFEUR", [R("Nicholas Celea", "her chauffeur", 100000, .8, hl=True)], w=1500), O("key", 2700, 1350, tag="CAR", s=.6, r=.2)], frm=0)),
 B("Then Jay's boys, David and Walter. Five million each, outright. Five million more each, in trust.", T([L("DAVID AND WALTER", [R("David", "outright + in trust", 10000000, .8), R("Walter", "outright + in trust", 10000000, 1.6)], w=1500)])),
 B("But the trust comes with a condition. One of the strangest you'll ever read.", T([P("[...]", W_GRAVE, "[...]", w=1150)])),
 B("They get nothing from it unless they visit their father's grave. At least once every calendar year.", T([P("[...]", W_GRAVE, "[...]", w=1150, hl=[1], hlAt=1.4, rate=3.4)])),
 B("And she didn't trust them to say they went.", ST(bg={"img": "mausoleum", "dark": .55}, push=.06)),
 B("A register sits inside the mausoleum. You come. You sign.", T([{"k": "book", "x": 1600, "y": 950, "w": 1900, "title": "VISITORS", "rows": ["  Visitor's name and date", "  Visitor's name and date"], "at": 0}], cam=[[1600, 950, 1.25], [1350, 820, 1.55]], focus=[1300, 800])),
 B("If your name isn't in the book that year, the trustees can assume you didn't come.", T([P("[...]", W_REG, "[...]", w=1150, hl=[1], hlAt=.6, rate=3.6)])),
 B("Twenty-five years after Jay died, his mother was still making sure someone visited him.", ST(bg={"img": "mausoleum", "dark": .6}, props=[SO("rose", x=.5, y=.8, s=.5, at=.8)], tags=[BIG("25 YEARS LATER", 1.4, y=.18)])),
 B("You can read that as control. Or as grief. I think it's both.", ST(bg={"img": "mausoleum", "dark": .7}, push=.04)),
 B("Then, the line about the dog. Twelve million dollars, in a trust set up the same month, for Trouble's care.", T([P("[...]", W_12M, "[...]", w=1150, hl=[1], hlAt=1.6, rate=4)], tags=[BIG("$12,000,000", 4.4, y=.16)])),
 B("And when Trouble died, she wanted the dog buried in the mausoleum too. Next to her.", T([P("[...]", W_BURY, "[...]", w=1150, hl=[1], hlAt=.3, rate=3.6)])),
 B("And then, near the end, the sentence.", T([P("[...]", W_OUT, w=1150)])),
 B("I have not made any provisions in this Will for my grandson Craig Panzirer or my granddaughter Meegan Panzirer for reasons which are known to them.",
   T([P("[...]", W_OUT, w=1150, hl=[1], hlAt=.2, rate=2.45, stamp="NOTHING", stampAt=11.6, stampOn=1)])),
 B("That's it. No reason. No story. Just: they know.", board(at0=-9, sat0=-9, cam=[[2240, 1350, 1.75], [2240, 1350, 1.9]], items=FAMILY(-9) + [O("circle", 1920, 1420, rx=300, ry=200, at=.6), O("circle", 2560, 1420, rx=300, ry=200, at=1.0)], strings=STRINGS(-9))),
 B("Lawyers say there's a cold logic to writing it that way.", T([O("glasses", 1600, 950, s=1.3)])),
 B("Explain why you cut someone out, and you may hand them something to fight about. Even a claim that your will defames them.", T([P("[...]", W_OUT, w=1150)], tags=[TAG("WHY SAY NOTHING?", .6, y=.16)])),
 B("Say nothing, and there's nothing to answer.", T([P("“for reasons which are known to them.”", "(the will of Leona Helmsley, 15 July 2005)", font="serif", w=1150, size=42, hl=[0], hlAt=.6, rate=3)])),
 B("And everything else? The billions? One place. The Leona M. and Harry B. Helmsley Charitable Trust.", T([L("EVERYTHING ELSE", [R("The rest of the estate", "to the Leona M. and Harry B. Helmsley Charitable Trust", None, 2.2, word="Billions", hl=True)], w=1700)])),
 B("That last line is where the real story is.", ST(tags=[BIG("THE REAL STORY", .4, y=.45)], push=.04)),
]})

# ======================================================================= 9
ch.append({"title": "August 2007", "years": "2007", "mood": "tension", "beats": [
 B("Leona Helmsley died on the twentieth of August, 2007, at Dunnellen Hall. Heart failure. She was eighty-seven.", T([CAL(20, "August", 2007, "Monday", x=1050), O("rose", 2350, 1000, s=1.1, r=-.3)], frm=0, to=1, bg='leather', night=True), date="20 AUGUST 2007"),
 B("Eight days later, the will went public in Manhattan Surrogate's Court.", ST(bg={"img": "surrogate", "dark": .25, "blur": 1, "sat": 1}, tags=[TAG("SURROGATE'S COURT · MANHATTAN", .6, y=.17), TAG("28 AUGUST 2007", 1.8, y=.27)], push=.1)),
 B("And America found the dog.", ST(bg={"img": "maltese", "dark": .3, "blur": 0, "sat": 1}, tags=[BIG("$12,000,000", .7, y=.17)], push=.1)),
 B("Twelve million to a dog. Nothing to two grandchildren. The coverage wrote itself.", ST(bg={"img": "parklane", "dark": .6}, tags=[BIG("TO THE DOG", .5, y=.3), BIG("NOTHING TO THE GRANDCHILDREN", 2.8, y=.55)], push=.06)),
 B("The American Bar Association's own journal joked about whether the dog had used undue influence.", T([P("Did the dog exercise undue influence?", "(a joke in the ABA Journal, 2007, paraphrased)", font="serif", w=1150, size=40, hl=[0], hlAt=2.6, rate=3)])),
 B("Then it stopped being funny.", ST(tags=[BIG("THEN IT STOPPED BEING FUNNY.", .3, y=.45)], push=.04)),
 B("Trouble started getting threats. Death threats. Kidnapping threats. Twenty or thirty, one executor said.", T([O("envelope", 1100, 900, to="Trouble", s=1.0, r=-.08), O("envelope", 2200, 1000, to="Trouble", s=1.0, r=.06)], cam=[[1650, 950, 1.35], [1650, 950, 1.45]], tags=[BIG("20–30 THREATS", 3.6, y=.16)])),
 B("Against a seven-pound dog. Over a document she couldn't read.", ST(props=[SO("collar", x=.5, y=.62, s=.7, name="TROUBLE", at=.1)], spot={"x": .5, "y": .7, "at": .3, "r": 260})),
 B("Her brother Alvin was eighty. The papers reported he didn't want to look after her.", T([C("ALVIN ROSENTHAL", "80 · declined to keep the dog", w=900)])),
 B("And the cemetery had its own news. State law bars burying animal remains among people.", ST(bg={"img": "mausoleum", "dark": .55}, tags=[TAG("STATE LAW: NO ANIMALS AMONG PEOPLE", 1.6, y=.18)], push=.08)),
 B("Trouble would never go into the mausoleum.", T([P("[...]", W_BURY, "[...]", w=1150, stamp="NOT ALLOWED", stampAt=1.6, stampOn=1)])),
 B("So Trouble left New York. On a private jet. To Florida.", SAT(routes=[{"from": NY, "to": SAR, "at": .5, "dur": 3.2, "plane": True, "ps": 1.1}], tags=[{"lon": NY[0], "lat": NY[1] + 1, "text": "NEW YORK", "at": .2}, {"lon": SAR[0], "lat": SAR[1] - 1, "text": "SARASOTA, FLORIDA", "at": 3.4}])),
 B("To the Helmsley Sandcastle Hotel, in Sarasota.", SAT(cam=[[-82.6, 27.5, 3.0], [-82.56, 27.35, 2.2]], tags=[{"lon": SAR[0], "lat": SAR[1] + .12, "text": "HELMSLEY SANDCASTLE HOTEL", "at": .4}], props=[SO("pin", lon=SAR[0], lat=SAR[1], s=.5, at=.2)])),
 B("Its general manager, Carl Lekic, became her guardian.", T([C("CARL LEKIC", "general manager · Trouble's guardian", w=980)])),
]})

# ======================================================================= 10
ch.append({"title": "The Settlement", "years": "2008–2010", "mood": "uneasy", "beats": [
 B("Meanwhile, Craig and Meegan, the two left out, were getting ready to fight.", board(at0=-9, sat0=-9, cam=[[2240, 1350, 1.75], [2240, 1300, 1.6]], items=FAMILY(-9), strings=STRINGS(-9)), date="2008"),
 B("Their argument, as reported, was that their grandmother wasn't of sound mind when she signed.", T([C("THE CHALLENGE", "was she of sound mind? (as reported)", w=980)])),
 B("Fights like that can last for years. This one didn't.", ST(tags=[BIG("IT DIDN'T.", .8, y=.45)], push=.04)),
 B("In the spring of 2008, a Manhattan surrogate judge, Renee Roth, approved a settlement.", T([C("JUDGE RENEE ROTH", "Surrogate, Manhattan · 2008", x=1050, w=860), O("gavel", 2350, 1000, s=1.0)], frm=0, to=1)),
 B("The New York Attorney General's office, which oversees charities, signed off too.", T([C("NEW YORK ATTORNEY GENERAL", "oversees charities · agreed", w=1000)])),
 B("Here's how the money moved.", T([L("THE SETTLEMENT, 2008", [R("Trouble's trust", "the will", 12000000, .3)], w=1600)])),
 B("Trouble's trust went from twelve million dollars, down to two.", T([L("THE SETTLEMENT, 2008", [R("Trouble's trust", "the will", 12000000, 0, now=2000000, nowAt=2.2, hl=True)], w=1600)])),
 B("Of the ten million taken away, six went to the grandchildren the will had left out. Four million to Craig. Two million to Meegan.",
   T([L("THE SETTLEMENT, 2008", [R("Trouble's trust", "", 12000000, 0, now=2000000, nowAt=0), R("Craig", "the will: nothing", None, 3.4, word="Nothing", now=4000000, nowAt=6.4), R("Meegan", "the will: nothing", None, 3.8, word="Nothing", now=2000000, nowAt=8.0)], w=1600)])),
 B("The other four million went to the charitable trust.", T([L("THE SETTLEMENT, 2008", [R("Trouble's trust", "", 12000000, 0, now=2000000, nowAt=0), R("Craig", "", 4000000, 0), R("Meegan", "", 2000000, 0), R("The charitable trust", "", 4000000, .6, hl=True)], w=1600)])),
 B("So what does a dog actually need? Somebody had to work it out. Under oath.", T([P("Sworn statement of Carl Lekic, Trouble's guardian", "(his yearly budget for the dog, as reported)", font="serif", w=1100)])),
 B("Grooming, eight thousand dollars a year. Food, twelve hundred. His fee as guardian, sixty thousand. Vet bills, up to eighteen thousand.",
   T([L("TROUBLE'S BUDGET, A YEAR", [R("Grooming", "", 8000, .3), R("Food", "", 1200, 2.4), R("Guardian's fee", "Carl Lekic", 60000, 4.4), R("Medical care", "$2,500 to $18,000", 18000, 7.0)], w=1600)])),
 B("And the biggest line? Security. A hundred thousand dollars a year. A full-time guard. For a dog.", T([L("TROUBLE'S BUDGET, A YEAR", [R("Grooming", "", 8000, 0), R("Food", "", 1200, 0), R("Guardian's fee", "", 60000, 0), R("Medical care", "up to", 18000, 0), R("Security", "a full-time guard", 100000, 1.6, hl=True)], w=1600)],
   tags=[BIG("$100,000 FOR A GUARD", 4.4, y=.15)])),
 B("Two million would be enough, Lekic said. And it was.", ST(tags=[TAG("$2,000,000 WAS ENOUGH", .5, y=.2)], props=[SO("collar", x=.5, y=.64, s=.7, name="TROUBLE", at=.2)])),
 B("Trouble lived out her days in Sarasota. She died in December 2010, aged twelve.", T([CAL(1, "December", 2010, x=1100), O("collar", 2400, 950, name="TROUBLE", s=.9)], frm=0, to=1, bg='leather', night=True), date="2010"),
 B("Nobody announced it for six months. She was cremated. Her remains, a spokeswoman said, were privately retained.", T([P("“privately retained”", "(a spokeswoman, on Trouble's remains, 2011)", font="serif", w=1100, size=44, hl=[0], hlAt=4.6, rate=2)])),
 B("What was left of her two million went back to the charitable trust.", T([L("TROUBLE'S TRUST", [R("What was left", "back to the charitable trust", None, .6, word="Returned", hl=True)], w=1500)])),
 B("The joke ended there. The story didn't.", ST(tags=[BIG("THE STORY DIDN'T.", .9, y=.45)], push=.04)),
]})

# ======================================================================= 11
ch.append({"title": "The Billions and the Dogs", "years": "2003–2011", "mood": "tension", "beats": [
 B("Remember the separate document from the start?", T([P("MISSION STATEMENT", "the Helmsley charitable trust", font="serif", w=1150, size=40)])),
 B("She'd written down what she wanted her charity to do. With a fortune then estimated at five to eight billion dollars.", ST(bg={"img": "helmsleybldg", "dark": .55}, props=[SO("cash", x=.5, y=.68, s=.75, at=.4, n=6)], tags=[BIG("$5–8 BILLION", 2.8, y=.18)])),
 B("The first version, signed in 2003, named two goals. Caring for dogs. And medical care for poor people.", T([P("1. the care of dogs", "2. medical care for poor people", "(mission statement, 2003, summarised)", font="serif", title="2003", w=1150, hl=[0, 1], hlAt=2.4, rate=3)]), date="2003"),
 B("Then, on the first of March, 2004, she signed a new one. It cancelled the old one. And the poor people were gone.",
   T([CAL(1, "March", 2004, "Monday", x=1050), P("1. the care of dogs", "2. medical care for poor people", font="serif", title="2003", x=2380, y=950, w=1050, stamp="REVOKED", stampAt=4.4, stampOn=1)], frm=0, to=1, focusAt=1.8), date="2004"),
 B("The new one said: grants for purposes related to the care of dogs.", T([P("“purposes related to the provision of care for dogs”", "(mission statement, 1 March 2004)", font="serif", w=1150, size=40, hl=[0], hlAt=.8, rate=3)])),
 B("And then: such other charitable activities as the trustees shall determine.", T([P("“purposes related to the provision of care for dogs”", "and", "“such other charitable activities as the Trustees shall determine”", font="serif", w=1150, size=38, hl=[2], hlAt=.6, rate=3.2)])),
 B("Read that again. The next fifteen years turned on one word. And.", T([P("“purposes related to the provision of care for dogs”", "and", "“such other charitable activities as the Trustees shall determine”", font="serif", w=1150, size=38)], cam=[[1600, 950, 1.5], [1600, 930, 2.3]], tags=[BIG("AND", 2.6, y=.16)])),
 B("The trustees were her brother, two of her grandsons, her lawyer, and a friend. The same people named in the will.", T([C("ALVIN", "her brother", x=700, y=780, w=480, r=-.04), C("DAVID", "grandson", x=1250, y=1050, w=480), C("WALTER", "grandson", x=1800, y=800, w=480, r=.03), C("SANDOR FRANKEL", "her lawyer", x=2400, y=1050, w=560), C("A FRIEND", "", x=2850, y=760, w=420, r=.05)], cam=[[1750, 920, 1.05], [1750, 920, 1.1]], dof=.1)),
 B("They asked a court how much freedom they really had.", T([O("gavel", 1600, 950, s=1.3)])),
 B("In February 2009, Surrogate Troy Webber answered.", T([C("SURROGATE TROY WEBBER", "Manhattan · February 2009", w=980)]), date="2009"),
 B("The trustees could use the money for such charitable purposes, in such amounts, as they may, in their sole discretion, determine.",
   T([P("“for such charitable purposes and in such amounts as they may, in their sole discretion, determine”", "(the trust documents, as the court read them, February 2009)", font="serif", w=1150, size=38, hl=[0], hlAt=.4, rate=2.6)])),
 B("Sole discretion. Not bound to the mission statement. Not bound to the dogs.", ST(tags=[BIG("SOLE DISCRETION", .2, y=.42), TAG("NOT BOUND TO THE DOGS", 2.6, y=.6)], push=.04)),
 B("That year, the first grants went out. A hundred and thirty-six million dollars. About one million went to dogs.", T([L("FIRST GRANTS, 2009", [R("All grants", "", 136000000, 2.4), R("Dog-related causes", "about", 1000000, 6.0, hl=True)], w=1600)])),
 B("The animal charities were furious. The Humane Society, the ASPCA, and Maddie's Fund went to court.", T([C("THE HUMANE SOCIETY", "", x=800, y=820, w=620, r=-.04), C("THE ASPCA", "", x=1650, y=1020, w=560), C("MADDIE'S FUND", "", x=2450, y=820, w=600, r=.04)], cam=[[1650, 920, 1.25], [1650, 920, 1.32]], dof=.12)),
 B("Their point was simple. She told you what she wanted. In writing. If her wishes can be ignored, so can anyone's.", T([P("She told you what she wanted, in writing.", "If her last wishes can be ignored, anyone's can be.", "(the animal charities' argument, paraphrased)", font="serif", w=1150, hl=[1], hlAt=4.0, rate=3.2)])),
 B("In May 2011, a judge ruled they didn't even have standing to sue.", T([CAL(1, "May", 2011, x=1050), O("gavel", 2350, 1000, s=1.0)], frm=0, to=1, tags=[BIG("NO STANDING", 3.2, y=.16)]), date="MAY 2011"),
 B("By their count, the trust had given away about four hundred and fifty million dollars by then. To dogs, a hundred thousand.", T([L("BY THE ANIMAL CHARITIES' COUNT, 2011", [R("Given away", "", 450000000, 1.4), R("To dogs", "", 100000, 6.0, hl=True)], w=1600)])),
]})

# ======================================================================= 12
ch.append({"title": "Where the Money Went", "years": "2008–today", "mood": "hope", "beats": [
 B("So where did it go?", ST(tags=[BIG("WHERE DID IT GO?", .1, y=.45)], push=.04)),
 B("Today the Helmsley Charitable Trust is one of America's larger private foundations. About four and a half billion dollars committed since 2008.", T([L("THE HELMSLEY CHARITABLE TRUST", [R("Committed since 2008", "approximately", 4500000000, 1.6, hl=True)], w=1600)])),
 B("More than a billion of that went to type 1 diabetes. Research and care. It's described as the biggest private funder in that field anywhere.", T([PH("insulin", "an insulin pump", x=1050, w=880, bw=False, r=-.04), L("WHERE IT WENT", [R("Type 1 diabetes", "research and care", None, 2.6, word="$1 billion +", hl=True)], x=2450, y=950, w=1300)], frm=0, to=1, focusAt=2.0, tags=[TAG("THE BIGGEST PRIVATE FUNDER IN THE FIELD", 5.2, y=.16)])),
 B("It funds research into Crohn's disease. And equipment for small rural hospitals across the American Midwest.", T([L("WHERE IT WENT", [R("Type 1 diabetes", "", None, 0, word="$1 billion +"), R("Crohn's disease", "research", None, .6, word="Funded"), R("Rural hospitals", "the Midwest", None, 3.2, word="Funded")], w=1600)])),
 B("Programs for children in sub-Saharan Africa. Health care in New York City.", T([L("WHERE IT WENT", [R("Type 1 diabetes", "", None, 0, word="$1 billion +"), R("Crohn's disease", "", None, 0, word="Funded"), R("Rural hospitals", "", None, 0, word="Funded"), R("Children, sub-Saharan Africa", "", None, .4, word="Funded"), R("Health care, New York City", "", None, 2.6, word="Funded")], w=1600)])),
 B("A great many people who never heard her name have been helped by her money.", ST(bg={"img": "parklane", "dark": .55}, tags=[BIG("HELPED", 1.4, y=.18)], push=.08)),
 B("And very little of it went to dogs.", ST(props=[SO("collar", x=.5, y=.62, s=.7, name="TROUBLE", at=.1)], spot={"x": .5, "y": .7, "at": .2, "r": 260})),
]})

# ======================================================================= 13
ch.append({"title": "The Last Word", "years": "", "mood": "grief", "beats": [
 B("So, here's the question I promised you.", T([P(W_OPEN, head=True, w=1150)])),
 B("Leona Helmsley was not a nice woman, by most of the evidence.", ST(figs=[LEO(at=.1)], spot={"x": .5, "y": .87, "at": .2, "r": 240})),
 B("She cheated on her taxes. She sued her dead son's estate. She cut two grandchildren out of her will with one cold sentence.", T([L("THE CASE AGAINST HER", [R("Taxes", "", None, .4, word="Guilty"), R("Her son's estate", "", None, 1.8, word="Sued"), R("Two grandchildren", "", None, 3.8, word="Cut out", hl=True)], w=1500)])),
 B("But it was her money. She earned a good part of it herself. And she wrote down, more than once, what she wanted done with it.", T([P("1. the care of dogs", "2. medical care for poor people", font="serif", title="2003", x=1050, w=1000), P("“purposes related to the provision of care for dogs”", font="serif", title="2004", x=2380, y=950, w=1000)], frm=0, to=1, focusAt=4.0)),
 B("The people she trusted did something else. Something you could argue has done far more good.", ST(bg={"img": "helmsleybldg", "dark": .55}, tags=[BIG("FAR MORE GOOD?", 2.6, y=.18)], push=.08)),
 B("Did they keep faith with her? Or betray her?", ST(tags=[BIG("KEPT FAITH?", .2, y=.36), BIG("OR BETRAYED HER?", 1.4, y=.56)], push=.04)),
 B("Before you answer, three lessons from this will. I'm not a lawyer, and this isn't legal advice.", T([C("THREE LESSONS", "not legal advice", w=820)])),
 B("One. Write it where it counts.", T([C("1", "write it where it counts", w=700, size=110)])),
 B("Her wishes about the dogs were in a separate mission statement. And the trust gave her trustees the final say.", T([P("“purposes related to the provision of care for dogs”", "(the mission statement: not the document that controlled the money)", font="serif", w=1150, size=38, hl=[1], hlAt=2.8, rate=3.4)])),
 B("If something matters to you, put it in the documents that control the money. In plain words.", T([P(W_OPEN, head=True, w=1150), O("pen", 2650, 1350, r=-.4)], frm=0)),
 B("Two. Choose your trustees as carefully as your heirs.", T([C("2", "choose your trustees as carefully as your heirs", w=760, size=110)])),
 B("They will read every line you leave. Leona chose family and her lawyer. They used the freedom she gave them.", ST(tags=[BIG("SOLE DISCRETION", 3.6, y=.45)], push=.04)),
 B("Three. If you leave someone out, how you say it matters.", T([C("3", "how you say it matters", w=700, size=110)])),
 B("For reasons which are known to them. Cold. But careful.", T([P("“for reasons which are known to them.”", "(the will of Leona Helmsley, 15 July 2005)", font="serif", w=1150, size=42, hl=[0], hlAt=.2, rate=3)])),
 B("Whatever you decide, decide it with a lawyer. Not alone at the kitchen table.", T([O("pen", 1250, 1000, r=-.3, s=1.2), O("glasses", 2150, 900, s=.9, r=.15)], frm=0, to=1)),
 B("And the dog? Trouble got what her guardian said she needed. A quiet place in the sun. Someone to brush her. Someone to stand guard.", SAT(cam=[[-82.6, 27.5, 3.0], [-82.56, 27.35, 2.4]], tags=[{"lon": SAR[0], "lat": SAR[1] + .12, "text": "SARASOTA", "at": .4}])),
 B("Which is about what most of us would want too.", ST(bg={"img": "maltese", "dark": .2, "blur": 0, "sat": 1}, push=.08)),
 B("The mausoleum at Sleepy Hollow is still there. The Manhattan skyline still glows in its glass.", ST(bg={"img": "mausoleum", "dark": .35}, push=.12)),
 B("And inside, there's a book. Where every year, two grandsons are meant to sign their names. To prove they came to see their father.", T([{"k": "book", "x": 1600, "y": 950, "w": 1900, "title": "VISITORS", "rows": ["  Visitor's name and date", "  Visitor's name and date"], "at": 2.4}], cam=[[1600, 950, 1.25], [1350, 820, 1.55]], focus=[1300, 800])),
 B("I'd like to know if they still do.", ST(bg={"img": "mausoleum", "dark": .65}, push=.04)),
 B("And I'd like to know what you think. Her trustees chose medical research over dogs. Were they right? Tell me in the comments.", ST(tags=[BIG("WERE THEY RIGHT?", .8, y=.42), TAG("TELL ME IN THE COMMENTS", 4.6, y=.6)], push=.04)),
 B("And tell me whose will we should read next. This has been Inheritology.", T([P(W_OPEN, head=True, w=1150, sign={"name": "Leona M. Helmsley", "date": "July 15, 2005", "at": .6})]), pause=1.6),
]})

story = {k: OLD[k] for k in ('sources', 'tags', 'about', 'hook', 'keySources') if k in OLD}
story.update({
 "id": "lw-helmsley", "brand": "lastword", "balls": {}, "narrator": "am_michael", "narratorRef": "tts/ref-eric.wav", "film": True, "era": "1994", "musicEra": "modern",
 "title": "Leona Helmsley Left $12 Million to Her Dog. Then the Real Fight Began.",
 "question": "Her trustees chose medical research over dogs. Did they keep faith with her, or betray her?",
 "talkNote": "Documents on screen are quoted from the record or labelled as summaries or illustrations; '[...]' marks omitted text.",
 "places": {}, "intro": {"mood": "uneasy", "beats": intro}, "chapters": ch,
 "outro": {"text": "Every will is the last word. Not every will gets to keep it.", "question": "Her trustees chose medical research over dogs. Were they right?", "next": "NEXT WILL"},
 "photos": {"leona": ["File:Leona Helmsley.jpg", True], "leonaprint": ["File:Leona Helmsley.jpg", False], "parklane": ["File:Park Lane Hotel (48063998571).jpg", False],
            "parklanefoyer": ["File:Helmsley Park Lane Hotel Foyer (4669446248).jpg", False], "helmsleybldg": ["File:The Helmsley Building at night, October 2024.jpg", False], "mausoleum": ["File:Harry Helmsley mausoleum.jpg", False], "esb": ["File:View of Empire State Building from Rockefeller Center New York City dllu.jpg", False], "palace": ["File:Villard Houses.jpg", False], "tudor": ["File:Tudor City 2003-2.jpg", False], "brooklyn": ["File:Brooklyn car strike LCCN2014711387.jpg", False], "greenwich": ["File:Greenwich, Connecticut - 16599932602.jpg", False], "tiara": ["File:Fife Diamond Tiara.jpg", False], "skyline80s": ["File:New York City skyline of Lower Manhattan in the 1980s.jpg", False], "surrogate": ["File:Surrogate's Court.JPG", False], "insulin": ["File:Insulin pump and infusion set.JPG", False], "maltese": ["File:Maltese Dog 1.jpg", False]},
 "portraits": {"leona": "File:Leona Helmsley.jpg"}, "cast": {}, "voices": {},
})
json.dump(story, open(OUT, 'w'), indent=1, ensure_ascii=False)
allb = [b for c in [story['intro']] + ch for b in c['beats']]
print('wrote', OUT, 'words', sum(len(b.get('say', '').split()) for b in allb), 'beats', len(allb), 'chapters', len(ch))
