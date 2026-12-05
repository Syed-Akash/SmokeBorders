"""Builds studio/doc/stories/lw-helmsley.json: The Last Word, episode 1 (Leona Helmsley's will), written 5 Dec 2026.
Script: lastword/helmsley/SCRIPT.md; every fact is in lastword/helmsley/FACTS.md with its source.
Will text on screen is only the exact wording quoted by the sources ('[...]' marks what is left out).
Run: python3 tools/storyboard/lastword_helmsley.py"""
import json, os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'studio', 'doc', 'stories', 'lw-helmsley.json')
_seed = [700]
def sd(): _seed[0] += 1; return _seed[0]
def A(preset, x, pose='idle', facing=1, h=0.62, y=0.95, **k): d = {"preset": preset, "x": x, "pose": pose, "facing": facing, "h": h, "y": y}; d.update(k); return d
def actors(*l, depth=0.88): return {"type": "actors", "list": list(l), "depth": depth}
def S(time, parts, weather=None, **k):
    d = {"shot": "set", "time": time, "parts": parts}
    if weather: d["weather"] = weather
    d.update(k); return d
def photo(img, cap, fb, move='in', **k): d = {"shot": "photo", "img": img, "move": move, "caption": cap, "fallback": fb}; d.update(k); return d
def card(time, place, date, size=170): return {"shot": "card", "time": time, "place": place, "date": date, "size": size}
def B(say, scene, do=None, **k): d = {"say": say, "scene": scene}; (do and d.update(do=do)); d.update(k); return d
def T(lines, bg): return {"talk": [dict(zip(("who", "text", "mood"), l)) for l in lines], "bg": bg}
def on(w, **k): d = {"on": w}; d.update(k); return d
def NAME(text, sub): return {"kind": "name", "text": text, "sub": sub, "dur": 3}
def BIG(text): return {"kind": "big", "text": text, "dur": 3}
OFF = {"shot": "off"}
# ---- The Last Word shots (scenes3.js)
NOTE = "From the will of 15 July 2005 (excerpts, as quoted in the record)"
def will(lines, hl=None, at=0.5, rate=2.5, head=False, **k):
    d = {"shot": "will", "lines": lines, "at": at, "rate": rate, "head": head, "note": NOTE}
    if hl is not None: d["hl"] = hl
    d.update(k); return d
def tree(nodes, links, title=None, **k): d = {"shot": "tree", "nodes": nodes, "links": links}; (title and d.update(title=title)); d.update(k); return d
def N(id, name, sub, x, y, at=0, **k): d = {"id": id, "name": name, "sub": sub, "x": x, "y": y, "at": at}; d.update(k); return d
def ledger(title, rows, total=None, **k): d = {"shot": "ledger", "title": title, "rows": rows}; (total and d.update(total=total)); d.update(k); return d
def R(who, note, amount=None, at=0, **k): d = {"who": who, "note": note, "at": at}; (amount is not None and d.update(amount=amount)); d.update(k); return d
def quote(text, who, where, hl=None, bg='black', **k): d = {"shot": "quote", "text": text, "who": who, "where": where, "bg": bg}; (hl and d.update(hl=hl)); d.update(k); return d

# ---- parts
def DOG(x=0.5, pose='sit', y=0.93, s=0.9, facing=1, **k): d = {"type": "maltese", "x": x, "y": y, "s": s, "pose": pose, "facing": facing, "depth": 0.9}; d.update(k); return d
def SKY(night=False, y=0.72, esb=0.56): return {"type": "skyline", "y": y, "night": night, "esb": esb, "depth": 0.2, "seed": sd()}
def STREET(y=0.86): return {"type": "land", "kind": "street", "y": y, "depth": 0.7}
def HILLS(y=0.62, n=3): return {"type": "hills", "y": y, "n": n, "seed": sd(), "depth": 0.15}
def GRASS(y=0.76): return {"type": "land", "kind": "grass", "y": y, "depth": 0.6}
def TREES(y=0.7, n=40, h=170): return {"type": "forest", "y": y, "n": n, "seed": sd(), "h": h, "depth": 0.4}

# ---- places
def room(time='day', *who, wall='#4a3a30', lamp=1, papers=3, window=0.35, dog=None, table=True):
    p = [{"type": "room", "flag": None, "window": window, "night": time == 'night', "depth": 0.3, "seed": sd(), "wall": wall}]
    if table: p.append({"type": "table", "lamp": lamp, "candles": 0, "papers": papers, "w": 900, "depth": 0.6, "seed": sd()})
    if who: p.append(actors(*who))
    if dog: p.append(dog)
    return S(time, p)
def suite(time='day', *who, dog=None):   # a hotel suite: pale walls, a window, no desk clutter
    return room(time, *who, wall='#6a5a4a', lamp=1, papers=0, window=0.5, dog=dog)
def court(view='bench', *who, jury=False):
    p = [{"type": "courtroom", "view": view, "jury": jury, "depth": 0.3, "seed": sd()}]
    back = [a for a in who if a.get('y', 0.95) < 0.7]; front = [a for a in who if a.get('y', 0.95) >= 0.7]
    if back and view in ('bench', 'jury'): p += [actors(*[dict(a, y=0.72) for a in back]), {"type": "benchfront", "view": view, "depth": 0.3}]
    if front: p.append(actors(*front))
    return S('day', p)
def city(time='day', *who, extra=(), night=None, esb=0.56):
    n = time == 'night' if night is None else night
    p = [SKY(n, esb=esb)] + list(extra) + [STREET()]
    if who: p.append(actors(*who))
    return S(time, p)
def hotel(name, kind='tower', time='day', *who, dog=None, x=0.5, s=0.75):
    p = ([SKY(time == 'night', y=0.74)] if kind != 'beach' else [{"type": "sea", "y": 0.7, "depth": 0.2}]) + \
        [{"type": "hotelfront", "name": name, "kind": kind, "night": time == 'night', "x": x, "s": s, "y": 0.9, "depth": 0.45}]
    if kind == 'beach': p.append({"type": "palms", "n": 5, "y": 0.9, "wind": 0.2, "h": 420, "seed": sd(), "depth": 0.55})
    p.append({"type": "land", "kind": "sand" if kind == 'beach' else "street", "y": 0.9, "depth": 0.7})
    if who: p.append(actors(*who))
    if dog: p.append(dog)
    return S(time, p)
def mansion(time='dusk', *who, s=0.7):
    p = [HILLS(0.6, 2), TREES(0.66), {"type": "mansion", "night": time in ('night', 'dusk'), "s": s, "y": 0.8, "depth": 0.45}, GRASS(0.8)]
    if who: p.append(actors(*who))
    return S(time, p)
def ballroom(*who):
    p = [{"type": "ballroom", "depth": 0.3, "seed": sd()}]
    if who: p.append(actors(*who))
    return S('night', p)
def prison(time='dawn', *who):
    p = [HILLS(0.62, 2), {"type": "prison", "night": time == 'night', "depth": 0.45}, {"type": "land", "kind": "street", "y": 0.82, "depth": 0.7}]
    if who: p.append(actors(*who))
    return S(time, p)
def cemetery(time='day', *who, glow=False, s=0.62, weather=None):
    p = [HILLS(0.58, 3), TREES(0.64, 30, 200), {"type": "graves", "rows": 2, "n": 7, "y": 0.86, "col": "#a8a294", "depth": 0.75},
         {"type": "mausoleum", "x": 0.5, "y": 0.82, "s": s, "glow": glow, "depth": 0.5}, GRASS(0.84)]
    if who: p.append(actors(*who))
    return S(time, p, weather)
def beach(time='day', *who, dog=None):
    p = [{"type": "sea", "y": 0.62, "depth": 0.3}, {"type": "land", "kind": "sand", "y": 0.78, "depth": 0.6},
         {"type": "palms", "n": 6, "y": 0.8, "wind": 0.2, "h": 420, "seed": sd(), "depth": 0.45}]
    if who: p.append(actors(*who))
    if dog: p.append(dog)
    return S(time, p)
def jet(time='day', over='clouds'):
    g = [{"type": "sea", "y": 0.84, "depth": 0.2}] if over == 'sea' else [HILLS(0.86, 2)]
    return S(time, g + [{"type": "bizjet", "x0": -0.15, "x1": 1.15, "y": 0.38, "s": 0.8, "dur": 9, "climb": 0.05, "depth": 0.5}])
def lab(*who):
    p = [{"type": "lab", "depth": 0.3}]
    if who: p.append(actors(*who))
    return S('day', p)
def clinic(*who):
    p = [{"type": "clinic", "depth": 0.4, "name": "COUNTY HOSPITAL", "seed": sd()}]
    if who: p.append(actors(*who))
    return S('day', p)
def newsroom(time='night', *who):
    return room(time, *who, wall='#3a4048', lamp=1, papers=6, window=0.2)
def factory(*who):
    p = [{"type": "room", "flag": None, "window": 0.6, "night": False, "depth": 0.3, "seed": sd(), "wall": '#5a5248'},
         {"type": "table", "lamp": 0, "candles": 0, "papers": 1, "w": 1400, "depth": 0.6, "seed": sd(), "cloth": '#8a7a6a'}]
    if who: p.append(actors(*who))
    return S('day', p)
def street_bk(time='day', *who):   # Brooklyn, 1930s: houses, a street
    p = [{"type": "town", "y": 0.78, "n": 14, "gap": 150, "h": 190, "col": '#5a4034', "depth": 0.35, "seed": sd()}, STREET(0.86)]
    if who: p.append(actors(*who))
    return S(time, p)

# Leona at four ages, and Harry
LY = lambda x, pose='idle', f=1, **k: A('leona_young', x, pose, f, **k)
LE = lambda x, pose='idle', f=1, **k: A('leona', x, pose, f, **k)
LQ = lambda x, pose='idle', f=1, **k: A('leona_queen', x, pose, f, **k)
LO = lambda x, pose='idle', f=1, **k: A('leona_old', x, pose, f, **k)
HA = lambda x, pose='idle', f=1, **k: A('harry', x, pose, f, **k)

WILL_OPEN = "I, LEONA M. HELMSLEY, a resident of the State, City and County of New York, declare this to be my Last Will and Testament."
WILL_TOMB = "I direct that my Trustees arrange for the Mausoleums to be acid washed or steam cleaned at least once a year."
WILL_DOG_ALVIN = "I leave my dog Trouble, if she survives me, to my brother ALVIN ROSENTHAL, if he survives me,"
WILL_GRAVE = "unless such beneficiary visits the grave of my late son JAY PANZIRER, at least once each calendar year,"
WILL_REG = "My Trustees shall have placed in the Helmsley Mausoleum a register to be signed by each visitor"
WILL_12M = "I leave the sum of Twelve Million Dollars ($12,000,000) to the Trustees of the LEONA HELMSLEY JULY 2005 TRUST,"
WILL_BURY = "I direct that when my dog, Trouble, dies, her remains shall be buried next to my remains in the Helmsley Mausoleum"
WILL_OUT = "I have not made any provisions in this Will for my grandson CRAIG PANZIRER or my granddaughter MEEGAN PANZIRER for reasons which are known to them."

# the family, for the tree shots (x, y on a 0-1 board)
FAM = {
 "leona": N("leona", "LEONA HELMSLEY", "1920–2007", 0.5, 0.14),
 "harry": N("harry", "HARRY HELMSLEY", "died 1997", 0.78, 0.14),
 "alvin": N("alvin", "ALVIN ROSENTHAL", "her brother", 0.16, 0.14),
 "jay": N("jay", "JAY PANZIRER", "her son · died 1982", 0.5, 0.42),
 "david": N("david", "DAVID", "grandson", 0.2, 0.74), "walter": N("walter", "WALTER", "grandson", 0.4, 0.74),
 "craig": N("craig", "CRAIG", "grandson", 0.6, 0.74), "meegan": N("meegan", "MEEGAN", "granddaughter", 0.8, 0.74),
}
def fam(*ids, at=None, **over):
    out = []
    for i in ids:
        n = dict(FAM[i]); (at and i in at and n.update(at=at[i])); (i in over and n.update(over[i])); out.append(n)
    return out
LINKS = [["leona", "harry", 0, "marriage"], ["leona", "jay", 0, "child"], ["jay", "david", 0, "child"], ["jay", "walter", 0, "child"], ["jay", "craig", 0, "child"], ["jay", "meegan", 0, "child"]]
def links(*keep): return [l for l in LINKS if l[0] in keep and l[1] in keep]

# ======================================================================= COLD OPEN
intro = [
 B("The will was signed on a Friday in July 2005, at 36 Central Park South, the address of one of her own hotels.",
   card("15 JULY 2005", "36 CENTRAL PARK SOUTH", "New York · a Friday", 170),
   [on("Central", scene=photo("parklane", "The Park Lane Hotel, 36 Central Park South", hotel("PARK LANE", 'tower', 'day'), move='up'))], date="15 JULY 2005", cam={"lon": -74.0, "lat": 40.7, "scale": 3000}),
 B("Three witnesses. One lawyer. And one very old woman who knew exactly what she wanted.",
   suite('day', A('lawyer', 0.3, 'hold', 1), LO(0.55, 'idle', -1, mood='grim'), A('trustee', 0.78, 'idle', -1)),
   [on("woman", scene=suite('day', LO(0.5, 'hold', 1, mood='smug')))]),
 B("It is not a long document, as these things go. It tells you where she wants to be buried, and what she wants to be wearing. It tells you how often the tomb should be cleaned.",
   will([WILL_OPEN], head=True, at=0.3, rate=4.5),
   [on("buried", scene=cemetery('dusk', glow=True)), on("cleaned", scene=will(["[...]", WILL_TOMB, "[...]"], hl=[1], at=0.4, rate=3.2))]),
 B("It tells you which of her grandchildren get ten million dollars, and which get nothing at all.",
   tree(fam("david", "walter", "craig", "meegan", at={"walter": .3, "craig": .6, "meegan": .9}), [],
        david={"tag": "$10,000,000", "tagAt": 1.6}, walter={"tag": "$10,000,000", "tagAt": 1.9}, craig={"stamp": "NOTHING", "stampAt": 3.6}, meegan={"stamp": "NOTHING", "stampAt": 3.9})),
 B("And somewhere in Article One, between the instructions for the mausoleum and the money for her brother, there is a line that ended up on the front page of every newspaper in America.",
   will(["[...]", WILL_TOMB, "[...]", WILL_DOG_ALVIN, "[...]"], hl=[], at=99),
   [on("brother", scene=tree(fam("leona", "alvin", alvin={"tag": "$15,000,000", "tagAt": 0.8}), [])), on("newspaper", sfx="riser", scene=newsroom('night', A('newyorker80', 0.5, 'hold', 1, mood='shock')))]),
 B("Twelve million dollars. Left in trust. For the care of a small white dog named Trouble.",
   will(["[...]", WILL_12M, "[...]"], hl=[1], at=0.2, rate=4.0),
   [on("small", scene=suite('day', dog=DOG(0.5, 'sit', s=1.4, y=0.95)), sfx="braam"), on("Trouble", card=NAME("Trouble", "a Maltese · New York"))]),
 B("That line is the part everybody remembers. It's the joke. Even the lawyers' trade press couldn't resist it.",
   newsroom('night', A('newyorker80', 0.35, 'hold', 1, mood='happy'), A('newyorker80w', 0.62, 'shrug', -1, mood='happy'))),
 T([("REP1", "Twelve million. To the dog.", "shock"), ("REP2", "Put it on the front page.", "smug")],
   newsroom('night')),
 B("But it's not the strangest thing she left behind. Not even close. Because the dog got twelve million. And there were billions more.",
   suite('night', dog=DOG(0.42, 'lie', s=1.2)), [on("billions", scene=card("$5–8 BILLION", "THE REST OF IT", "estimated, 2008", 170))]),
 B("And she had written down, in a separate document, where she wanted those billions to go.",
   room('night', LO(0.5, 'hold', 1), lamp=1, papers=2, dog=DOG(0.72, 'sit', s=0.7, facing=-1))),
 B("Almost none of it went there.",
   quote("Almost none of it went there.", "", "", plain=1, bg='black'), pause=1.0),
 B("This is The Last Word. We read real wills, line by line, and we follow the money to the people it was meant for, and the people it actually reached.",
   will([WILL_OPEN], head=True, at=99), [on("money", scene=ledger("WHO GETS WHAT", [R("The dog", "in trust", 12000000, 0.2), R("Two grandsons", "$10M each", 20000000, 0.6), R("Two grandchildren", "", None, 1.0, word="Nothing")]))]),
 B("Tonight: the last will and testament of Leona Helmsley.",
   photo("leona", "Leona Helmsley", suite('day', LQ(0.5, 'idle', 1, mood='smug')), focus=[0.5, 0.35]),
   [on("Leona", card=NAME("Leona Helmsley", "1920 – 2007"))]),
 B("And by the end, I want you to decide something for me. Because the courts decided one way. And I'm honestly not sure which way I'd have gone.",
   court('bench', A('judge_w', 0.5, 'idle', 1, h=0.5, y=0.62)), [on("honestly", scene=cemetery('night', glow=True, s=0.7))]),
 {"do": [{"logo": 1}], "pause": 3.6},
]

ch = []
# ======================================================================= 1
ch.append({"title": "The Hatmaker's Daughter", "years": "1920–1968", "mood": "uneasy", "beats": [
 B("She wasn't born Leona, and she wasn't born rich.",
   street_bk('day', LY(0.5, 'idle', 1, h=0.42, spec={"hair": "#2a1a12"})), date="1920"),
 B("She was born Lena Mindy Rosenthal, on the Fourth of July, 1920, in Marbletown, New York.",
   card("4 JULY 1920", "MARBLETOWN, NEW YORK", "Lena Mindy Rosenthal is born", 170),
   [on("Marbletown", scene=S('day', [HILLS(0.6, 3), TREES(0.68, 40), {"type": "farm", "x": 0.6, "s": 0.6, "y": 0.74, "night": False, "depth": 0.5}, GRASS(0.78)]))]),
 B("Her father, Morris, made hats. Her mother, Ida, kept the house. Both had come over from Poland.",
   factory(A('newyorker80', 0.4, 'hold', 1, spec={"coat": "#3a3a3a", "hair": "#2a2a2a", "beard": "mustache"}), A('newyorker80w', 0.65, 'idle', -1, spec={"coat": "#5a4a3a"})),
   [on("Poland", scene=tree([N("morris", "MORRIS", "hatmaker", 0.35, 0.3), N("ida", "IDA", "", 0.65, 0.3, 0.2), N("lena", "LENA", "born 1920", 0.5, 0.66, 0.8)],
                            [["morris", "ida", 0.2, "marriage"], ["morris", "lena", 0.6, "child"]], title="THE ROSENTHALS"))]),
 B("When Lena was still a girl, the family moved to Brooklyn.",
   street_bk('dusk', LY(0.3, 'idle', 1, h=0.42, walk=[0.15, 0.6, 0, 5]), A('newyorker80w', 0.7, 'idle', -1))),
 B("She didn't finish high school. She left Abraham Lincoln High before graduating, and then she did something that tells you a great deal about the woman she was going to become.",
   street_bk('day', LY(0.5, 'hold', 1, mood='grim')), [on("tells", scene=room('night', LY(0.5, 'think', 1), wall='#3a3030', papers=1))]),
 B("She kept changing her name.",
   quote("She kept changing her name.", "", "", plain=1, bg='paper')),
 B("Lee Roberts. Mindy Roberts. Leni Roberts.",
   card("LEE ROBERTS", "MINDY ROBERTS", "Leni Roberts", 150)),
 B("The hatmaker's daughter tried them on one after another, until she settled on the one that sounded like money. Leona Roberts.",
   room('day', LY(0.45, 'hips', 1, mood='smug'), wall='#5a4040', papers=0), [on("Leona", card=BIG("LEONA ROBERTS"))]),
 B("In 1938 she married a lawyer named Leo Panzirer. They had a son, Jay.",
   S('day', [{"type": "room", "flag": None, "window": 0.4, "night": False, "depth": 0.3, "seed": sd(), "wall": '#6a5a4a'}, actors(LY(0.42, 'idle', 1, mood='happy'), A('lawyer', 0.6, 'idle', -1, spec={"glasses": 0, "hair": "#2a1a10"}))]),
   [on("Jay", scene=tree(fam("leona", "jay", leona={"name": "LEONA", "sub": "m. Leo Panzirer, 1938"}, jay={"sub": "her only son", "at": 0.3}), [["leona", "jay", 0.2, "child"]]))], date="1938"),
 B("Hold on to that name, because the will comes back to him, and to his children, and it is not kind.",
   tree(fam("leona", "jay", "david", "walter", "craig", "meegan", leona={"dim": 1}, jay={"focus": 1}, at={"david": .4, "walter": .6, "craig": .8, "meegan": 1.0}), links("leona", "jay", "david", "walter", "craig", "meegan"), focus="jay", focusAt=0.2)),
 B("The marriage ended. She married a garment executive named Joseph Lubin. That one ended too. Then she married him again. That one ended as well.",
   card("1 · 2 · 3", "MARRIAGES", "Panzirer · Lubin · Lubin again", 150),
   [on("Lubin", scene=room('day', LY(0.35, 'cross', 1, mood='grim'), A('newyorker80', 0.62, 'shrug', -1), papers=0, wall='#4a4048')), on("again", scene=room('night', LY(0.35, 'toast', 1, mood='happy'), A('newyorker80', 0.62, 'toast', -1, mood='happy'), papers=0, wall='#4a4048'))]),
 B("And somewhere in all of that, Leona Roberts found the thing she was actually good at. Real estate.",
   city('day', LY(0.45, 'point', 1), esb=0.62), [on("Real", card=BIG("REAL ESTATE"))]),
 B("She worked in a sewing factory. Then she got a job at a New York real estate firm, and climbed.",
   factory(LY(0.3, 'dig', 1, prop='paper'), A('newyorker80w', 0.6, 'dig', 1)), [on("climbed", scene=room('day', LE(0.5, 'point', 1), wall='#3a4048', papers=5))]),
 B("She became a senior vice-president at one of the city's established brokerages, Brown Harris Stevens. She was already a millionaire.",
   room('day', LE(0.4, 'hips', 1, mood='smug'), A('newyorker80', 0.68, 'idle', -1), wall='#2e3440', papers=4),
   [on("Brown", card=NAME("Brown Harris Stevens", "senior vice-president")), on("millionaire", card=BIG("A MILLIONAIRE"))]),
 B("That part tends to get lost in the story. Before the hotels, before the tiara, before the dog, she made her own money, in a business that did not hand it to women.",
   city('dusk', LE(0.5, 'idle', 1, walk=[0.2, 0.55, 0, 6]), A('newyorker80', 0.8, 'idle', -1), A('newyorker80', 0.9, 'idle', -1, spec={"hair": "#6a6a6a"})),
   [on("tiara", scene=suite('night', LQ(0.5, 'idle', 1, mood='smug'))), on("money", scene=city('night', LE(0.5, 'hips', 1, mood='smug'), esb=0.4))]),
]})

# ======================================================================= 2
ch.append({"title": "Harry", "years": "1968–1972", "mood": "hope", "beats": [
 B("In 1968 she met Harry Helmsley.",
   room('night', LE(0.38, 'idle', 1, mood='happy'), HA(0.62, 'idle', -1, mood='happy'), wall='#4a3a2a', papers=0), date="1968"),
 B("If you've ever looked up at the Empire State Building, you've looked at a building Harry's company managed.",
   city('day', esb=0.5), [on("Empire", card=NAME("Empire State Building", "managed by Harry's company"))]),
 B("He was one of the most powerful men in New York real estate: an office tower on Park Avenue, the Tudor City apartments, a management company that ran buildings all over Manhattan.",
   photo("helmsleybldg", "The Helmsley Building on Park Avenue", city('night', esb=0.3), move='up'),
   [on("Tudor", scene=city('dusk', HA(0.45, 'point', 1), esb=0.75)), on("Manhattan", scene=city('night', esb=0.5, night=True))]),
 B("By the time he died, his estate was put at well over five billion dollars.",
   card("$5,000,000,000+", "HARRY'S ESTATE", "as estimated at his death", 150)),
 B("He was also married. He had been married for thirty-three years.",
   room('day', HA(0.4, 'think', 1, mood='grim'), A('widow80s', 0.65, 'idle', -1, spec={"hair": "#a8a4a0"}), papers=0, wall='#4a4a40'),
   [on("thirty", card=BIG("33 YEARS"))]),
 B("He divorced his wife, and on the eighth of April, 1972, he married Leona.",
   card("8 APRIL 1972", "NEW YORK", "Harry Helmsley marries Leona", 170),
   [on("married", scene=S('day', [{"type": "room", "flag": None, "window": 0.6, "night": False, "depth": 0.3, "seed": sd(), "wall": '#7a6a58'}, actors(LE(0.4, 'toast', 1, mood='happy'), HA(0.6, 'toast', -1, mood='happy'))]))], date="1972"),
 B("She was fifty-one. And together they built something new. Hotels.",
   city('dusk', LE(0.42, 'idle', 1, mood='smug'), HA(0.58, 'point', -1), esb=0.7), [on("Hotels", scene=hotel("HELMSLEY", 'tower', 'night'), sfx="riser")]),
]})

# ======================================================================= 3
ch.append({"title": "Where the Queen Stands Guard", "years": "1980s", "mood": "tension", "beats": [
 B("The flagship was the Helmsley Palace, on Madison Avenue. And the woman who ran it put herself in the advertisements.",
   hotel("HELMSLEY PALACE", 'palace', 'night', s=0.62), [on("advertisements", scene=suite('night', LQ(0.5, 'wave', 1, mood='smug')))], date="1980s"),
 B("For the better part of a decade, Leona Helmsley smiled out of the glossy magazines in evening gowns and a tiara.",
   ballroom(LQ(0.5, 'idle', 1, mood='happy', h=0.7, y=1.0)), [on("tiara", scene=ballroom(LQ(0.5, 'toast', 1, mood='smug', h=0.9, y=1.12)))]),
 B("The slogan said the Palace was the only hotel in the world \"where the Queen stands guard.\"",
   quote("where the Queen stands guard", "Helmsley Palace advertisements", "the 1980s", hl="the Queen", bg='paper')),
 B("By the beginning of 1989, she directly controlled twenty-three hotels.",
   card("23 HOTELS", "UNDER HER CONTROL", "early 1989", 170), [on("controlled", scene=hotel("HELMSLEY", 'tower', 'night', LE(0.32, 'hips', 1), s=0.7, x=0.6))]),
 B("But \"the Queen\" was not just a slogan, according to the people who worked for her.",
   hotel("HELMSLEY PALACE", 'palace', 'day', A('hotel_manager', 0.3, 'idle', 1, mood='sad'), A('housekeeper', 0.7, 'idle', -1, mood='sad'), s=0.6)),
 B("At her trial, former employees would describe a boss who terrorized the help and the executives alike.",
   court('bench', A('housekeeper', 0.35, 'idle', 1, mood='sad', h=0.5, y=0.82), A('hotel_manager', 0.65, 'idle', -1, mood='grim', h=0.5, y=0.82), jury=True)),
 T([("CLERK1", "She's coming down.", "shock"), ("CLERK2", "Straighten the flowers. All of them.", "shock")],
   suite('day')),
 B("The press gave her a nickname that stuck harder than the one in the ads.",
   newsroom('night', A('newyorker80', 0.45, 'hold', 1, mood='smug'))),
 B("The Queen of Mean.",
   quote("The Queen of Mean.", "the nickname the press gave her", "", bg='black'), [on("Mean", sfx="braam")]),
 B("Now, here's where I'd like you to keep two things in your head at the same time, because this story only works if you do.",
   room('night', LE(0.5, 'think', 1), papers=1, wall='#2a2a30')),
 B("She was, by many accounts, a very hard person to work for. And she was also, in her own private way, capable of enormous loyalty, to Harry, and later, to a dog.",
   suite('day', LE(0.4, 'point', 1, mood='angry'), A('housekeeper', 0.68, 'idle', -1, mood='shock')),
   [on("loyalty", scene=room('night', LE(0.38, 'idle', 1, mood='happy'), HA(0.6, 'idle', -1, mood='happy'), papers=0, wall='#4a3a2a')),
    on("dog", scene=suite('day', LO(0.4, 'idle', 1, mood='happy'), dog=DOG(0.62, 'sit', s=0.8, facing=-1)))]),
 B("Both of those things are in the will. You'll see.",
   will([WILL_OPEN], head=True, at=99)),
]})

# ======================================================================= 4
ch.append({"title": "Jay", "years": "1982", "mood": "grief", "beats": [
 B("On the thirty-first of March, 1982, Leona's only son, Jay Panzirer, died of a heart attack.",
   card("31 MARCH 1982", "JAY PANZIRER DIES", "a heart attack", 170), [on("Jay", scene=tree(fam("leona", "jay", jay={"stamp": "DIED 1982", "stampAt": 1.2}), [["leona", "jay", 0.2, "child"]]))], date="1982"),
 B("What happened next is a matter of public record, and it's hard to read.",
   cemetery('day', A('newyorker80w', 0.3, 'idle', 1, mood='sad'), A('newyorker80', 0.45, 'idle', 1, mood='sad'), weather='rain')),
 B("Jay's widow was living in a property owned by the Helmsleys. Shortly after the funeral, she received an eviction notice.",
   S('day', [{"type": "houses", "n": 6, "y": 0.8, "depth": 0.4, "seed": sd()}, GRASS(0.82), actors(A('widow80s', 0.5, 'hold', 1, mood='shock'))]),
   [on("eviction", scene={"shot": "doc", "kind": "letter", "header": "NOTICE", "lines": ["(an eviction notice)", "served on Jay Panzirer's widow, 1982"], "hl": 0})]),
 B("Then Leona went to court against her own son's estate. She said Jay had borrowed money and property from her, and she wanted it back.",
   court('witness', LE(0.3, 'point', 1, mood='angry', h=0.55, y=0.9), A('lawyer', 0.58, 'hold', -1, h=0.55, y=0.92))),
 B("She won. The court awarded her a hundred and forty-six thousand, ninety-two dollars.",
   ledger("JAY'S ESTATE", [R("Leona Helmsley", "awarded by the court", 146092, 0.3, hl=True)])),
 B("Jay left four children. Two grandsons, David and Walter. And two more, Craig and Meegan.",
   tree(fam("jay", "david", "walter", "craig", "meegan", at={"david": .8, "walter": 1.2, "craig": 2.4, "meegan": 2.8}), links("jay", "david", "walter", "craig", "meegan"))),
 B("Twenty-five years later, all four of them would be named in her will. Two of them would be left ten million dollars each. The other two would get one sentence.",
   tree(fam("jay", "david", "walter", "craig", "meegan", david={"tag": "$10,000,000", "tagAt": 3.6}, walter={"tag": "$10,000,000", "tagAt": 3.8}, craig={"tag": "ONE SENTENCE", "tagCol": "#8a1a1a", "tagAt": 6.0}, meegan={"tag": "ONE SENTENCE", "tagCol": "#8a1a1a", "tagAt": 6.2}),
        links("jay", "david", "walter", "craig", "meegan")), [on("sentence", sfx="braam")]),
]})

# ======================================================================= 5
ch.append({"title": "The House in Greenwich", "years": "1983–1985", "mood": "uneasy", "beats": [
 B("In 1983 the Helmsleys bought a country house. Dunnellen Hall, in Greenwich, Connecticut. A mansion of more than twenty rooms. Eleven million dollars.",
   mansion('day'), [on("Dunnellen", card=NAME("Dunnellen Hall", "Greenwich, Connecticut")), on("Eleven", card=BIG("$11,000,000"))], date="1983"),
 B("And then they renovated it.",
   mansion('day', A('contractor', 0.3, 'dig', 1), A('contractor', 0.72, 'hold', -1, spec={"hair": "#6a4a2a"}))),
 B("There was a dance floor. It cost a million dollars on its own.",
   ballroom(), [on("million", card=BIG("$1,000,000 DANCE FLOOR"))]),
 B("There was a silver clock. A mahogany card table. By the end, the remodeling bills came to about eight million dollars.",
   room('night', wall='#4a3020', papers=0, lamp=1),
   [on("eight", scene=ledger("DUNNELLEN HALL", [R("The house", "bought 1983", 11000000, 0.2), R("The remodeling", "the bills, by the end", 8000000, 0.9, hl=True)]))]),
 B("Here's the trouble. A lot of those bills weren't paid. And the ones that were paid, according to the contractors, weren't paid by the Helmsleys.",
   mansion('dusk', A('contractor', 0.4, 'hold', 1, mood='angry'), A('contractor', 0.6, 'shrug', -1, mood='angry', spec={"hair": "#6a4a2a"}))),
 T([("BUILDER", "Who's paying for the dance floor?", "angry"), ("BUILDER2", "Says here... the hotel.", "shock")],
   room('day', wall='#5a4a3a')),
 B("When the contractors sued over money they said they were owed, they also revealed something worse.",
   court('witness', A('contractor', 0.3, 'point', 1, mood='angry', h=0.55, y=0.9), A('lawyer', 0.6, 'hold', -1, h=0.55, y=0.92))),
 B("Much of the work on the private house, they said, had been billed to the hotels, as if it were a business expense.",
   {"shot": "doc", "kind": "letter", "header": "INVOICE", "lines": ["Work at Dunnellen Hall, Greenwich", "billed to: the hotels (as the contractors alleged)"], "hl": 1}),
 B("In 1985, copies of those invoices were sent to the New York Post.",
   newsroom('night', A('newyorker80', 0.45, 'hold', 1, mood='shock')), [on("Post", card=NAME("The New York Post", "1985"))], date="1985"),
 T([("EDITOR", "Who sent these?", "shock"), ("REPORTER", "No name. Just invoices. Hundreds of them.", "smug")],
   newsroom('night')),
 B("You can probably guess what happens when a tabloid gets that kind of envelope.",
   newsroom('night', A('newyorker80', 0.3, 'point', 1, mood='happy'), A('newyorker80w', 0.6, 'hold', -1, mood='happy'), A('newyorker80', 0.82, 'hold', -1, spec={"hair": "#8a8478"}))),
 B("There's a smaller story, told in her obituary in the Irish Times, that I think says even more.",
   room('day', A('jeweller', 0.6, 'idle', -1), wall='#2a2a30', papers=0, lamp=1)),
 B("She once had a jeweller rewrite a bill so that she could avoid the sales tax. The tax in question came to four dollars.",
   room('day', LE(0.38, 'point', 1, mood='smug'), A('jeweller', 0.64, 'hold', -1, mood='shock'), wall='#2a2a30', papers=1, lamp=1),
   [on("four", card=BIG("$4"))]),
 T([("JEWELLER", "It's only four dollars, Mrs. Helmsley.", "shock"), ("LEONA", "That's how the rich get richer.", "smug")],
   room('day', wall='#2a2a30', papers=0, lamp=1)),
 B("And her explanation, as the paper reported it, was this: \"That's how the rich get richer.\"",
   quote("That's how the rich get richer.", "Leona Helmsley", "as reported in her obituary, The Irish Times", hl="richer")),
 B("Four dollars. For a woman who helped run a five-billion-dollar empire.",
   ledger("THE SALES TAX", [R("The tax she avoided", "on one jewellery bill", 4, 0.2, hl=True), R("The empire", "Harry's estate, as estimated", 5000000000, 1.4)])),
]})

# ======================================================================= 6
ch.append({"title": "The Little People", "years": "1988–1994", "mood": "tension", "beats": [
 B("In 1988, the United States Attorney in Manhattan, a prosecutor named Rudolph Giuliani, brought charges against the Helmsleys. Tax evasion, fraud, and more.",
   photo("foley", "Federal courthouses, Foley Square, Manhattan", court('bench', A('prosecutor88', 0.5, 'point', 1, h=0.5, y=0.84))),
   [on("Giuliani", card=NAME("Rudolph Giuliani", "US Attorney, Manhattan, 1988")), on("Tax", scene=court('bench', A('prosecutor88', 0.42, 'point', 1, mood='grim', h=0.5, y=0.84)))], date="1988"),
 B("Harry never stood trial. He was elderly and had suffered a stroke, and the court found him unfit.",
   room('day', HA(0.5, 'idle', 1, mood='sad'), wall='#4a4a46', papers=0, lamp=0), [on("unfit", card=BIG("UNFIT FOR TRIAL"))]),
 B("So in the summer of 1989, Leona sat in the courtroom alone.",
   court('gallery', LE(0.5, 'idle', 1, mood='grim', h=0.42, y=0.6)), date="1989"),
 B("The prosecution called a parade of former employees.",
   court('jury', A('hotel_manager', 0.2, 'idle', 1, h=0.48, y=0.88), A('housekeeper', 0.32, 'idle', 1, h=0.48, y=0.88), A('newyorker80', 0.44, 'idle', 1, h=0.48, y=0.88), jury=True)),
 B("And one of them, a former housekeeper named Elizabeth Baum, told the jury about something she said she'd heard her employer say.",
   court('witness', A('housekeeper', 0.3, 'idle', 1, mood='grim', h=0.55, y=0.9)), [on("Baum", card=NAME("Elizabeth Baum", "former housekeeper, witness"))]),
 T([("PROS", "What did Mrs. Helmsley tell you?", "grim"), ("BAUM", "She said, \"We don't pay taxes. Only the little people pay taxes.\"", "grim")],
   court('witness')),
 B("\"We don't pay taxes. Only the little people pay taxes.\"",
   quote("We don't pay taxes. Only the little people pay taxes.", "as Elizabeth Baum testified", "US District Court, Manhattan, 1989", hl="little people"), [on("little", sfx="braam")]),
 B("Leona denied ever saying it. To the end of her life she denied it.",
   court('witness', LE(0.32, 'cross', 1, mood='angry', h=0.55, y=0.9))),
 B("It didn't matter. From that day on, that sentence was attached to her name like a price tag.",
   newsroom('night', A('newyorker80', 0.5, 'hold', 1, mood='smug')), [on("price", scene=quote("Only the little people pay taxes.", "", "", hl="little people", size=84))]),
 B("On the thirtieth of August, 1989, the jury came back.",
   card("30 AUGUST 1989", "THE VERDICT", "US District Court, Manhattan", 170)),
 T([("FOREMAN", "Guilty.", "grim")], court('jury', jury=True)),
 B("Guilty on thirty-three counts: conspiracy, tax evasion, false tax returns, mail fraud. The taxes she had evaded came to more than a million dollars.",
   card("33 COUNTS", "GUILTY", "conspiracy · tax evasion · false returns · mail fraud", 170),
   [on("taxes", scene=court('bench', LE(0.5, 'idle', 1, mood='shock', h=0.5, y=0.86)))]),
 B("In December, she was sentenced to four years in prison, seven hundred and fifty hours of community service, and a fine of seven point one million dollars.",
   ledger("THE SENTENCE", [R("Prison", "", None, 0.3, word="4 years"), R("Community service", "", None, 1.6, word="750 hours"), R("The fine", "", 7100000, 3.2, hl=True)])),
 B("The appeals took time. When she finally reported to federal prison, the date was the fifteenth of April, 1992.",
   prison('dawn', LE(0.4, 'idle', 1, mood='grim', walk=[0.2, 0.42, 0, 4])), [on("fifteenth", scene=card("15 APRIL 1992", "REPORTS TO PRISON", "federal prison", 170))], date="1992"),
 B("If you're not American: April the fifteenth is the day Americans file their taxes.",
   card("15 APRIL", "TAX DAY", "the day Americans file their taxes", 170)),
 B("I'm not saying anyone planned that. I'm saying it happened.",
   prison('day'), pause=0.6),
 B("She was released in January 1994. With house arrest at the end, she'd served about twenty-one months.",
   prison('day', LE(0.55, 'idle', -1, walk=[0.45, 0.8, 0, 5])), [on("twenty", card=BIG("ABOUT 21 MONTHS"))], date="1994"),
]})

# ======================================================================= 7
ch.append({"title": "Trouble", "years": "1997–2005", "mood": "grief", "beats": [
 B("Harry Helmsley died in 1997. They had been married for almost twenty-five years.",
   cemetery('dusk', LO(0.32, 'idle', 1, mood='sad'), glow=True), [on("twenty", card=BIG("ALMOST 25 YEARS"))], date="1997"),
 B("Leona began taking the empire apart almost at once. Building after building, deal after deal, turning bricks into money.",
   room('day', LO(0.4, 'point', 1), A('lawyer', 0.66, 'hold', -1), wall='#2e3440', papers=6), [on("Building", scene=city('day', esb=0.45)), on("bricks", scene=city('night', night=True, esb=0.7))]),
 B("And the money was headed somewhere very specific, which we'll get to.",
   room('night', LO(0.5, 'hold', 1), papers=2, wall='#2a2a30')),
 B("She was in her late seventies now. No husband. A son long dead. A family she was not close to, with two exceptions.",
   suite('night', LO(0.5, 'idle', 1, mood='sad')),
   [on("family", scene=tree(fam("leona", "alvin", "david", "walter", "craig", "meegan", leona={"focus": 1}, alvin={"tag": "CLOSE", "tagAt": 3.0}, david={"tag": "CLOSE", "tagAt": 3.4}, walter={"tag": "CLOSE", "tagAt": 3.6}, craig={"dim": 1}, meegan={"dim": 1}), []))]),
 B("And at some point in those years, after Harry was gone, she got a dog.",
   suite('day', LO(0.4, 'idle', 1, mood='happy'), dog=DOG(0.6, 'walk', s=0.85, walk=[0.8, 0.6], walkDur=3))),
 B("A small white Maltese. Her name was Trouble. She went on to appear in advertisements for the Helmsley hotels, the way her owner once had.",
   suite('day', dog=DOG(0.5, 'sit', s=1.5, y=0.98)), [on("Trouble", card=NAME("Trouble", "a white Maltese")), on("advertisements", scene=hotel("HELMSLEY", 'tower', 'day', dog=DOG(0.5, 'sit', s=1.0, y=0.98)))]),
 B("There's a news photograph from the thirty-first of January, 2003, taken at the Park Lane Hotel. Leona Helmsley, eighty-two years old, and Trouble.",
   photo("parklanefoyer", "The Park Lane Hotel, foyer", suite('day', LO(0.42, 'idle', 1, mood='happy'), dog=DOG(0.58, 'sit', s=0.8, facing=-1))),
   [on("Leona", scene=suite('day', LO(0.42, 'hold', 1, mood='happy'), dog=DOG(0.58, 'sit', s=0.8, facing=-1))), on("eighty", card=BIG("AGED 82"))], date="2003"),
 B("The queen of the tiara ads, and the one companion she had left.",
   suite('night', LO(0.45, 'idle', 1, mood='happy'), dog=DOG(0.6, 'lie', s=0.85, facing=-1))),
 B("Two years later, she signed the will.",
   will([WILL_OPEN], head=True, at=0.6, rate=3.0, sign={"name": "Leona M. Helmsley", "date": "July 15, 2005", "at": 1.2}), [on("will", sfx="riser")]),
]})

# ======================================================================= 8
ch.append({"title": "The Will", "years": "15 July 2005", "mood": "clock", "beats": [
 B("Let's read it. Not all of it. But the parts that matter.",
   will([WILL_OPEN], head=True, at=99), date="15 JULY 2005"),
 B("It was signed on the fifteenth of July, 2005, at 36 Central Park South. That's the address of the Park Lane Hotel, one of her own.",
   card("15 JULY 2005", "36 CENTRAL PARK SOUTH", "the Park Lane Hotel", 170),
   [on("Park", scene=photo("parklane2", "Central Park South, Manhattan", hotel("PARK LANE", 'tower', 'dusk'), move='left'))]),
 B("Her lawyer, Sandor Frankel, oversaw the signing. Three witnesses put their names underneath.",
   suite('day', A('lawyer', 0.3, 'point', 1), LO(0.52, 'hold', 1, prop='paper'), A('trustee', 0.74, 'idle', -1), A('newyorker80w', 0.88, 'idle', -1, spec={"coat": "#3a3a44"})),
   [on("Frankel", card=NAME("Sandor Frankel", "her lawyer")), on("Three", scene=will(["[...]"], sign={"name": "Leona M. Helmsley", "date": "July 15, 2005", "at": 0.4}, at=99))]),
 B("Article One begins where you'd expect a careful old woman to begin. With her burial.",
   will([WILL_OPEN, "[...]"], head=True, hl=[0], at=0.2, rate=6.0), [on("burial", scene=cemetery('dusk', glow=True, s=0.7))]),
 B("She wanted to be laid to rest beside Harry, and beside her son Jay, in the family mausoleum at Sleepy Hollow Cemetery, north of the city.",
   photo("mausoleum", "The Helmsley mausoleum, Sleepy Hollow Cemetery", cemetery('day', glow=True), move='up'),
   [on("Sleepy", card=NAME("Sleepy Hollow Cemetery", "Westchester County, New York"))]),
 B("It's a big stone building, about thirteen hundred square feet, with stained-glass windows that show the skyline of Manhattan. It had cost one point four million dollars.",
   cemetery('day', s=0.9, glow=True), [on("stained", scene=S('dusk', [{"type": "mausoleum", "x": 0.5, "y": 1.45, "s": 1.9, "glow": True, "depth": 0.5}])),
                                       on("cost", card=BIG("$1,400,000"))]),
 B("For its upkeep, she set aside three million dollars. And she was specific. The mausoleum, the will says, is to be \"acid washed or steam cleaned at least once a year.\"",
   ledger("THE MAUSOLEUM", [R("Upkeep, in trust", "for the tomb", 3000000, 0.3, hl=True)]),
   [on("specific", scene=will(["[...]", WILL_TOMB, "[...]"], hl=[1], at=3.6, rate=2.4, stamp="ONCE A YEAR", stampAt=7.4, stampOn=1))]),
 B("Next, her brother, Alvin Rosenthal.",
   tree(fam("leona", "alvin"), [], focus="alvin", focusAt=0.3)),
 B("Five million dollars outright, and ten million more in a trust that would pay him five percent a year for the rest of his life. Fifteen million in all.",
   ledger("ALVIN ROSENTHAL", [R("Outright", "", 5000000, 0.2), R("In trust", "pays 5% a year, for life", 10000000, 1.6), R("In all", "", 15000000, 5.0, hl=True)])),
 B("And one more thing for Alvin. The will leaves him the dog.",
   will(["[...]", WILL_DOG_ALVIN, "[...]"], hl=[1], at=1.6, rate=3.0), [on("dog", scene=suite('day', dog=DOG(0.5, 'sit', s=1.3)))]),
 B("Her chauffeur, Nicholas Celea: one hundred thousand dollars.",
   city('day', A('guard', 0.62, 'idle', -1), extra=[{"type": "car", "kind": "sedan", "x": 0.4, "y": 0.9, "s": 0.8, "depth": 0.6}]),
   [on("hundred", scene=ledger("THE CHAUFFEUR", [R("Nicholas Celea", "her chauffeur", 100000, 0.1, hl=True)]))]),
 B("Then, two of her grandsons, David and Walter, Jay's boys. Each gets five million dollars outright, and five million more in trust.",
   tree(fam("jay", "david", "walter", jay={"dim": 1}, david={"tag": "$5M + $5M", "tagAt": 3.2}, walter={"tag": "$5M + $5M", "tagAt": 3.4}), links("jay", "david", "walter"))),
 B("But the trust comes with a condition, and it's one of the most unusual clauses you'll find in any will.",
   will(["[...]", WILL_GRAVE, "[...]"], hl=[], at=99)),
 B("They get nothing from it, the will says, unless they visit their father's grave at least once every calendar year.",
   will(["[...]", WILL_GRAVE, "[...]"], hl=[1], at=1.4, rate=3.2), [on("grave", sfx="tension")]),
 B("And it doesn't trust them to say they went. There's a register kept inside the mausoleum. You come, you sign it.",
   cemetery('day', A('grandson', 0.36, 'idle', 1), A('grandson2', 0.6, 'idle', -1)),
   [on("register", scene=will(["[...]", WILL_REG, "[...]"], hl=[1], at=0.3, rate=3.4)), on("sign", scene=room('day', A('grandson', 0.5, 'hold', 1, prop='paper'), wall='#8a8478', lamp=0, papers=1, window=0.6))]),
 B("And if your name isn't in the book for a given year, the trustees can presume you didn't come.",
   {"shot": "doc", "kind": "letter", "header": "VISITORS' REGISTER", "lines": ["(a register kept in the mausoleum)", "no name this year? the trustees may presume no visit"], "hl": 1}),
 B("Think about that for a moment. Twenty-five years after Jay died, his mother was still making sure somebody visited him.",
   cemetery('dusk', LO(0.4, 'idle', 1, mood='sad'), glow=True), [on("Twenty", card=BIG("25 YEARS LATER"))]),
 B("You can read that as control. You can read it as grief. I think it's both.",
   cemetery('night', glow=True, s=0.75), pause=0.6),
 B("Then comes the line about the dog. Twelve million dollars, to the trustees of a separate trust set up the same month, for Trouble's care.",
   will(["[...]", WILL_12M, "[...]"], hl=[1], at=1.5, rate=3.4), [on("Trouble's", scene=ledger("TROUBLE", [R("Trouble's trust", "the Leona Helmsley July 2005 Trust", 12000000, 0.1, hl=True)]))]),
 B("And when Trouble died, she wanted the dog laid to rest in the mausoleum too, beside her.",
   will(["[...]", WILL_BURY, "[...]"], hl=[1], at=0.3, rate=3.0)),
 B("And then, near the end of Article One, the sentence.",
   will(["[...]", WILL_OUT], hl=[], at=99), [on("sentence", sfx="braam")]),
 B("\"I have not made any provisions in this Will for my grandson Craig Panzirer or my granddaughter Meegan Panzirer for reasons which are known to them.\"",
   will(["[...]", WILL_OUT], hl=[1], at=0.2, rate=2.45, stamp="NOTHING", stampAt=11.5, stampOn=1)),
 B("That's it. No explanation. No story. Just: they know.",
   tree(fam("craig", "meegan", craig={"x": 0.35, "y": 0.45, "stamp": "NOTHING", "stampAt": 0.4}, meegan={"x": 0.65, "y": 0.45, "stamp": "NOTHING", "stampAt": 0.7}), [])),
 B("Lawyers will tell you there's a cold kind of wisdom in writing it that way.",
   room('day', A('lawyer', 0.5, 'think', 1), wall='#2e3440', papers=5)),
 B("If you explain why you're cutting someone out, you can hand them something to fight about, even a claim that the will itself defames them.",
   room('day', A('lawyer', 0.4, 'point', 1), A('grandson_c', 0.66, 'idle', -1, mood='angry'), wall='#2e3440', papers=5)),
 B("Say nothing, and there's nothing to answer. \"For reasons which are known to them.\" It closes the door without saying what's behind it.",
   quote("for reasons which are known to them.", "the will of Leona Helmsley", "15 July 2005", hl="known to them")),
 B("And everything else? All of it, the billions, goes to one place. The Leona M. and Harry B. Helmsley Charitable Trust.",
   ledger("EVERYTHING ELSE", [R("The residue", "the Leona M. and Harry B. Helmsley Charitable Trust", None, 0.6, word="Billions")]),
   [on("Charitable", card=NAME("The Helmsley Charitable Trust", "the rest of the estate"))]),
 B("That last line is where the real story is.",
   will([WILL_OPEN], head=True, at=99), [on("real", sfx="riser")]),
]})

# ======================================================================= 9
ch.append({"title": "August 2007", "years": "2007", "mood": "tension", "beats": [
 B("Leona Helmsley died on the twentieth of August, 2007, at Dunnellen Hall, the house in Greenwich. Heart failure. She was eighty-seven.",
   mansion('night'), [on("twentieth", scene=card("20 AUGUST 2007", "GREENWICH, CONNECTICUT", "Leona Helmsley dies, aged 87", 170))], date="20 AUGUST 2007"),
 B("Eight days later, the will was made public in Manhattan Surrogate's Court. And the country found the dog.",
   photo("surrogate", "Surrogate's Court, Manhattan", city('day', esb=0.7), move='up'), [on("dog", scene=suite('day', dog=DOG(0.5, 'sit', s=1.4)), sfx="braam")]),
 B("You can imagine the coverage. Twelve million to a dog, nothing to two grandchildren.",
   newsroom('day', A('newyorker80', 0.3, 'point', 1, mood='happy'), A('newyorker80w', 0.55, 'hold', 1, mood='shock'), A('newyorker80', 0.8, 'hold', -1, spec={"hair": "#8a8478"}))),
 T([("ANCHOR", "And tonight, the richest dog in New York.", "happy"), ("ANCHOR2", "Twelve million dollars. I'm in the wrong line of work.", "smug")],
   S('night', [{"type": "tv", "depth": 0.4}])),
 B("For a woman whose public reputation was already \"Queen of Mean,\" it was almost too perfect.",
   quote("Queen of Mean", "", "", bg='black', size=96)),
 B("The American Bar Association's own journal joked about whether the dog had exercised undue influence.",
   room('day', A('lawyer', 0.4, 'hold', 1, mood='happy'), A('lawyer', 0.66, 'shrug', -1, mood='happy', spec={"hair": "#2a2420", "glasses": 0}), wall='#2e3440', papers=4),
   [on("influence", card=BIG("UNDUE INFLUENCE?"))]),
 B("And then it stopped being funny.",
   suite('night', dog=DOG(0.5, 'lie', s=1.2)), pause=0.6),
 B("Trouble started getting threats. Death threats, kidnapping threats. One of the executors later estimated there had been twenty or thirty.",
   suite('night', A('guard', 0.7, 'idle', -1, mood='grim'), dog=DOG(0.4, 'sit', s=1.0)), [on("twenty", card=BIG("20 – 30 THREATS"))]),
 B("People were angry at a seven-pound dog because of what was written in a document she couldn't read.",
   suite('day', dog=DOG(0.5, 'sit', s=1.6, y=1.0, tilt=0.2))),
 B("Her brother, Alvin, was eighty. The papers reported that he wasn't interested in looking after her.",
   room('day', A('trustee', 0.5, 'shrug', 1, spec={"hair": "#d8d0c0", "glasses": 1}), wall='#4a4a40', papers=1), [on("Alvin", card=NAME("Alvin Rosenthal", "her brother, 80"))]),
 B("And the cemetery had news of its own: state law does not allow animal remains to be buried among people.",
   cemetery('day', A('newyorker80', 0.3, 'hold', 1, spec={"coat": "#2a2a2a"}))),
 T([("CEM", "State law. No animals buried among people.", "grim"), ("CEM2", "Not even that one?", "shock"), ("CEM", "Not even that one.", "grim")],
   cemetery('day')),
 B("Trouble could not go into the mausoleum. Not ever.",
   will(["[...]", WILL_BURY, "[...]"], hl=[], at=99, stamp="NOT ALLOWED", stampAt=1.2, stampOn=1)),
 B("So Trouble left New York. She was flown to Florida on a private jet, to the Helmsley Sandcastle Hotel in Sarasota,",
   jet('day', 'clouds'), [on("Sandcastle", scene=hotel("HELMSLEY SANDCASTLE", 'beach', 'day'))]),
 T([("STEWARD", "One passenger today. Seven pounds. Window seat.", "smug")], jet('day', 'sea')),
 B("where the general manager, a man named Carl Lekic, became her guardian.",
   hotel("HELMSLEY SANDCASTLE", 'beach', 'day', A('hotel_manager', 0.35, 'idle', 1, mood='happy'), dog=DOG(0.55, 'walk', s=0.8, walk=[0.8, 0.55], walkDur=3, facing=-1)),
   [on("Lekic", card=NAME("Carl Lekic", "general manager · Trouble's guardian"))]),
]})

# ======================================================================= 10
ch.append({"title": "The Settlement", "years": "2008–2010", "mood": "uneasy", "beats": [
 B("Meanwhile, the two grandchildren who'd been left out, Craig and Meegan, were preparing a challenge.",
   room('day', A('grandson_c', 0.36, 'point', 1, mood='angry'), A('granddaughter', 0.6, 'idle', -1, mood='grim'), A('lawyer', 0.82, 'hold', -1), wall='#3a3a44', papers=5), date="2008"),
 B("Their argument, as it was reported, was that their grandmother had not been of sound mind when she signed.",
   card("SOUND MIND?", "THE CHALLENGE", "the grandchildren's argument, as reported", 170)),
 B("That kind of fight can go on for years. This one didn't.",
   court('gallery'), pause=0.3),
 B("In the spring of 2008, a Manhattan surrogate judge, Renee Roth, approved a settlement. The New York Attorney General's office, which watches over charities, signed off on it too.",
   court('bench', A('judge_w', 0.5, 'idle', 1, h=0.5, y=0.62), A('lawyer', 0.25, 'hold', 1, h=0.5, y=0.9), A('lawyer', 0.78, 'idle', -1, h=0.5, y=0.9, spec={"hair": "#2a2420", "glasses": 0})),
   [on("Roth", card=NAME("Renee Roth", "Surrogate, Manhattan")), on("Attorney", scene=room('day', A('prosecutor88', 0.5, 'hold', 1, prop='paper'), wall='#2e3440', papers=4))]),
 B("And here's how the numbers moved.",
   ledger("THE SETTLEMENT, 2008", [R("Trouble's trust", "", 12000000, 0.2)])),
 B("Trouble's trust went from twelve million dollars down to two million.",
   ledger("THE SETTLEMENT, 2008", [R("Trouble's trust", "", 12000000, 0.0, now=2000000, nowAt=2.4, hl=True)])),
 B("Of the ten million taken away, six million went to Craig and Meegan, the grandchildren the will said should get nothing. Four million to Craig, two million to Meegan.",
   ledger("THE SETTLEMENT, 2008", [R("Trouble's trust", "", 12000000, 0.0, now=2000000, nowAt=0.0), R("Craig", "the will: nothing", 0, 4.0, now=4000000, nowAt=9.0, hl=True), R("Meegan", "the will: nothing", 0, 4.4, now=2000000, nowAt=10.6, hl=True)])),
 B("The other four million went to the charitable trust.",
   ledger("THE SETTLEMENT, 2008", [R("Trouble's trust", "", 12000000, 0.0, now=2000000, nowAt=0.0), R("Craig", "", 0, 0.0, now=4000000, nowAt=0.0), R("Meegan", "", 0, 0.0, now=2000000, nowAt=0.0), R("The charitable trust", "", 4000000, 0.6, hl=True)])),
 B("Now, how do you decide what a dog needs? Somebody actually had to work it out, and they did.",
   beach('day', A('hotel_manager', 0.4, 'think', 1), dog=DOG(0.6, 'sit', s=0.8, facing=-1))),
 B("Carl Lekic, the guardian, filed a sworn statement with a budget.",
   room('day', A('hotel_manager', 0.5, 'hold', 1, prop='paper'), wall='#6a7a80', papers=3, window=0.6)),
 T([("LEKIC", "Grooming. Food. The vet. And a guard.", "grim"), ("CLERK", "A guard. For the dog.", "shock")],
   room('day', wall='#6a7a80', window=0.6)),
 B("Grooming: eight thousand dollars a year. Food: twelve hundred. His own fee as guardian: sixty thousand. Medical care: anywhere from two and a half thousand to eighteen thousand, depending on the year.",
   ledger("TROUBLE'S BUDGET, A YEAR", [R("Grooming", "", 8000, 0.2), R("Food", "", 1200, 2.6), R("Guardian's fee", "Carl Lekic", 60000, 4.6), R("Medical care", "$2,500 to $18,000", 18000, 8.0)]),
   [on("Grooming", scene=S('day', [{"type": "room", "flag": None, "window": 0.6, "night": False, "depth": 0.3, "seed": sd(), "wall": '#8aa0b0'}, actors(A('groomer', 0.4, 'hold', 1, mood='happy')), DOG(0.62, 'stand', s=0.9, facing=-1)]))]),
 B("And the biggest single line? Security. A hundred thousand dollars a year. A full-time guard, for a dog, because of the threats.",
   ledger("TROUBLE'S BUDGET, A YEAR", [R("Grooming", "", 8000, 0.0), R("Food", "", 1200, 0.0), R("Guardian's fee", "", 60000, 0.0), R("Medical care", "up to", 18000, 0.0), R("Security", "a full-time guard", 100000, 1.4, hl=True)]),
   [on("guard", scene=beach('day', A('guard', 0.62, 'cross', -1, mood='grim'), dog=DOG(0.4, 'walk', s=0.8, walk=[0.2, 0.4], walkDur=3)))]),
 B("Two million dollars, Lekic said, would be enough. And it was.",
   beach('dusk', A('hotel_manager', 0.55, 'idle', -1, mood='happy'), dog=DOG(0.38, 'lie', s=0.8))),
 B("Trouble lived out her days in Sarasota. She died in December 2010, at twelve, blind and frail by then.",
   photo("lido", "Lido Beach, Sarasota", beach('dusk', dog=DOG(0.5, 'lie', s=0.9, old=True))), [on("December", scene=beach('night', dog=DOG(0.5, 'lie', s=1.1, old=True)))], date="2010"),
 B("Nobody announced it for six months. She was cremated, and her remains, a spokeswoman said, were being \"privately retained.\"",
   quote("privately retained", "a spokeswoman, 2011", "on Trouble's remains", bg='black')),
 B("Whatever was left of her two million went back to the charitable trust.",
   ledger("TROUBLE'S TRUST", [R("What was left", "returned to the charitable trust", None, 0.3, word="Returned")])),
 B("The joke ended there. The story didn't.",
   beach('night'), pause=0.8),
]})

# ======================================================================= 11
ch.append({"title": "The Billions and the Dogs", "years": "2003–2011", "mood": "tension", "beats": [
 B("Remember the separate document I mentioned at the start?",
   room('night', LO(0.5, 'hold', 1), papers=2, wall='#2a2a30')),
 B("Before she died, Leona had written down what she wanted the charitable trust to do with her fortune, a fortune that was estimated, in those first years, at somewhere between five and eight billion dollars.",
   room('night', LO(0.45, 'hold', 1, mood='grim'), dog=DOG(0.68, 'sit', s=0.7, facing=-1), papers=3, wall='#2a2a30'),
   [on("estimated", scene=card("$5–8 BILLION", "THE FORTUNE", "as estimated, 2008", 170))]),
 B("The first version, signed in 2003, named two purposes: the care of dogs, and medical care for poor people.",
   {"shot": "doc", "kind": "letter", "header": "MISSION STATEMENT · 2003", "lines": ["1. the care of dogs", "2. medical care for poor people", "(summarised, as reported)"], "hl": 0}, date="2003"),
 B("Then, on the first of March, 2004, she signed a new version. It revoked the old one. And this time, the people were gone.",
   card("1 MARCH 2004", "A NEW MISSION STATEMENT", "the 2003 version revoked", 170),
   [on("people", scene={"shot": "doc", "kind": "letter", "header": "MISSION STATEMENT · 2003", "lines": ["1. the care of dogs", "2. medical care for poor people  —  REVOKED", "(summarised, as reported)"], "hl": 1})], date="2004"),
 B("The new mission statement said the trust should make grants for \"purposes related to the provision of care for dogs.\"",
   quote("purposes related to the provision of care for dogs", "the mission statement", "1 March 2004", hl="care for dogs", bg='paper')),
 B("And then, after that, for \"such other charitable activities as the Trustees shall determine.\"",
   quote("such other charitable activities as the Trustees shall determine", "the mission statement", "1 March 2004", hl="the Trustees shall determine", bg='paper')),
 B("Read those two lines again, because the next fifteen years of this story turn on the word \"and.\"",
   card("DOGS", "AND", "whatever the trustees decide", 190), [on("and", sfx="braam")]),
 B("The trustees, by the way, were her brother, two of her grandsons, her lawyer, and a friend. The same people named in the will.",
   room('day', A('trustee', 0.18, 'idle', 1, spec={"hair": "#d8d0c0", "glasses": 1}), A('grandson', 0.36, 'idle', 1), A('grandson2', 0.54, 'idle', -1), A('lawyer', 0.72, 'idle', -1), A('trustee', 0.88, 'idle', -1), wall='#2e3440', papers=6)),
 B("They asked the court to say exactly how much freedom they had.",
   court('gallery', A('lawyer', 0.5, 'point', 1, h=0.4, y=0.6))),
 B("In February 2009, the judge, Surrogate Troy Webber, gave them a clear answer.",
   court('bench', A('judge_w', 0.5, 'idle', 1, h=0.5, y=0.62, spec={"hair": "#2a1c14", "skin": "#8a5a3a"})), [on("Webber", card=NAME("Troy Webber", "Surrogate, Manhattan, 2009"))], date="2009"),
 B("The way the trust documents were written, the trustees could use the money \"for such charitable purposes and in such amounts as they may, in their sole discretion, determine.\"",
   quote("for such charitable purposes and in such amounts as they may, in their sole discretion, determine", "the trust documents", "as the court read them, February 2009", hl="sole discretion", size=62)),
 B("Sole discretion. Not bound by the mission statement. Not bound to the dogs.",
   card("SOLE", "DISCRETION", "not bound by the mission statement", 190)),
 B("That year, the trust made its first round of grants. A hundred and thirty-six million dollars. Of that, about one million went to dog-related causes.",
   ledger("FIRST GRANTS, 2009", [R("All grants", "", 136000000, 2.6), R("Dog-related causes", "about", 1000000, 6.8, hl=True)])),
 B("The animal welfare groups were furious. The Humane Society, the ASPCA, and another foundation called Maddie's Fund went to court.",
   court('bench', A('activist', 0.3, 'point', 1, mood='angry', h=0.5, y=0.88), A('lawyer', 0.55, 'hold', 1, h=0.5, y=0.88, spec={"hair": "#6a4a2a", "glasses": 0}), A('activist', 0.75, 'cross', -1, mood='angry', h=0.5, y=0.88, spec={"female": 0, "hairStyle": "short"}))),
 T([("ACT", "She told you what she wanted. In writing.", "angry"), ("TRUSTEE", "The court says it's our call.", "grim")],
   court('gallery')),
 B("Their point was simple: she told you what she wanted, in writing, and you're not doing it. If Leona Helmsley's last wishes can be ignored, they argued, anyone's can be.",
   S('day', [{"type": "room", "flag": None, "window": 0.6, "night": False, "depth": 0.3, "seed": sd(), "wall": '#7a8a70'}, actors(A('activist', 0.5, 'hold', 1, mood='grim'))], ),
   [on("ignored", scene=quote("If her last wishes can be ignored, anyone's can be.", "the animal welfare groups' argument, paraphrased", "2010–2011", plain=1, bg='paper'))]),
 B("In May 2011, a judge ruled that the animal groups didn't even have the legal standing to bring the case.",
   court('bench', A('judge_m', 0.5, 'idle', 1, h=0.5, y=0.62)), [on("standing", card=BIG("NO STANDING"))], date="MAY 2011"),
 B("By their count, the trust had given away about four hundred and fifty million dollars at that point. The part that had gone to dogs, they said, was a hundred thousand.",
   ledger("BY THE ANIMAL GROUPS' COUNT, 2011", [R("Given away", "", 450000000, 1.4), R("To dogs", "", 100000, 6.0, hl=True)])),
]})

# ======================================================================= 12
ch.append({"title": "Where the Money Went", "years": "2008–today", "mood": "hope", "beats": [
 B("So where did it go?",
   card("$4.5 BILLION", "WHERE DID IT GO?", "", 170)),
 B("Today, the Helmsley Charitable Trust is one of the larger private foundations in the United States. It has committed something like four and a half billion dollars since 2008.",
   city('day', esb=0.55), [on("four", scene=ledger("THE HELMSLEY CHARITABLE TRUST", [R("Committed since 2008", "approximately", 4500000000, 0.3, hl=True)]))]),
 B("More than a billion of that has gone to research and care for type 1 diabetes. It is described as the biggest private funder in that field in the world.",
   lab(A('scientist', 0.3, 'dig', 1), A('scientist', 0.62, 'hold', -1, spec={"female": 1, "hairStyle": "flowing", "hair": "#2a1c14"})),
   [on("type", scene=photo("t1d", "Living with type 1 diabetes: an insulin pump and sensor", lab(A('scientist', 0.5, 'think', 1)))), on("biggest", card=BIG("$1 BILLION+"))]),
 B("It funds research into Crohn's disease. It pays for equipment in small rural hospitals across the American Midwest, places that would otherwise go without.",
   lab(A('scientist', 0.45, 'hold', 1)), [on("rural", scene=clinic(A('nurse_today', 0.3, 'wave', 1, mood='happy'))), on("without", scene=clinic(A('nurse_today', 0.3, 'idle', 1), A('scientist', 0.42, 'point', -1)))]),
 B("It funds programs for children in sub-Saharan Africa, and health care in New York City.",
   S('day', [HILLS(0.62, 2), {"type": "land", "kind": "sand", "y": 0.78, "depth": 0.6}, actors(A('nurse_today', 0.4, 'hold', 1, spec={"skin": "#7a4a2a"}), A('newyorker80w', 0.6, 'idle', -1, h=0.4, spec={"skin": "#6a3a1a"}))]),
   [on("New", scene=city('day', A('nurse_today', 0.45, 'idle', 1), esb=0.6))]),
 B("A great many people, most of whom never heard her name, have been helped by that money.",
   clinic(A('nurse_today', 0.25, 'idle', 1, mood='happy'), A('newyorker80', 0.4, 'idle', -1, mood='happy'))),
 B("And very little of it went to dogs.",
   suite('night', dog=DOG(0.5, 'lie', s=1.1, old=True)), pause=0.8),
]})

# ======================================================================= 13
ch.append({"title": "The Last Word", "years": "", "mood": "grief", "beats": [
 B("So let me ask you what I said I would.",
   will([WILL_OPEN], head=True, at=99)),
 B("Leona Helmsley was not a nice woman, by most of the evidence. She cheated on her taxes. She sued her dead son's estate. She cut two of her grandchildren out of her will with a single cold sentence.",
   photo("leona", "Leona Helmsley", suite('day', LQ(0.5, 'idle', 1, mood='smug')), move='out'),
   [on("taxes", scene=court('bench', LE(0.5, 'idle', 1, mood='grim', h=0.5, y=0.86))), on("sued", scene=court('bench', LE(0.4, 'point', 1, mood='angry', h=0.5, y=0.84))),
    on("cut", scene=will(["[...]", WILL_OUT], hl=[], at=99))]),
 B("But it was her money. She earned a good part of it herself. And she wrote down, more than once, what she wanted done with it.",
   city('dusk', LE(0.5, 'hips', 1, mood='smug'), esb=0.35), [on("wrote", scene=room('night', LO(0.5, 'hold', 1), papers=2, wall='#2a2a30'))]),
 B("The people she trusted with it did something else. Something, you could easily argue, that has done far more good.",
   room('day', A('trustee', 0.3, 'idle', 1), A('grandson', 0.5, 'idle', 1), A('lawyer', 0.7, 'idle', -1), wall='#2e3440', papers=6), [on("good", scene=clinic(A('nurse_today', 0.3, 'wave', 1, mood='happy')))]),
 B("Did they keep faith with her, or did they betray her?",
   quote("Did they keep faith with her, or did they betray her?", "", "", plain=1, bg='black'), [on("betray", sfx="braam")]),
 B("Before you answer, here are three things this will can teach anyone who's writing their own.",
   room('night', wall='#3a3028', papers=2)),
 B("I'm not a lawyer, and this isn't legal advice, but these are the lessons that come up again and again when lawyers talk about this case.",
   card("NOT LEGAL ADVICE", "THREE LESSONS", "from one will", 150)),
 B("One. What you write outside the legal documents may not count.",
   card("1", "WRITE IT WHERE IT COUNTS", "", 220)),
 B("Leona's wishes about the dogs were in a separate mission statement, and the trust itself gave her trustees the final say.",
   quote("purposes related to the provision of care for dogs", "the mission statement", "not the document that controlled the money", hl="dogs", bg='paper')),
 B("If something matters to you, make sure it's in the documents that actually control the money, in plain words, with nothing left to discretion.",
   room('day', A('lawyer', 0.4, 'point', 1), A('newyorker80w', 0.64, 'hold', -1, spec={"hair": "#a8a4a0"}), wall='#2e3440', papers=4)),
 B("Two. Choose your trustees as carefully as you choose your heirs.",
   card("2", "CHOOSE YOUR TRUSTEES", "as carefully as your heirs", 220)),
 B("The people who run your estate will interpret every line you leave behind. Leona chose her family and her lawyer. They used the freedom she gave them.",
   room('day', A('trustee', 0.2, 'idle', 1), A('grandson', 0.38, 'idle', 1), A('grandson2', 0.56, 'idle', -1), A('lawyer', 0.74, 'hold', -1), wall='#2e3440', papers=6),
   [on("freedom", scene=card("SOLE", "DISCRETION", "the freedom she gave them", 190))]),
 B("Three. If you're leaving someone out, the way you say it matters.",
   card("3", "HOW YOU SAY IT MATTERS", "", 220)),
 B("\"For reasons which are known to them\" is cold. It's also, from a legal point of view, careful.",
   quote("for reasons which are known to them.", "the will of Leona Helmsley", "15 July 2005", hl="known to them")),
 B("Whatever you decide, decide it with a lawyer in the room, not alone at a kitchen table.",
   room('night', A('newyorker80', 0.4, 'hold', 1, spec={"hair": "#a8a4a0"}), A('lawyer', 0.64, 'point', -1), wall='#4a3a30', papers=3)),
 B("And the dog? In the end, Trouble got exactly what Carl Lekic said she needed. A quiet place in the sun, someone to brush her, someone to stand guard.",
   beach('day', dog=DOG(0.5, 'sit', s=1.0)), [on("brush", scene=S('day', [{"type": "room", "flag": None, "window": 0.6, "night": False, "depth": 0.3, "seed": sd(), "wall": '#8aa0b0'}, actors(A('groomer', 0.38, 'hold', 1, mood='happy')), DOG(0.6, 'stand', s=0.9, facing=-1)])),
                                             on("guard", scene=beach('dusk', A('guard', 0.65, 'cross', -1), dog=DOG(0.42, 'lie', s=0.8)))]),
 B("Which is, if you think about it, about what most of us would want too.",
   beach('dusk', dog=DOG(0.5, 'lie', s=1.0, old=True))),
 B("The mausoleum at Sleepy Hollow is still there, with the Manhattan skyline in its glass.",
   photo("mausoleum2", "The Helmsley mausoleum, Sleepy Hollow Cemetery", cemetery('dusk', glow=True, s=0.8), move='out'),
   [on("skyline", scene=S('dusk', [{"type": "mausoleum", "x": 0.5, "y": 1.45, "s": 1.9, "glow": True, "depth": 0.5}]))]),
 B("And somewhere inside it, there's a book. A register. Where every year, two grandsons are meant to sign their names, to prove that they came to see their father.",
   room('day', wall='#8a8478', lamp=0, papers=1, window=0.6), [on("register", scene=will(["[...]", WILL_REG, "[...]"], hl=[1], at=0.2, rate=3.4)),
                                                                on("father", scene=cemetery('day', A('grandson', 0.38, 'idle', 1), A('grandson2', 0.56, 'idle', -1)))]),
 B("I'd like to know if they still do.",
   cemetery('night', glow=True, s=0.7), pause=0.8),
 B("And I'd like to know what you think. Her trustees chose medical research over dogs. Were they right? Tell me in the comments. And tell me whose will we should read next.",
   quote("Her trustees chose medical research over dogs. Were they right?", "", "", plain=1, bg='black'), [on("comments", scene=suite('day', LO(0.4, 'idle', 1), dog=DOG(0.6, 'sit', s=0.8, facing=-1)))]),
 B("This has been The Last Word.",
   will([WILL_OPEN], head=True, at=99, sign={"name": "Leona M. Helmsley", "date": "July 15, 2005", "at": 0.2}), pause=1.6),
]})

SRC = [
 "Wikipedia, Leona Helmsley (born Lena Mindy Rosenthal 4 July 1920, Marbletown; Morris and Ida, from Poland; Brooklyn; Abraham Lincoln High; Lee/Mindy/Leni Roberts; Leo Panzirer 1938, son Jay; Joseph Lubin twice; sewing factory, real estate, Brown Harris Stevens, millionaire; Harry Helmsley 1968, married 8 April 1972; Helmsley Palace ads, 'where the Queen stands guard'; 23 hotels by early 1989; 'Queen of Mean'; Jay died 31 March 1982, the eviction and the $146,092 award; Dunnellen Hall 1983, $11M, the dance floor, $8M of renovations, invoices to the New York Post 1985; Giuliani 1988; Harry unfit; Elizabeth Baum; 33 counts on 30 August 1989; 4 years, 750 hours, $7.1M; prison 15 April 1992, released January 1994; Harry died 1997; Trouble; 31 January 2003 Park Lane photo; died 20 August 2007 at Dunnellen Hall, heart failure): https://en.wikipedia.org/wiki/Leona_Helmsley",
 "The will of Leona M. Helmsley, signed 15 July 2005 (text as published; the quoted clauses on screen): https://uniset.ca/misc/helmsley_will.html",
 "New York Surrogate's Court, Matter of Helmsley, February 2009 (Surrogate Troy Webber: 'sole discretion'; the 2003 and 1 March 2004 mission statements): https://www.nycourts.gov/reporter/3dseries/2009/2009_52802.htm",
 "FindLaw, Last Words from the Queen of Mean (2007: the bequests, Alvin $5M + $10M trust at 5%, David and Walter, the grave-visit condition, the register, 'for reasons which are known to them'): https://supreme.findlaw.com/legal-commentary/last-words-from-the-queen-of-mean.html",
 "FindLaw, Going to the Dogs (2008: Judge Renee Roth, $12M to $2M; $6M to Craig and Meegan; $4M to the charitable trust; Lekic's budget): https://supreme.findlaw.com/legal-commentary/going-to-the-dogs-leona-helmsleys-dog-trouble-has-her-trust-slashed-but-the-rest-of-the-nations-dogs-may-be-sitting-pretty.html",
 "The Irish Times, obituary (the $4 sales tax and 'That's how the rich get richer'): https://www.irishtimes.com/news/billionaire-hotelier-who-thought-ofherself-as-an-empress-1.958460",
 "CBS News, Helmsley's dog getting death threats (20 to 30 threats; the private jet to Florida; Carl Lekic, Sarasota; the cemetery law): https://www.cbsnews.com/news/helmsleys-dog-getting-death-threats-26-11-2007/",
 "Fox News, Leona Helmsley's brother won't take care of the dog (Alvin, 80): https://www.foxnews.com/story/leona-helmsleys-brother-wont-follow-her-wishes-to-take-care-of-beloved-dog",
 "CBS News, Leona Helmsley's dog loses $10 million (the 2008 settlement): https://www.cbsnews.com/news/leona-helmsleys-dog-loses-10-million",
 "ABA Journal, Helmsley will: dog gets $12 million (the undue influence joke): https://abajournal.com/news/article/helmsley_will_dog_gets_12_million",
 "Seattle Times / AP, 30 August 2007 (the will made public on 28 August; the mausoleum, its stained glass and $3M upkeep, the chauffeur's $100,000): https://archive.seattletimes.com/archive/20070830/dog30/helmsley-wills-her-dog-12-million",
 "NPR, Trouble has died (December 2010, age 12, cremated, remains 'privately retained', the money back to the trust): https://www.npr.org/sections/thetwo-way/2011/06/09/137077110/trouble-has-died-leona-helmsleys-pampered-pooch-inherited-millions",
 "Chronicle of Philanthropy, first round of grants from the Helmsley fund ($136M, about $1M for dogs): https://www.philanthropy.com/news/first-round-of-grants-from-helmsley-fund-signals-focus-on-people-not-animals/",
 "AP via News Tribune, May 2011: judge nixes dog groups' bid (no standing; $450M given, $100,000 to dogs): https://www.newstribune.com/news/2011/may/08/judge-nixes-dog-groups-bid-helmsley-case/",
 "NPR, August 2009: dog charities sue (the Humane Society, the ASPCA, Maddie's Fund): https://www.npr.org/sections/thetwo-way/2009/08/dog_charities_sue_for_greater.html",
 "History.com, 12 December: the Queen of Mean is sentenced: https://www.history.com/this-day-in-history/December-12/the-queen-of-mean-is-sentenced-to-the-slammer",
 "EBSCO Research Starters, Helmsley enters prison for tax evasion (15 April 1992; about 21 months served): https://www.ebsco.com/research-starters/law/hotel-tycoon-leona-helmsley-enters-prison-tax-evasion",
 "philanthropy.org and the Helmsley Charitable Trust's grants (about $4.5 billion committed since 2008; over $1 billion to type 1 diabetes; rural healthcare; Crohn's): https://philanthropy.org/?p=20369",
]

story = {
 "id": "lw-helmsley", "brand": "lastword", "balls": {}, "narrator": "am_michael", "narratorSpeed": 0.97, "narratorRef": "tts/ref-lw-ryan.wav", "film": True, "era": "1994", "musicEra": "modern",
 "title": "She Left $12 Million to Her Dog. Then the Real Fight Began.",
 "hook": "In 2005 Leona Helmsley signed a will that left $12 million to her dog, Trouble, and nothing to two of her grandchildren. The dog got the headlines. The billions went somewhere else.",
 "about": "We read the will of Leona Helmsley, the hotel queen of New York, line by line: the mausoleum to be acid washed once a year, the grandsons who must visit their father's grave and sign a register, the $12 million for her Maltese, Trouble, and the two grandchildren cut out 'for reasons which are known to them'. Then we follow the money: the threats against the dog, the 2008 settlement, the budget for a guard, the mission statement about dogs, the court ruling that gave the trustees 'sole discretion', and where billions of dollars actually went.",
 "talkNote": "Dialogue scenes are dramatized from the record; Leona Helmsley's and Elizabeth Baum's lines are their reported words, other lines belong to unnamed roles. Will text on screen is quoted from the published will; '[...]' marks omitted text.",
 "question": "Her trustees chose medical research over dogs. Did they keep faith with her, or betray her?",
 "keySources": [SRC[0], SRC[2]],
 "tags": ["leona helmsley", "leona helmsley will", "trouble the dog", "12 million dog", "richest dog", "queen of mean", "helmsley charitable trust", "famous wills", "last will and testament", "inheritance", "estate planning", "disinherited grandchildren", "will contest", "true story", "the last word"],
 "places": {},
 "intro": {"mood": "uneasy", "beats": intro}, "chapters": ch,
 "outro": {"text": "Every will is the last word. Not every will gets to keep it.",
           "question": "Her trustees chose medical research over dogs. Were they right?", "next": "NEXT WILL"},
 "cast": {
  "REP1": {"preset": "newyorker80", "name": "A news editor"}, "REP2": {"preset": "newyorker80w", "name": "A reporter"},
  "CLERK1": {"preset": "hotel_manager", "name": "A hotel clerk"}, "CLERK2": {"preset": "housekeeper", "name": "A housekeeper", "spec": {"hair": "#2a1c14"}},
  "BUILDER": {"preset": "contractor", "name": "A contractor"}, "BUILDER2": {"preset": "contractor", "name": "His bookkeeper", "spec": {"hair": "#6a4a2a", "glasses": 1}},
  "EDITOR": {"preset": "newyorker80", "name": "A tabloid editor", "spec": {"hair": "#8a8478"}}, "REPORTER": {"preset": "newyorker80w", "name": "A reporter", "spec": {"hair": "#2a1c14"}},
  "JEWELLER": {"preset": "jeweller", "name": "A jeweller"}, "LEONA": {"preset": "leona", "name": "Leona Helmsley"},
  "PROS": {"preset": "prosecutor88", "name": "A prosecutor"}, "BAUM": {"preset": "housekeeper", "name": "Elizabeth Baum, former housekeeper"},
  "FOREMAN": {"preset": "newyorker80", "name": "The jury foreman", "spec": {"hair": "#5a5650", "glasses": 1}},
  "ANCHOR": {"preset": "newyorker80w", "name": "A TV anchor", "spec": {"coat": "#2a3a6a"}}, "ANCHOR2": {"preset": "newyorker80", "name": "Her co-anchor", "spec": {"coat": "#2a2a30"}},
  "CEM": {"preset": "newyorker80", "name": "A cemetery official", "spec": {"coat": "#2a2a2a", "hair": "#a8a4a0"}}, "CEM2": {"preset": "newyorker80", "name": "His assistant", "spec": {"coat": "#3a3a3a"}},
  "STEWARD": {"preset": "hotel_manager", "name": "A flight attendant", "spec": {"coat": "#1e2a44"}}, "LEKIC": {"preset": "hotel_manager", "name": "Carl Lekic, Trouble's guardian"},
  "CLERK": {"preset": "lawyer", "name": "A court clerk", "spec": {"glasses": 0}}, "ACT": {"preset": "activist", "name": "An animal welfare lawyer"},
  "TRUSTEE": {"preset": "trustee", "name": "A trustee's lawyer"}},
 "voices": {"REP1": "am_adam", "REP2": "af_sarah", "CLERK1": "am_puck", "CLERK2": "af_nicole", "BUILDER": "am_fenrir", "BUILDER2": "am_puck",
            "EDITOR": "am_adam", "REPORTER": "af_bella", "JEWELLER": "bm_lewis", "LEONA": "af_sarah", "PROS": "am_michael", "BAUM": "af_nicole",
            "FOREMAN": "am_fenrir", "ANCHOR": "af_bella", "ANCHOR2": "am_adam", "CEM": "bm_daniel", "CEM2": "am_puck", "STEWARD": "am_puck",
            "LEKIC": "am_adam", "CLERK": "bm_lewis", "ACT": "af_sarah", "TRUSTEE": "bm_daniel"},
 "photos": {
  "leona": ["File:Leona Helmsley.jpg", False], "parklane": ["File:Park Lane Hotel (48063998571).jpg", False],
  "parklane2": ["File:The Park Lane Hotel New York back 2025 jeh.jpg", False], "parklanefoyer": ["File:Helmsley Park Lane Hotel Foyer (4669446248).jpg", False],
  "helmsleybldg": ["File:The Helmsley Building at night, October 2024.jpg", False], "mausoleum": ["File:Harry Helmsley mausoleum.jpg", False],
  "mausoleum2": ["File:Harry Helmsley Mausoleum 2011.JPG", False], "surrogate": ["File:Surrogate's Court.JPG", False],
  "foley": ["File:Courthouses on Foley Square.jpg", False], "lido": ["File:Lido Beach, Sarasota, Florida.jpg", False],
  "t1d": ["File:Diabetic Type 1 adult man with insulin pump and CGM sensor.jpg", False]},
 "portraits": {"leona": "File:Leona Helmsley.jpg"},
 "sources": SRC,
}
for c in [story['intro']] + story['chapters']: c['beats'] = [b for b in c['beats'] if 'talk' not in b]
json.dump(story, open(OUT, 'w'), indent=1, ensure_ascii=False)
allb = [b for c in [story['intro']] + ch for b in c['beats']]
w = sum(len(b.get('say', '').split()) for b in allb); t = sum(1 for b in allb if 'talk' in b)
tw = sum(len(l['text'].split()) for b in allb for l in b.get('talk', []))
print('wrote', OUT, 'words', w, '+ talk', tw, 'talk beats', t, 'beats', len(allb), 'chapters', len(ch))
