"""Builds studio/doc/stories/sb-ferozepur.json (Smoke & Borders, written 8 Dec 2026) and its two "Do you know" Shorts.
Every fact is from a page opened that day (see the story's sources; only Wikipedia/Wikimedia were reachable from the run).
Run: python3 tools/storyboard/ferozepur.py"""
import json, os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'studio', 'doc', 'stories', 'sb-ferozepur.json')
_seed = [700]
def sd(): _seed[0] += 1; return _seed[0]
def A(preset, x, pose='idle', facing=1, h=0.62, y=0.95, **k): d = {"preset": preset, "x": x, "pose": pose, "facing": facing, "h": h, "y": y}; d.update(k); return d
def actors(*l, depth=0.88): return {"type": "actors", "list": list(l), "depth": depth}
def S(time, parts, weather=None, fx=None, **k):
    d = {"shot": "set", "time": time, "parts": parts}
    if weather: d["weather"] = weather
    if fx: d["fx"] = fx
    d.update(k); return d
def photo(img, cap, fb, move='in', **k): d = {"shot": "photo", "img": img, "move": move, "caption": cap, "fallback": fb}; d.update(k); return d
def card(time, place, date, size=None): d = {"shot": "card", "time": time, "place": place, "date": date}; (d.update(size=size) if size else 0); return d
def doc(kind, header, lines, sign=None, hl=None): d = {"shot": "doc", "kind": kind, "header": header, "lines": lines}; (sign and d.update(sign=sign)); (hl is not None and d.update(hl=hl)); return d
def B(say, scene, do=None, **k): d = {"say": say, "scene": scene}; (do and d.update(do=do)); d.update(k); return d
def T(lines, bg): return {"talk": [dict(zip(("who", "text", "mood"), l)) for l in lines], "bg": bg}
def on(w, **k): d = {"on": w}; d.update(k); return d
def NAME(text, sub): return {"kind": "name", "text": text, "sub": sub, "dur": 4}
def BIG(text): return {"kind": "big", "text": text, "dur": 3}
def MAP(lon, lat, scale): return {"lon": lon, "lat": lat, "scale": scale}
OFF = {"shot": "off"}
PUNJAB = MAP(74.6, 31.2, 9000)

# ---- parts
def HILLS(y=0.6, n=3): return {"type": "hills", "y": y, "n": n, "seed": sd(), "depth": 0.15}
def GRASS(y=0.74): return {"type": "land", "kind": "grass", "y": y, "depth": 0.6}
def DUST(y=0.76): return {"type": "land", "kind": "sand", "y": y, "depth": 0.6}
def RIVER(y=0.66): return {"type": "sea", "y": y, "depth": 0.35, "col": "#5a6a62"}
def TOWN(y=0.66, n=12, col='#8a7a62', night=False): return {"type": "town", "y": y, "n": n, "gap": 150, "h": 150, "col": col, "night": night, "depth": 0.3, "seed": sd()}
def TRAIN(x=0.6, roof=0, drive=None, s=0.7, y=0.82):
    d = {"type": "train", "x": x, "s": s, "y": y, "roof": roof, "depth": 0.6}
    if drive: d["drive"] = drive
    return d
def FAN(x=0.5): return {"type": "fan", "x": x, "y": 0.09, "r": 200, "depth": 0.2}

# ---- places
def office(time='day', *who, wall='#4a4a3e', lamp=1, papers=4, flag=None, fan=True):
    p = [{"type": "room", "flag": flag, "window": 0.45, "night": time == 'night', "depth": 0.3, "seed": sd(), "wall": wall}]
    if fan: p.append(FAN(0.3 + (_seed[0] % 5) * 0.1))
    p.append({"type": "table", "lamp": lamp, "candles": 0, "papers": papers, "w": 820, "depth": 0.6, "seed": sd()})
    if who: p.append(actors(*who))
    return S(time, p)
def viceroy(time='day', *who, n=0):
    p = [{"type": "room", "flag": "uk", "window": 0.3, "night": time == 'night', "depth": 0.3, "seed": sd(), "wall": "#6a5a48"}, FAN(0.5),
         {"type": "table", "lamp": 1 if time == 'night' else 0, "candles": 0, "papers": 3, "w": 1100, "depth": 0.6, "seed": sd()}]
    if who: p.append(actors(*who))
    if n: p.append({"type": "crowd", "y": 1.05, "n": n, "hats": False, "depth": 0.9})
    return S(time, p)
def bungalow(time='day', *who, night=False):
    p = [HILLS(0.5, 2), GRASS(0.72), {"type": "bungalow", "x": 0.5, "y": 0.74, "s": 0.8, "night": night or time == 'night', "depth": 0.45}]
    if who: p.append(actors(*who))
    return S(time, p)
def court(time='day', *who, wall='#5a4a3a'):
    p = [{"type": "room", "flag": None, "window": 0.2, "night": False, "depth": 0.3, "seed": sd(), "wall": wall}, FAN(0.7),
         {"type": "table", "lamp": 0, "candles": 0, "papers": 6, "w": 1200, "depth": 0.6, "seed": sd()}]
    if who: p.append(actors(*who))
    return S(time, p)
def mapdesk(draw=(0, 4), alt=None, final=False, pencil=True):
    k = sd(); z = [1.0, 1.25, 1.5, 1.15, 1.35, 1.1, 1.6][k % 7]
    d = {"type": "mapdesk", "draw": list(draw), "final": final, "pencil": pencil, "depth": 0.3, "seed": k, "tilt": [-0.03, 0.04, -0.07, 0.02, 0.06, -0.05, 0.0][k % 7],
         "zoom": z, "fx": (z - 1) * [0.2, -0.25, 0.1, -0.1, 0.3, -0.3, 0.05][k % 7], "fy": (z - 1) * [-0.3, 0.2, -0.1, 0.3, -0.2, 0.1, 0.25][k % 7]}
    if alt: d["alt"] = list(alt)
    return S('day', [d], clouds=0)
def headworks(time='day', *who, canal=True, open=0.35):
    p = [HILLS(0.5, 2), {"type": "headworks", "y": 0.6, "gates": 12, "open": open, "canal": {"x": 0.82} if canal else None, "depth": 0.45}]
    if who: p.append(actors(*who))
    return S(time, p)
def village(time='day', *who, weather=None, fx=None, farm=True):
    p = [HILLS(0.56, 2), GRASS(0.72)] + ([{"type": "farm", "x": 0.75, "y": 0.72, "s": 0.6, "depth": 0.4}] if farm else []) + ([actors(*who)] if who else [])
    return S(time, p, weather, fx)
def street(time='day', *who, n=10, crowd=0, fx=None, night=False):
    p = [TOWN(0.68, n, night=night), {"type": "land", "kind": "street", "y": 0.82, "depth": 0.6}]
    if crowd: p.append({"type": "crowd", "y": 1.02, "n": crowd, "hats": False, "depth": 0.85})
    if who: p.append(actors(*who))
    return S(time, p, fx=fx)
def rail(time='day', *who, roof=8, drive=None, fx=None):
    p = [HILLS(0.56, 2), DUST(0.74), TRAIN(0.6, roof, drive)]
    if who: p.append(actors(*who))
    return S(time, p, fx=fx)
def road(time='day', *who, n=60):
    p = [HILLS(0.56, 2), DUST(0.72), {"type": "crowd", "y": 0.9, "n": n, "hats": False, "depth": 0.7, "col": "#3a3026"}]
    if who: p.append(actors(*who))
    return S(time, p)
def camp(time='day', *who, n=9):
    p = [HILLS(0.56, 2), DUST(0.74), {"type": "camp", "y": 0.74, "n": n, "gap": 190, "x0": 0.05, "depth": 0.4}]
    if who: p.append(actors(*who))
    return S(time, p)
def river(time='day', *who, fx=None):
    p = [HILLS(0.55, 2), RIVER(0.64), GRASS(0.84)]
    if who: p.append(actors(*who))
    return S(time, p, fx=fx)
def border(time='dusk', *who, n=40):
    p = [HILLS(0.55, 2), {"type": "land", "kind": "street", "y": 0.78, "depth": 0.6},
         {"type": "fence", "y": 0.84, "x0": 0.0, "x1": 1.0, "h": 160, "depth": 0.6},
         {"type": "flagpole", "x": 0.3, "y": 0.72, "h": 380, "flag": "in", "depth": 0.5}, {"type": "flagpole", "x": 0.7, "y": 0.72, "h": 380, "flag": "pk", "depth": 0.5}]
    if n: p.append({"type": "crowd", "y": 1.04, "n": n, "hats": False, "depth": 0.9})
    if who: p.append(actors(*who))
    return S(time, p)
def graves(time='dusk', n=7):
    return S(time, [HILLS(0.6, 2), GRASS(0.76), {"type": "graves", "rows": 2, "n": n, "y": 0.82, "col": "#a8a294", "depth": 0.7}])
def fire_night(*who):
    p = [TOWN(0.66, 12, night=True), {"type": "land", "kind": "street", "y": 0.82, "depth": 0.6}, {"type": "fire", "x": 0.7, "y": 0.68, "r": 160, "depth": 0.4}]
    if who: p.append(actors(*who))
    return S('night', p, fx=["smoke"])

RAD = lambda x, pose='idle', f=1, **k: A('radcliffe47', x, pose, f, **k)
BEAU = lambda x, pose='idle', f=1, **k: A('beaumont47', x, pose, f, **k)
MB = lambda x, pose='idle', f=1, **k: A('mountbatten47', x, pose, f, **k)
NEH = lambda x, pose='idle', f=1, **k: A('nehru47', x, pose, f, **k)
JIN = lambda x, pose='idle', f=1, **k: A('jinnah47', x, pose, f, **k)

intro = [
 B("Saturday, the sixteenth of August 1947. Five o'clock in the afternoon. Delhi.",
   card("5:00 PM", "THE MAP IS HANDED OVER", "Saturday 16 August 1947", 170), [on("Delhi", sfx="tension")], date="16 AUGUST 1947"),
 B("The representatives of two brand new countries, India and Pakistan, are handed copies of a map. They are given two hours to read it.",
   viceroy('day', NEH(0.32, 'hold', 1, prop='paper'), MB(0.52, 'idle', -1), JIN(0.72, 'hold', -1, prop='paper')),
   [on("two hours", card=BIG("2 HOURS TO READ IT"))]),
 B("Both countries are already independent. The flags are already up. But nobody outside this building knows yet where one country ends and the other begins.",
   street('day', A('punjabi_hindu', 0.35, 'point', 1), A('punjabi_muslim', 0.6, 'shrug', -1), crowd=30)),
 T([("MAN1", "So which country are we in?", "worried"), ("MAN2", "Nobody knows. They haven't told us yet.")], street('day', crowd=20)),
 B("On the map, a red line runs through Punjab. And at its southern end, around a town called Ferozepur, something about that line has changed.",
   mapdesk(draw=(0.2, 5.5), final=True), [on("Ferozepur", pin="Ferozepur", scene=OFF, cam=PUNJAB, hl=["India", "Pakistan"])]),
 B("A few days earlier, one draft, it is said, had put two pieces of Ferozepur district, called Ferozepur and Zira, on Pakistan's side. The final award puts them in India.",
   mapdesk(draw=(0.1, 2.2), alt=(2.6, 5.8)), [on("Zira", card=BIG("FEROZEPUR + ZIRA"))]),
 B("Pakistan's founder, Muhammad Ali Jinnah, will call the award unjust, incomprehensible and perverse.",
   photo("jinnah", "Muhammad Ali Jinnah", viceroy('day', JIN(0.5, 'point', 1, mood='angry'))),
   [on("Jinnah", card=NAME("Muhammad Ali Jinnah", "founder of Pakistan")), on("perverse", card=BIG("\"UNJUST, INCOMPREHENSIBLE AND PERVERSE\""))]),
 B("So who moved the line? The judge who drew it burned his papers. The viceroy denied everything. But one man was in the room with the judge, the whole time.",
   office('night', RAD(0.4, 'think', 1), BEAU(0.64, 'hold', -1, prop='paper'), lamp=1), [on("burned", sfx="braam")]),
 B("His name was Christopher Beaumont. Almost nobody has heard of him. Years later, he put the blame on one man by name.",
   office('night', BEAU(0.5, 'idle', 1, mood='grim'), lamp=1, papers=2), [on("Beaumont", card=NAME("Christopher Beaumont", "private secretary to the boundary judge"))]),
 B("This is the story of the border between India and Pakistan in Punjab, told from both sides. And of one question people still argue about. Did Mountbatten move the border?",
   OFF, [on("India", hl=["India"], color="#ff9933"), on("Pakistan", hl=["Pakistan"], color="#1f8a3a"), on("Mountbatten", scene=photo("mbjinnah", "Lord Mountbatten with Jinnah, 1947", viceroy('day', MB(0.5, 'think', 1))), card=NAME("Lord Louis Mountbatten", "last Viceroy of India"), sfx="braam")],
   cam=MAP(74, 29, 2600)),
 {"do": [{"logo": 1}], "pause": 3.6},
]

ch = []
ch.append({"title": "Never East of Paris", "years": "1899–July 1947", "mood": "uneasy", "beats": [
 B("To understand the line, start with the man who drew it. Cyril Radcliffe. A London lawyer, born in Wales in 1899.",
   photo("radcliffe", "Sir Cyril Radcliffe", office('day', RAD(0.5, 'idle', 1), wall='#3a3e44'), focus=[0.5, 0.35]),
   [on("Radcliffe", card=NAME("Sir Cyril Radcliffe", "chairman, Punjab and Bengal boundary commissions"))]),
 B("In the First World War his eyesight is too poor for the trenches, so he is put in the Labour Corps. After the war, Oxford. A first class degree. A top barrister by 1935.",
   office('day', RAD(0.45, 'hold', 1, prop='paper', spec={"hair": "#3b2a1a"}), wall='#4a3a30', fan=False), [on("1935", card=BIG("KING'S COUNSEL, 1935"))]),
 B("In the Second World War he runs the Ministry of Information in London. He is brilliant, careful, and very English.",
   office('day', RAD(0.4, 'point', 1), A('clerk', 0.66, 'hold', -1, prop='paper'), wall='#3a3a40', flag='uk', fan=False)),
 B("And he has one qualification nobody else has. He has never been to India. In fact, he has never been east of Paris.",
   card("NEVER EAST", "OF PARIS", "the man chosen to split Punjab", 170), [on("Paris", card=BIG("NEVER EAST OF PARIS"))]),
 B("That is the point. He knows nobody in India. So nobody can say he is on their side.",
   office('day', RAD(0.5, 'shrug', 1), wall='#3a3e44', fan=False)),
 T([("CLERK", "Sir Cyril, have you been to India before?"), ("RAD", "Never."), ("CLERK", "Then you're perfect for the job.", "happy")], office('day', wall='#3a3e44', fan=False)),
 B("In June 1947, he is put in charge of two boundary commissions. One to split Punjab, in the west. One to split Bengal, in the east.",
   OFF, [on("Punjab", pin="Lahore", hl=["India", "Pakistan"]), on("Bengal", pin="Calcutta")], cam=MAP(81, 27, 1900), date="JUNE 1947"),
 B("He lands in India on the eighth of July 1947. He is given five weeks.",
   card("5 WEEKS", "TO DRAW A BORDER", "from 8 July 1947", 170), [on("five", card=BIG("5 WEEKS"))], date="8 JULY 1947"),
 B("He objects to the short time. But every side insists. The line must be finished before the British leave, on the fifteenth of August.",
   viceroy('day', RAD(0.4, 'point', 1), MB(0.62, 'cross', -1))),
 T([("RAD", "Five weeks is not enough."), ("MB", "Five weeks is all there is."), ("RAD", "Then the line will not be a good one.", "grim")], viceroy('day')),
 B("Five weeks, to divide a province of millions of people, villages, rivers, railways and canals that had never been divided before. How did it come to that?",
   river('day', A('sikh_farmer', 0.3, 'dig', 1, prop='shovel'), A('punjabi_muslim', 0.6, 'walk', -1, walk=[0.7, 0.5, 0, 5]))),
]})

ch.append({"title": "The Viceroy's Deadline", "years": "March–June 1947", "mood": "tension", "beats": [
 B("Saturday, the twenty second of March 1947. Palam Airport, Delhi. A new viceroy steps off the plane.",
   photo("palam", "Nehru receives Mountbatten at Palam Airport, 22 March 1947", S('day', [HILLS(0.6, 2), DUST(0.74), actors(NEH(0.4, 'idle', 1), MB(0.6, 'idle', -1))])),
   date="22 MARCH 1947"),
 B("Lord Louis Mountbatten. A member of the royal family, Prince Philip's uncle, and a naval officer since the First World War. He has been sent with a clear mandate: hand over power before June 1948.",
   S('day', [HILLS(0.6, 2), DUST(0.74), actors(MB(0.5, 'walk', 1, walk=[0.3, 0.55, 0, 4]), A('indian_sepoy', 0.78, 'hold', -1))]),
   [on("June 1948", card=BIG("DEADLINE: JUNE 1948"))]),
 B("His predecessor, Lord Wavell, had already sketched a crude border in February. Now it is Mountbatten's problem.",
   mapdesk(draw=(0.3, 3.0), pencil=False), [on("February", card=BIG("WAVELL'S SKETCH, FEB 1947"))]),
 B("Waiting for him is Jawaharlal Nehru, the leader of the Congress party. Congress wants one India. The Muslim League, led by Jinnah, wants a separate country for Muslims. Pakistan.",
   viceroy('day', NEH(0.35, 'point', 1), JIN(0.68, 'cross', -1)),
   [on("Nehru", card=NAME("Jawaharlal Nehru", "Congress leader, soon India's prime minister")), on("Pakistan", hl=["Pakistan"], color="#1f8a3a", scene=OFF, cam=MAP(72, 29, 2200))]),
 B("Mountbatten talks to both. In about ten days, Congress agrees to Pakistan, but not to the thirteen eastern districts of Punjab.",
   viceroy('day', MB(0.45, 'point', 1), NEH(0.68, 'idle', -1)), [on("thirteen", card=BIG("13 EASTERN DISTRICTS"))]),
 B("Jinnah holds out. Over six meetings, he keeps asking for whole provinces. Split Punjab and Bengal in half, he complains, and you give me a moth eaten Pakistan.",
   photo("mbjinnah", "Mountbatten and Jinnah, 1947", viceroy('day', MB(0.4, 'idle', 1), JIN(0.62, 'point', -1, mood='angry')), move='right'),
   [on("moth", card=BIG("\"A MOTH-EATEN PAKISTAN\""))]),
 T([("JIN", "You are cutting my Pakistan in half.", "angry"), ("MB", "Then the Sikhs and Hindus of East Punjab must stay in India."), ("JIN", "A moth eaten Pakistan.", "angry")], viceroy('day')),
 B("Then Mountbatten does something that changes everything. He brings the date forward. Not June 1948. The fifteenth of August 1947.",
   card("15 AUGUST 1947", "NOT JUNE 1948", "ten months earlier", 170), [on("fifteenth", sfx="braam")]),
 B("He had taken the job on the condition of an early deadline. And Britain's new Labour government, deep in wartime debt, one account says, simply could not afford to hold on to its empire.",
   office('day', A('raj_official', 0.4, 'hold', 1, prop='paper'), A('clerk', 0.64, 'idle', -1), flag='uk', fan=False, wall='#3a3e44'), [on("debt", card=BIG("DEEP IN WARTIME DEBT"))]),
 T([("OFF1", "Ten months early?", "shock"), ("OFF2", "The Viceroy wants it done."), ("OFF1", "And the border?"), ("OFF2", "Someone will draw it.", "grim")], office('day', flag='uk', fan=False, wall='#3a3e44')),
 B("Punjab is already burning. In March 1947, in the Rawalpindi Division, Muslim mobs kill between seven and eight thousand Sikhs and Hindus. About eighty thousand flee.",
   fire_night(), [on("seven", card=BIG("7,000–8,000 KILLED")), on("eighty", card=BIG("≈ 80,000 FLED"))], date="MARCH 1947"),
 B("Soon the killing runs the other way too. Everyone is moving toward where they think their side will win.",
   road('dusk', A('sikh47', 0.3, 'walk', 1, walk=[0.2, 0.4, 0, 6]), A('punjabi_woman', 0.5, 'walk', 1, walk=[0.4, 0.6, 0, 6])), pause=0.6),
 B("So the line had to be fast. But fast meant someone had to decide, alone, what each village was. Who would that be?",
   mapdesk(draw=(0.1, 4.5)), [on("alone", card=BIG("WHO DECIDES?"))]),
]})

ch.append({"title": "Five Lawyers in a Hot Room", "years": "July 1947", "mood": "tension", "beats": [
 B("July 1947. Lahore, the capital of Punjab. Here, the Punjab Boundary Commission hears the two sides.",
   photo("lahorecourt", "The High Court, Lahore", street('day', n=8), move='in'), [on("Lahore", pin="Lahore", scene=OFF, cam=PUNJAB)], date="JULY 1947"),
 B("Five men. Two judges named by Congress: Mehr Chand Mahajan and Teja Singh. Two named by the Muslim League: Din Mohamed and Muhammad Munir. And Radcliffe, in the chair.",
   court('day', A('judge47', 0.2, 'idle', 1, spec={"hat": "gandhi", "hatCol": "#f4f2ea"}), A('judge47', 0.36, 'idle', 1, spec={"hat": "turban", "hatCol": "#2a4a8a", "beard": "full"}), RAD(0.5, 'idle', 1), A('judge47', 0.64, 'idle', -1, spec={"hat": "karakul", "hatCol": "#2a2826"}), A('judge47', 0.8, 'idle', -1, spec={"hat": "karakul", "hatCol": "#3a3836", "beard": "mustache"})),
   [on("Mahajan", scene=court('day', A('judge47', 0.5, 'idle', 1, spec={"hat": "gandhi", "hatCol": "#f4f2ea"})), card=NAME("Mehr Chand Mahajan", "Congress nominee")),
    on("Munir", card=NAME("Muhammad Munir", "Muslim League nominee"))]),
 B("Their instructions fit in two sentences. Draw the line by the contiguous majority areas of Muslims and non Muslims. And take into account other factors.",
   doc("letter", "Terms of reference, Punjab Boundary Commission", ["\"...on the basis of ascertaining the contiguous", "majority areas of Muslims and non-Muslims.", "In doing so, it will also take into account", "other factors.\""], hl=3),
   [on("other factors", card=BIG("\"OTHER FACTORS\""))]),
 B("Other factors. Nobody defines them. Natural boundaries, roads and railways, rivers, irrigation canals. Hold on to those two words.",
   headworks('day'), [on("canals", scene=headworks('dawn', canal=True, open=0.6))]),
 B("All five are lawyers. One writer says they had all of the polish and none of the specialised knowledge needed to draw a border. No surveyors, no outside experts. The United Nations is kept out on purpose, to save time.",
   court('day', A('judge47', 0.35, 'think', 1), A('judge47', 0.62, 'hold', -1, prop='paper', spec={"hat": "karakul", "hatCol": "#2a2826"})), [on("polish", card=BIG("ALL POLISH, NO MAPMAKERS"))]),
 B("For the Muslim League, the case is argued by a famous lawyer, Muhammad Zafarullah Khan. He wants the line drawn by small units, the tehsils, the sub districts.",
   photo("zafrulla", "Sir Muhammad Zafarullah Khan", court('day', A('league_lawyer', 0.5, 'point', 1)), focus=[0.5, 0.3]),
   [on("Zafarullah", card=NAME("Muhammad Zafarullah Khan", "argued the Muslim League's case"))]),
 B("By tehsils, Pakistan would get pieces of Ferozepur, Jullundur, Hoshiarpur and Gurdaspur districts. And the city of Amritsar would end up surrounded.",
   OFF, [on("Ferozepur", pin="Ferozepur"), on("Gurdaspur", pin="Gurdaspur"), on("Amritsar", pin="Amritsar")], cam=PUNJAB),
 B("Congress argues the other way. Gurdaspur, its members say, is a non Muslim district. Even if it has a bare Muslim majority, Muslims there pay only thirty five percent of the land revenue.",
   court('day', A('congress_lawyer', 0.45, 'point', 1), A('judge47', 0.72, 'think', -1, spec={"hat": "gandhi", "hatCol": "#f4f2ea"})), [on("thirty", card=BIG("35% OF THE LAND TAX"))]),
 T([("LEAGUE", "Count the people. The majority is Muslim.", "angry"), ("CONG", "Count the land. Who owns it, who pays for it?"), ("LEAGUE", "Land does not vote.", "angry")], court('day')),
 B("The judges, one writer says, could hardly bear to speak to each other. The two sides cancel out. So every hard choice falls to the man in the middle.",
   court('day', RAD(0.5, 'think', 1, mood='grim')), [on("middle", card=BIG("1 MAN DECIDES"))]),
 B("And the Sikhs are afraid. One early British plan would have left about two point two million Sikhs on Pakistan's side.",
   village('day', A('sikh_farmer', 0.4, 'idle', 1, mood='worried'), A('sikh47', 0.6, 'cross', -1)), [on("two point two", card=BIG("≈ 2.2 MILLION SIKHS"))]),
 T([("SIKH", "Our temples are on both sides of your line.", "angry"), ("SIKH2", "And they will draw it without us?", "angry")], village('day', farm=False)),
 B("Mountbatten's chief of staff, Lord Ismay, later regrets it. The Sikhs, he says, had provided many thousands of splendid recruits to the Indian Army. And now they had to choose a side of a line nobody had seen.",
   viceroy('day', A('british_general47', 0.5, 'think', 1)), [on("splendid", card=BIG("\"SPLENDID RECRUITS\""))]),
 B("These are not small men. Mahajan will become Chief Justice of India. Munir, Chief Justice of Pakistan. Zafarullah Khan, Pakistan's first foreign minister, and later president of the International Court of Justice.",
   court('day', A('congress_lawyer', 0.3, 'idle', 1), A('league_lawyer', 0.7, 'idle', -1)), [on("International", card=BIG("LATER: WORLD COURT PRESIDENT"))]),
 B("Radcliffe doesn't know Punjab. He has five weeks. So who on his own team actually knew the land he was cutting?",
   office('night', RAD(0.4, 'think', 1), BEAU(0.66, 'idle', -1), lamp=1)),
]})

ch.append({"title": "The Only Man Who Knew Punjab", "years": "July–August 1947", "mood": "uneasy", "beats": [
 B("Radcliffe works in Delhi, in heat he is not used to. By his own admission, the climate, and how badly he wanted to leave, weighed on him.",
   bungalow('day', RAD(0.5, 'walk', 1, walk=[0.4, 0.6, 0, 5], mood='sad'))),
 B("At his side is his private secretary. Christopher Beaumont.",
   office('day', BEAU(0.5, 'hold', 1, prop='paper'), wall='#5a5040'), [on("Beaumont", card=NAME("Christopher Beaumont", "Radcliffe's private secretary"))]),
 B("Of the whole boundary team, Beaumont is the only one who knows how Punjab actually works. Its districts, its officials, its villages.",
   office('day', BEAU(0.4, 'point', 1), RAD(0.64, 'idle', -1), wall='#5a5040'), [on("only", card=BIG("THE ONLY ONE WHO KNEW PUNJAB"))]),
 T([("RAD", "Which of these villages is on the canal?"), ("BEAU", "Most of them, Sir Cyril. That's the trouble."), ("RAD", "Then mark them all.", "grim")], office('day', wall='#5a5040')),
 B("As private secretary, he is at Radcliffe's side through the work. Whatever happened to the line, Beaumont was in one of the best seats in the house to see it.",
   mapdesk(draw=(0.3, 5.0), pencil=True)),
 B("Radcliffe, meanwhile, tries to look as neutral as possible. He keeps his distance from the Viceroy.",
   viceroy('day', MB(0.3, 'idle', 1)), [on("distance", scene=bungalow('day', RAD(0.5, 'idle', -1)))]),
 B("That matters. Mountbatten is not supposed to have any say in where the line goes. Not one word.",
   viceroy('day', MB(0.5, 'cross', 1)), [on("Not one", card=BIG("NO SAY. OFFICIALLY."))]),
 T([("AIDE", "Will His Excellency see the boundary before it's published?"), ("AIDE2", "Officially? No."), ("AIDE", "And unofficially?"), ("AIDE2", "I didn't hear that question.")], viceroy('day')),
 B("Remember Beaumont. We will hear from him much later. And when we do, he names a name.",
   office('night', BEAU(0.5, 'idle', 1, mood='grim'), lamp=1, papers=1)),
 B("Now, the place at the centre of all this. Why would anyone fight over Ferozepur?",
   river('dawn', A('punjabi_muslim', 0.4, 'walk', 1, walk=[0.3, 0.5, 0, 6])), [on("Ferozepur", pin="Ferozepur", scene=OFF, cam=MAP(74.7, 30.95, 26000))]),
]})

ch.append({"title": "A Town on the Sutlej", "years": "1351–1947", "mood": "calm", "beats": [
 B("Ferozepur sits on the Sutlej river, in southern Punjab. It is named after a sultan of Delhi, Firoz Shah Tughlaq, who ruled in the fourteenth century.",
   photo("sutlej", "The Sutlej at Ferozepur", river('day'), move='left'), [on("Firoz", card=BIG("FIROZ SHAH TUGHLAQ, 1351–1388"))]),
 B("By 1839 it is the edge of British India, the last outpost facing the Sikh empire across the river. In December 1845, the Sikh army crosses the Sutlej, and the First Anglo Sikh War is fought largely here.",
   photo("ferozedistrict", "Map of Ferozepore district, 1916", S('day', [HILLS(0.56, 2), RIVER(0.66), {"type": "cannons", "n": 3, "x0": 0.2, "y": 0.84, "depth": 0.6}]), move='in'),
   [on("1845", card=BIG("DECEMBER 1845"))]),
 B("The British keep a huge army base here. Ferozepur Cantonment, one of the largest in India until the Second World War.",
   S('day', [HILLS(0.56, 2), DUST(0.74), {"type": "camp", "y": 0.74, "n": 7, "gap": 220, "x0": 0.08, "depth": 0.4}, actors(A('indian_sepoy', 0.35, 'march', 1), A('indian_sepoy', 0.5, 'march', 1), A('indian_sepoy', 0.65, 'march', 1))])),
 B("In 1904 a gurdwara is opened here for twenty one Sikh soldiers who died defending a fort called Saragarhi, against ten thousand tribesmen.",
   photo("saragarhi", "The Saragarhi Memorial Gurdwara, Ferozepur, 1920s", street('day', n=6), move='in'), [on("twenty one", card=BIG("21 SOLDIERS, 1897"))]),
 B("And on the twenty third of March 1931, about ten kilometres from town, at Hussainiwala, the British secretly cremate three revolutionaries, hanged that evening in Lahore jail. Bhagat Singh, Rajguru and Sukhdev.",
   photo("martyrs", "Bhagat Singh, Rajguru and Sukhdev: the memorial at Hussainiwala", river('night'), move='in'), [on("Bhagat", card=NAME("Bhagat Singh", "hanged 23 March 1931"))], date="23 MARCH 1931"),
 B("Ferozepur is linked by rail to Kasur and Lahore. One writer calls the three towns a composite cultural triangle, tied together by trade, transport and culture.",
   rail('day', roof=0, drive=[0.1, 0.9, 0, 7]), [on("Kasur", pin="Kasur", scene=OFF, cam=MAP(74.5, 31.2, 26000)), on("triangle", card=BIG("A CULTURAL TRIANGLE"))]),
 B("In 1877, the reformer Dayananda Saraswati opens an orphanage here, the Arya Orphanage, on twenty one acres. Ferozepur is a town people come to.",
   street('day', A('punjabi_hindu', 0.4, 'walk', 1, walk=[0.3, 0.5, 0, 6]), n=9), [on("1877", card=BIG("ARYA ORPHANAGE, 1877"))]),
 B("North east of the town lies the tehsil of Zira. Its main town is fifty one percent Muslim, thirty five percent Sikh and fourteen percent Hindu.",
   card("51% · 35% · 14%", "MUSLIM · SIKH · HINDU", "Zira town, 1947", 170), [on("Zira", pin="Zira", scene=OFF, cam=MAP(74.85, 30.95, 26000))]),
 B("When the violence comes in 1947, Zira stays quiet for a long time. People there, it is said, treat each other like brothers.",
   village('day', A('punjabi_muslim', 0.35, 'idle', 1, mood='happy'), A('sikh_farmer', 0.55, 'idle', -1, mood='happy'), farm=True)),
 T([("ZIRVI", "If they draw the line here, which side is my field on?"), ("FARMER", "The same side as mine, I hope.", "happy"), ("ZIRVI", "Inshallah."), ("FARMER", "Waheguru willing.")], village('day', farm=False)),
 B("By population, Ferozepur and Zira tehsils lean Muslim. By that rule alone, they could go to Pakistan. But Ferozepur has something else. Something that matters to a kingdom far away, in the desert.",
   S('day', [{"type": "land", "kind": "sand", "y": 0.66, "depth": 0.5}, HILLS(0.62, 1)]), [on("desert", sfx="riser")]),
]})

ch.append({"title": "Water for a Desert King", "years": "1880–7 August 1947", "mood": "calm", "beats": [
 B("Bikaner. A princely state in the Thar desert, ruled by a Maharaja. Not part of British India, but tied to it.",
   S('day', [{"type": "land", "kind": "sand", "y": 0.66, "depth": 0.5}, {"type": "fort", "x": 0.6, "y": 0.66, "s": 0.8, "depth": 0.4}, actors(A('maharaja', 0.35, 'idle', 1))]),
   [on("Bikaner", pin="Bikaner", scene=OFF, cam=MAP(74, 29.5, 9000))]),
 B("Its great ruler was Maharaja Ganga Singh, born in 1880. He commanded the Bikaner Camel Corps in the First World War, and stood in the Palace of Versailles when the peace treaty was signed.",
   photo("gangasingh", "Lt Gen Maharaja Ganga Singh of Bikaner", S('day', [{"type": "land", "kind": "sand", "y": 0.7, "depth": 0.5}, actors(A('maharaja', 0.5, 'hips', 1))]), focus=[0.5, 0.3]),
   [on("Ganga", card=NAME("Ganga Singh", "Maharaja of Bikaner, 1888–1943")), on("Versailles", card=BIG("VERSAILLES, 1919"))]),
 B("In the 1920s, Ganga Singh builds a canal. It takes water from the Sutlej at Ferozepur and carries it into the desert. The Ganga Canal.",
   headworks('day', canal=True, open=0.6), [on("Ganga Canal", card=BIG("THE GANGA CANAL"))]),
 B("The canal starts at a barrage at Hussainiwala, the headworks, about ten kilometres from Ferozepur.",
   headworks('dawn', A('raj_official', 0.3, 'point', 1), canal=True), [on("Hussainiwala", pin="Hussainiwala", scene=OFF, cam=MAP(74.6, 30.97, 40000))]),
 B("Desert turns into farmland. Sikh families from Punjab move in to farm it. Today that land is the districts of Sri Ganganagar and Hanumangarh.",
   village('day', A('sikh_farmer', 0.35, 'dig', 1, prop='shovel'), A('punjabi_woman', 0.6, 'hold', -1)), [on("Ganganagar", pin="Sri Ganganagar", scene=OFF, cam=MAP(74, 30, 12000))]),
 T([("FARMER", "Water in the desert. Who would believe it?", "happy"), ("SIKH2", "The Maharaja would. He built the canal.", "happy")], village('day', farm=True)),
 B("So here is the problem. If Ferozepur goes to Pakistan, the tap for Bikaner's fields is in another country.",
   card("1 TAP", "2 COUNTRIES?", "the Ganga Canal headworks", 170)),
 T([("BIKOFF", "If the headworks go to Pakistan, what happens to our canal?", "worried"), ("BIKOFF2", "Then our water comes from a foreign country."), ("BIKOFF", "And what if they close the gates?", "worried")], office('day', wall='#6a4a30')),
 B("Ganga Singh died in 1943. His son, Maharaja Sadul Singh, now rules. On the seventh of August 1947, he signs Bikaner up to join India. He is one of the first princes to do it.",
   photo("sadul", "Maharaja Sir Sadul Singh of Bikaner", office('day', A('maharaja', 0.5, 'hold', 1, prop='paper', spec={"hatCol": "#c8102e"}), wall='#6a4a30'), focus=[0.5, 0.3]),
   [on("Sadul", card=NAME("Sadul Singh", "Maharaja of Bikaner from 1943")), on("seventh", card=BIG("7 AUGUST 1947: BIKANER JOINS INDIA"))], date="7 AUGUST 1947"),
 B("And Ferozepur has a second thing worth fighting for. An army arms depot.",
   S('day', [HILLS(0.56, 2), DUST(0.74), {"type": "camp", "y": 0.74, "n": 5, "gap": 260, "x0": 0.15, "col": "#a8a088", "depth": 0.4}, actors(A('indian_sepoy', 0.4, 'hold', 1), A('indian_sepoy', 0.62, 'idle', -1))]),
   [on("arms", card=BIG("AN ARMS DEPOT"))]),
 B("Water and weapons. Two of those other factors nobody defined. Now watch what happens to the map in the first two weeks of August.",
   mapdesk(draw=(0.2, 4.8)), [on("August", sfx="tension")]),
]})

ch.append({"title": "The Draft", "years": "Early August 1947", "mood": "tension", "beats": [
 B("Early August 1947. Radcliffe's work is nearly done. A draft description of the Punjab line is ready.",
   office('night', RAD(0.4, 'hold', 1, prop='paper'), BEAU(0.64, 'idle', -1), lamp=1), date="AUGUST 1947"),
 B("According to one account, a draft is sent to the Governor of Punjab, Sir Evan Jenkins, by Mountbatten's own private secretary, George Abell.",
   viceroy('night', A('raj_official', 0.4, 'hold', 1, prop='paper', spec={"beard": "none", "hair": "#5a3b22"}), A('clerk', 0.65, 'idle', -1)),
   [on("Jenkins", card=NAME("Sir Evan Jenkins", "Governor of Punjab")), on("Abell", card=NAME("George Abell", "Mountbatten's private secretary"))]),
 B("In that draft, Ferozepur tehsil and Zira tehsil are on Pakistan's side.",
   mapdesk(draw=(0.2, 4.5), final=False, pencil=False), [on("Pakistan's", card=BIG("DRAFT: FEROZEPUR + ZIRA → PAKISTAN"))]),
 T([("GOVAIDE", "So Ferozepur goes to Pakistan?"), ("GOV", "That's what this says."), ("GOVAIDE", "Then we'd better plan for it."), ("GOV", "Quietly. Nothing is final.", "grim")], bungalow('night', night=True)),
 B("On the ninth of August, Radcliffe hands in his Punjab map. The final awards are ready on the ninth and the twelfth.",
   doc("letter", "The Punjab award", ["Submitted: 9 August 1947", "Awards ready: 9 and 12 August", "To be published: after independence"], hl=0), [on("ninth", card=BIG("9 AUGUST"))], date="9 AUGUST 1947"),
 B("And somewhere between that draft and the final map, the line moves.",
   mapdesk(draw=(0.1, 1.8), alt=(2.2, 5.5)), [on("moves", sfx="braam")]),
 B("In the final award, Ferozepur and Zira tehsils, the land east of the Sutlej canal, go to India. With the headworks. And with the arms depot.",
   mapdesk(draw=(0.2, 4.8), final=True), [on("India", card=BIG("FINAL: FEROZEPUR + ZIRA → INDIA"))]),
 B("Historians Anthony Read and David Fisher found circumstantial evidence that Nehru and his deputy, Sardar Patel, were told what was in the Punjab award on the ninth or tenth of August. Either by Mountbatten, or by Radcliffe's Indian assistant secretary.",
   photo("nehrupatel", "Patel and Nehru, 1947", viceroy('day', NEH(0.4, 'idle', 1), A('patel47', 0.62, 'idle', -1)), move='left'),
   [on("Patel", card=NAME("Vallabhbhai Patel", "Congress leader, soon India's deputy prime minister")), on("circumstantial", card=BIG("CIRCUMSTANTIAL EVIDENCE"))]),
 B("Circumstantial. Not proof. Hold that thought too. So who could have moved a line that only Radcliffe was supposed to draw?",
   office('night', RAD(0.5, 'think', 1, mood='grim'), lamp=1, papers=2)),
]})

ch.append({"title": "Lunch at Viceroy's House", "years": "August 1947", "mood": "tension", "beats": [
 B("Here the two sides tell the story differently. And here, Beaumont matters.",
   office('day', BEAU(0.5, 'idle', 1), wall='#5a5040'), [on("Beaumont", card=NAME("Christopher Beaumont", "the secretary in the room"))]),
 B("Indian historians now accept that Mountbatten probably did influence the Ferozepur award in India's favour. That is not only a Pakistani claim any more.",
   viceroy('day', MB(0.5, 'think', 1)), [on("probably", card=BIG("\"PROBABLY\""))]),
 B("The record says Nehru and Mountbatten had lobbied Radcliffe that the headworks should not go to Pakistan.",
   headworks('day', NEH(0.3, 'point', 1), MB(0.48, 'idle', -1), canal=True), [on("lobbied", card=BIG("LOBBIED"))]),
 T([("NEHRU", "If the headworks go, Bikaner's canal goes with them."), ("MB", "And Bikaner has just joined India."), ("NEHRU", "Exactly.")], viceroy('day')),
 B("Beaumont's own account came out much later. When his memoir was published, the BBC's headline was: Partitioning India over lunch.",
   doc("letter", "BBC News, 10 August 2007", ["Partitioning India over lunch", "Memoirs of a British civil servant:", "Christopher Beaumont"], hl=0),
   [on("lunch", sfx="braam", card=BIG("\"PARTITIONING INDIA OVER LUNCH\""))]),
 B("The headline tells you what his account is about: decisions made over a meal at the top. What exactly was said at that table, we have only his word for.",
   viceroy('day', MB(0.3, 'toast', 1), RAD(0.52, 'idle', -1), A('british_general47', 0.72, 'idle', -1)),
   [on("only his word", card=BIG("ONLY HIS WORD"))]),
 T([("WAITER", "More soup, sir?"), ("WAITER2", "Don't listen. Just pour.")], viceroy('day', n=0)),
 B("And his verdict on the Viceroy is hard. Mountbatten, he wrote, must take the blame, though not the sole blame, for the massacres in the Punjab, in which between five hundred thousand and a million men, women and children perished.",
   doc("letter", "Christopher Beaumont, on Mountbatten", ["\"...must take the blame—", "though not the sole blame—", "for the massacres in the Punjab...\""], hl=1),
   [on("sole", card=BIG("\"NOT THE SOLE BLAME\"")), on("five hundred", card=BIG("500,000 – 1,000,000"))]),
 B("Now the other side. Mountbatten and Radcliffe both strongly denied any such charges. Many of Mountbatten's papers on these questions were closed to scholars.",
   photo("mountbatten45", "Admiral Lord Louis Mountbatten, 1945", viceroy('day', MB(0.5, 'idle', 1)), move='out', focus=[0.5, 0.3]),
   [on("denied", card=BIG("BOTH DENIED IT")), on("closed", card=BIG("PAPERS CLOSED"))]),
 B("And there is a real argument for the change, made in India. The terms said other factors: watercourses and irrigation. A canal that fed a state joining India, and an arms depot. Those are exactly the factors the judge was told he could weigh.",
   headworks('dusk', canal=True, open=0.5), [on("irrigation", card=BIG("\"OTHER FACTORS\""))]),
 B("So was it a fair use of other factors, or a favour done over lunch? Before anyone could ask, the country had to be born.",
   card("FAIR?", "OR A FAVOUR?", "Ferozepur, August 1947", 170)),
]})

ch.append({"title": "Midnight, Without a Map", "years": "14–15 August 1947", "mood": "hope", "beats": [
 B("The awards are done by the twelfth of August. But Mountbatten holds the maps back until the seventeenth. He does not want to spoil the independence celebrations.",
   viceroy('night', MB(0.5, 'hold', 1, prop='paper'), n=0), [on("seventeenth", card=BIG("HELD UNTIL 17 AUGUST"))]),
 B("There is another reading. If the line is published first, the riots begin before the British have handed over. Publish it after, and it is the new governments' problem.",
   viceroy('night', A('raj_official', 0.4, 'think', 1), A('british_general47', 0.62, 'idle', -1))),
 T([("OFF1", "When the map comes out, there will be trouble."), ("OFF2", "Then it had better come out after we've gone.", "grim")], viceroy('night')),
 B("Nehru gives his famous speech, Tryst with Destiny. At eight thirty on the morning of the fifteenth, he is sworn in as prime minister, by Mountbatten.",
   photo("tryst", "Nehru speaks on the eve of independence, August 1947", viceroy('night', NEH(0.5, 'point', 1), n=40)),
   [on("eight thirty", card=BIG("8:30 AM, 15 AUGUST"))], date="15 AUGUST 1947"),
 B("Jinnah becomes Governor General of Pakistan. Two countries, cheering, with no agreed border between them.",
   street('day', JIN(0.5, 'idle', 1, mood='happy'), crowd=50), [on("Jinnah", card=NAME("Muhammad Ali Jinnah", "Governor General of Pakistan"))]),
 B("And on Independence Day itself, Cyril Radcliffe leaves India. Before the awards are even handed out.",
   bungalow('dawn', RAD(0.5, 'walk', -1, walk=[0.55, 0.2, 0, 6])),
   [on("leaves", card=BIG("RADCLIFFE FLIES HOME"))]),
 B("Without a map, towns guess. In Murshidabad, in Bengal, the Pakistani flag flies for three days. In the Chittagong Hill Tracts, people raise India's flag. Both guess wrong.",
   street('day', A('clerk47', 0.4, 'hold', 1), {"type": "flagpole", "x": 0.7, "y": 0.72, "h": 360, "flag": "pk", "depth": 0.5}, crowd=20)
   if False else S('day', [TOWN(0.68, 10), {"type": "land", "kind": "street", "y": 0.82, "depth": 0.6}, {"type": "flagpole", "x": 0.7, "y": 0.72, "h": 360, "flag": "pk", "depth": 0.5}, actors(A('clerk47', 0.4, 'point', 1))]),
   [on("three days", card=BIG("WRONG FLAG FOR 3 DAYS"))]),
 B("In Gurdaspur, a Pakistani officer, Mushtaq Ahmed Cheema, takes charge of the district on the fourteenth. Three days later, he learns most of it is in India, and leaves.",
   office('day', A('league_lawyer', 0.5, 'hold', 1, prop='paper', spec={"glasses": 0}), wall='#4a5a4a'), [on("Cheema", card=NAME("Mushtaq Ahmed Cheema", "in charge of Gurdaspur, 14–17 August"))]),
 T([("CHEEMA", "Am I in charge of Gurdaspur or not?", "worried"), ("CLERK2", "Until the map comes, sir, yes."), ("CHEEMA", "And after the map?"), ("CLERK2", "Then we'll know.")], office('day', wall='#4a5a4a')),
 B("Mountbatten has seen the danger himself. In July, he and his wife had walked through riot hit streets of Lahore.",
   photo("lahoreriot", "Lord and Lady Mountbatten in riot-hit Lahore, July 1947", street('day', MB(0.45, 'walk', 1, walk=[0.35, 0.55, 0, 6]), n=8), move='right')),
 B("And then, on Saturday the sixteenth, at five in the afternoon, the map comes.",
   viceroy('day', NEH(0.32, 'hold', 1, prop='paper'), MB(0.52, 'idle', -1), JIN(0.72, 'hold', -1, prop='paper')), [on("five", sfx="tension")]),
]})

ch.append({"title": "Two Hours", "years": "16–17 August 1947", "mood": "tension", "beats": [
 B("Two hours to read a line that will decide where millions of people can live. On the seventeenth, the award is published.",
   card("17 AUGUST 1947", "THE LINE IS PUBLISHED", "two days after independence", 170), date="17 AUGUST 1947"),
 B("Radcliffe saw it coming. In his report he wrote that he knew neither side would be happy with his award.",
   doc("letter", "The award, in short", ["Neither side will be happy.", "The chairman knew it."], hl=0)),
 B("Pakistan's leaders are furious about Ferozepur, Zira, and above all Gurdaspur. Jinnah calls the award unjust, incomprehensible and perverse. But he agrees to abide by it.",
   viceroy('day', JIN(0.5, 'point', 1, mood='angry')), [on("abide", card=BIG("BUT HE ACCEPTS IT"))]),
 T([("JIN", "Unjust. Incomprehensible. Perverse.", "angry"), ("LIAQ", "And yet we accept it?"), ("JIN", "We accept it.", "grim")], viceroy('day')),
 B("Zafarullah Khan calls the whole commission a farce, and alleges a secret deal between Mountbatten and Congress.",
   court('day', A('league_lawyer', 0.5, 'point', 1, mood='angry')), [on("farce", card=BIG("\"A FARCE\""))]),
 B("Look at the list. Muslim majority tehsils given to India: Ajnala in Amritsar. Ferozepur and Zira. Nakodar and Jullundur. And three of Gurdaspur's four tehsils.",
   OFF, [on("Ajnala", pin="Amritsar"), on("Ferozepur", pin="Ferozepur"), on("Jullundur", pin="Jullundur"), on("Gurdaspur", pin="Gurdaspur")], cam=PUNJAB),
 B("For Pakistan, Gurdaspur is the worst of it. The district is about fifty percent Muslim. The temporary, notional line attached to the Independence Act had put all of it in Pakistan.",
   OFF, [on("notional", card=BIG("NOTIONAL LINE: ALL GURDASPUR → PAKISTAN"))], cam=MAP(75.3, 32.1, 14000)),
 B("But in the award, its three eastern tehsils go to India. They carry the road from India into Kashmir. Many in Pakistan believe that is why they were moved.",
   OFF, [on("Kashmir", hl=["India"], pin="Pathankot")], cam=MAP(75.2, 32.6, 12000)),
 B("India's side answers. Radcliffe wrote that Gurdaspur held the headwaters of the canals that water Amritsar. And one historian, Shereen Ilahi, points out that the road to Kashmir ran through Pathankot tehsil, which was Hindu majority anyway.",
   court('day', A('congress_lawyer', 0.45, 'point', 1), A('judge47', 0.7, 'think', -1)), [on("Pathankot", card=BIG("PATHANKOT: HINDU MAJORITY"))]),
 B("And the line cut both ways. Lahore, about two thirds Muslim by the 1941 census, was the most disputed prize of all. Hindu and Sikh leaders claimed it, and it went to Pakistan. In Bengal, Khulna, with a small Hindu majority, and the Chittagong Hill Tracts, ninety seven percent non Muslim, went to Pakistan too.",
   photo("awardmap", "Radcliffe's award for the Punjab, August 1947", mapdesk(draw=(0, 0.1), final=True, pencil=False), move='in'),
   [on("Lahore", pin="Lahore", scene=street('day', A('sikh47', 0.4, 'shrug', 1, mood='sad'), n=10)), on("ninety", card=BIG("97% NON-MUSLIM → PAKISTAN"))]),
 T([("LHR", "Lahore, gone?", "sad"), ("LHR2", "And Zira gone the other way.", "sad"), ("LHR", "Then everyone lost something.")], street('day', n=8)),
 B("Everyone lost something. But what people lost on paper was nothing compared with what came next.",
   road('dusk', n=80), pause=0.8),
]})

ch.append({"title": "Fourteen Million", "years": "August–December 1947", "mood": "grief", "beats": [
 B("When the line is known, people find themselves in the wrong country. They run. About fourteen million people cross, roughly seven million each way.",
   photo("columns", "Columns of refugees from West Punjab, 1947", road('day', n=100), move='left'), [on("fourteen", card=BIG("≈ 14,000,000"))]),
 B("Refugee trains cross the new border in both directions, packed, with people riding on the roofs.",
   photo("refugeetrain", "A refugee train, Punjab, 1947", rail('day', roof=14, drive=[0.2, 0.7, 0, 8]), move='right')),
 B("Between two hundred thousand and two million people are killed. Historians still argue about the number.",
   graves('dusk', 9), [on("two hundred", card=BIG("200,000 – 2,000,000"))], pause=0.8),
 B("Mountbatten sets up a Punjab Boundary Force, fifty thousand men. Across all of Punjab, that is less than one soldier per square mile. Most of the killing, seventy seven percent, happens in the countryside, where there are no soldiers at all.",
   S('day', [HILLS(0.56, 2), DUST(0.74), actors(A('indian_sepoy', 0.3, 'rifle', 1), A('indian_sepoy', 0.7, 'rifle', -1))]),
   [on("fifty", card=BIG("50,000 MEN")), on("seventy", card=BIG("77% IN THE COUNTRYSIDE"))]),
 B("Ferozepur becomes a crossing point. Hindus and Sikhs fleeing from Kasur and Chunian come down the road into Ferozepur district. By 1951, three hundred and forty nine thousand refugees have settled there.",
   road('day', A('sikh47', 0.4, 'walk', 1, walk=[0.3, 0.5, 0, 6]), A('punjabi_woman', 0.55, 'walk', 1, walk=[0.45, 0.6, 0, 6]), n=70),
   [on("three hundred", card=BIG("349,767 REFUGEES"))]),
 B("And in Zira, the quiet town, almost all the Muslims leave for Pakistan. They settle in Pakpattan, Khanewal, Vehari, Sahiwal, Muzaffargarh.",
   photo("enroute", "Refugees on the way to Pakistan, 1947", road('dawn', A('punjabi_muslim', 0.5, 'walk', -1, walk=[0.6, 0.4, 0, 6])), move='left')),
 B("Many of them call themselves Zirvi, after the town they lost. And the record says they always praised the good behaviour of the Sikhs and Hindus of Zira.",
   village('dusk', A('punjabi_muslim', 0.4, 'idle', 1, mood='sad'), A('sikh_farmer', 0.6, 'idle', -1, mood='sad'), farm=False), [on("Zirvi", card=BIG("\"ZIRVI\""))]),
 T([("ZIRVI", "Look after the field.", "sad"), ("FARMER", "It will still be your field.", "sad"), ("ZIRVI", "Not any more. It's in India now.", "sad")], village('dusk', farm=False)),
 B("Both new governments scramble. In India, Sardar Patel organises relief, sets up refugee camps, and visits the border areas with Pakistani leaders.",
   camp('day', A('patel47', 0.45, 'point', 1), A('clerk47', 0.65, 'hold', -1, prop='paper'), n=6)),
 B("In Pakistan, Jinnah, now over seventy and frail, travels across West Pakistan and personally oversees aid for about eight million people who have arrived.",
   camp('day', JIN(0.45, 'idle', 1, mood='sad'), A('league_lawyer', 0.65, 'hold', -1, prop='paper'), n=7), [on("eight million", card=BIG("≈ 8,000,000 ARRIVE IN PAKISTAN"))]),
 B("In Delhi, refugees fill the Kotla camp. People queue to be registered, by name, as refugees from West Punjab.",
   photo("kotla", "Kotla refugee camp, Delhi, 1947", camp('day', n=8), move='in'),
   [on("registered", scene=photo("registration", "Registering refugees from West Punjab", camp('day', A('clerk47', 0.4, 'hold', 1, prop='paper'), n=6), move='right'))]),
 T([("CLERK2", "Name? Village?"), ("LHR", "Village is on the other side now.", "sad"), ("CLERK2", "Write it anyway. Someone should remember it.")], camp('day', n=7)),
 B("In Nankana Sahib, the birthplace of Guru Nanak, now in Pakistan, a photograph from October 1947 shows the last Sikhs guarding the gate of the shrine.",
   photo("nankana", "'The Last Sikhs of Nankana Sahib, October 1947'", street('day', A('sikh47', 0.45, 'hold', 1), A('sikh47', 0.6, 'hold', -1), n=4), move='in'),
   [on("Nankana", pin="Nankana Sahib")]),
 B("A line drawn in five weeks. Now the men who drew it had to live with it. Or not.",
   mapdesk(draw=(0, 0.1), final=True, pencil=False), pause=0.6),
]})

ch.append({"title": "The Burnt Papers", "years": "1947–1977", "mood": "grief", "beats": [
 B("Back in London, Radcliffe sees what has happened. He refuses his fee. Forty thousand rupees, about three thousand pounds.",
   office('day', RAD(0.5, 'idle', 1, mood='sad'), wall='#3a3e44', fan=False, flag='uk'), [on("forty", card=BIG("REFUSED: 40,000 RUPEES"))]),
 T([("TREAS", "Your fee for the boundary work, Sir Cyril."), ("RAD", "Keep it.", "grim"), ("TREAS", "All of it?"), ("RAD", "All of it.", "grim")], office('day', wall='#3a3e44', fan=False)),
 B("He had already destroyed his papers. He is said to have taken his drafts and notes home to England and burnt them. And he would not talk about it, even to his family.",
   S('night', [{"type": "room", "flag": None, "window": 0.3, "night": True, "depth": 0.3, "seed": sd(), "wall": "#4a4038"}, {"type": "fire", "x": 0.5, "y": 0.78, "r": 120, "depth": 0.5},
               actors(RAD(0.38, 'hold', 1, prop='paper'))]), [on("burnt", sfx="braam", card=BIG("ALL HIS PAPERS: BURNT"))]),
 B("The only defence he ever gave was this. I had no alternative. The time at my disposal was so short that I could not do a better job. If I had two to three years, I might have improved on what I did.",
   doc("letter", "Cyril Radcliffe, later", ["\"I had no alternative,", "the time at my disposal was so short", "that I could not do a better job...", "if I had two to three years,", "I might have improved on what I did.\""], hl=4),
   [on("two to three", card=BIG("\"TWO TO THREE YEARS\""))]),
 B("Britain rewards him. A Knight Grand Cross in 1948. A Law Lord in 1949. A viscount in 1962. He chairs so many inquiries they call him the Great Investigator.",
   office('day', RAD(0.5, 'hips', 1, spec={"hair": "#a8a49a"}), A('clerk', 0.72, 'hold', -1, prop='paper'), wall='#3a3e44', fan=False, flag='uk'),
   [on("Great Investigator", card=BIG("\"THE GREAT INVESTIGATOR\""))]),
 B("In 1966 the poet W. H. Auden writes a poem about him, called Partition.",
   doc("letter", "W. H. Auden, 1966", ["\"Partition\""], hl=0), [on("Auden", card=NAME("W. H. Auden", "poet"))]),
 B("Radcliffe dies in April 1977, aged seventy eight. He had no children. His title dies with him.",
   graves('dusk', 1), [on("seventy", card=BIG("1899–1977"))], date="APRIL 1977", pause=0.8),
 B("Mountbatten stays on for a while as Governor General of India, then becomes First Sea Lord, and head of Britain's armed forces until 1965. He denies tilting the line.",
   photo("lahoreriot", "Lord and Lady Mountbatten in riot-hit Lahore, July 1947", street('day', MB(0.5, 'walk', 1, walk=[0.4, 0.6, 0, 6]), n=8), move='left')),
 B("And Beaumont? His memoir comes out in 2007, sixty years after the line, under that headline about lunch.",
   office('day', BEAU(0.5, 'idle', 1, spec={"hair": "#d8d3cb"}), wall='#3a3e44', fan=False), [on("2007", card=BIG("PUBLISHED IN 2007"))]),
 B("So we have one man who burned everything, one man who denied everything, and one man whose account came out sixty years later. Who do you believe?",
   office('night', RAD(0.3, 'idle', 1), MB(0.5, 'idle', 1), BEAU(0.7, 'idle', -1), lamp=1), [on("believe", sfx="braam")]),
]})

ch.append({"title": "Both Sides of the Line", "years": "The argument", "mood": "uneasy", "beats": [
 B("Let's put the case for each side, in its own best words.",
   border('dusk', n=0)),
 B("Pakistan's case. The rule was majority areas. Ferozepur and Zira tehsils had Muslim majorities. A draft from the Viceroy's own office put them in Pakistan. Then, days later, after Indian leaders were possibly tipped off, they went to India.",
   mapdesk(draw=(0.1, 1.6), alt=(2.0, 5.0)), [on("draft", card=BIG("THE DRAFT SAID PAKISTAN"))]),
 B("And the man who sat beside the judge blamed the Viceroy. For Pakistan, that is a confession from the inside.",
   office('night', BEAU(0.5, 'idle', 1, mood='grim'), lamp=1, papers=1)),
 B("India's case. The rule was never only majority areas. It said other factors too. Ferozepur held the headworks of a canal that watered a state that had already joined India, and an arms depot. Cutting them off would have hurt farmers who had nothing to do with the quarrel.",
   headworks('day', A('sikh_farmer', 0.3, 'idle', 1), canal=True), [on("other factors", card=BIG("\"OTHER FACTORS\""))]),
 B("And India can point at the other side of the ledger. Lahore, Khulna, the Chittagong Hill Tracts. The line did not only bend one way.",
   card("LAHORE · KHULNA", "CHITTAGONG HILL TRACTS", "went to Pakistan", 170)),
 B("The facts both sides agree on are short. There was a draft. It was changed. Radcliffe burned his papers. Mountbatten denied interfering. Beaumont blamed him.",
   doc("letter", "What both sides agree on", ["1. There was a draft.", "2. The line around Ferozepur changed.", "3. Radcliffe burned his papers.", "4. Mountbatten denied it.", "5. Beaumont blamed him."], hl=1)),
 T([("IND", "It was the canal. Common sense."), ("PAK", "It was the lunch. Common knowledge.", "angry"), ("IND", "Prove it."), ("PAK", "He burned the proof.", "angry")], border('dusk', n=0)),
 T([("ZIRVI", "My grandfather said Zira should have been ours.", "sad"), ("FARMER", "Mine said the canal fed half of Bikaner."), ("ZIRVI", "Then both grandfathers were right?"), ("FARMER", "That's the problem.", "grim")], village('dusk', farm=False)),
 B("Where the record runs out, the argument begins. And it is still going on, in comment sections, seventy nine years later.",
   border('night', n=0)),
]})

ch.append({"title": "What the River Remembers", "years": "1960–today", "mood": "hope", "beats": [
 B("The quarrel over Ferozepur does not end in 1947. It is settled, on paper, by an agreement between the two governments in 1960. That same year, two villages of Fazilka tehsil are handed to Pakistan.",
   doc("letter", "India and Pakistan, 1960", ["The Ferozepur dispute: settled.", "Two villages of Fazilka tehsil", "transferred to Pakistan."], hl=0), date="1960"),
 B("And there is a strange swap. The place at Hussainiwala where Bhagat Singh was cremated had ended up on Pakistan's side. On the seventeenth of January 1961, it comes back to India in an exchange of land.",
   photo("martyrs", "The National Martyrs Memorial, Hussainiwala", river('day'), move='out'), [on("seventeenth", card=BIG("17 JANUARY 1961"))], date="17 JANUARY 1961"),
 B("In 1968, a National Martyrs Memorial is built on the cremation spot.",
   river('dawn', A('sikh47', 0.45, 'idle', 1, mood='calm'))),
 B("The water is settled too. On the nineteenth of September 1960, in Karachi, Nehru and Pakistan's president, Ayub Khan, sign the Indus Waters Treaty. The Sutlej, the Beas and the Ravi go to India. The Indus, Jhelum and Chenab, to Pakistan. India also pays sixty two million pounds toward Pakistan's new canals.",
   viceroy('day', NEH(0.4, 'hold', 1, prop='paper', spec={"hair": "#d8d3cb"}), A('british_general47', 0.62, 'idle', -1, spec={"coat": "#5a6340", "hair": "#2a2420", "trim": "#1f6a3a"})),
   [on("Karachi", pin="Karachi", scene=OFF, cam=MAP(71, 28, 2600)), on("Sutlej", card=BIG("SUTLEJ · BEAS · RAVI → INDIA")), on("sixty two", card=BIG("£62,060,000"))], date="19 SEPTEMBER 1960"),
 B("So the river that made Ferozepur worth fighting for ended up shared by treaty, not by a line on a map.",
   photo("sutlej", "The Sutlej at Ferozepur today", river('dusk'), move='right')),
 B("Today, at Hussainiwala, the border crossing is closed to travellers. But every evening at six, soldiers of both countries hold a flag ceremony, as they have since 1970.",
   photo("hussainiwala", "The border at Hussainiwala", border('dusk', A('indian_sepoy', 0.38, 'march', 1), A('indian_sepoy', 0.62, 'march', -1, spec={"coat": "#2a3a2a", "hatCol": "#1c1c1c"}), n=40), move='in'),
   [on("six", card=BIG("6 PM, EVERY DAY"))]),
 B("Even the names cross over. Hussainiwala, on the Indian side, is named, by one account, after a Muslim saint, whose tomb stands inside the border guards' compound. Ganda Singh Wala, on the Pakistani side, is named after a Sikh soldier.",
   border('dusk', n=20), [on("Hussainiwala", card=BIG("HUSSAINIWALA: INDIA")), on("Ganda", card=BIG("GANDA SINGH WALA: PAKISTAN"))]),
 B("The crowds are mostly local Punjabis, from both sides. They smile, wave to each other, and even cheer for the other side's guards.",
   border('dusk', A('sikh_farmer', 0.3, 'wave', 1, mood='happy'), A('punjabi_muslim', 0.7, 'wave', -1, mood='happy'), n=60)),
 T([("BOY", "They're waving at us!", "happy"), ("GRANDPA", "Wave back. Your great grandfather's field is over there.", "happy")], border('dusk', n=40)),
 B("A judge who had never been east of Paris. A viceroy in a hurry. A canal for a desert king. And a quiet secretary whose story came out sixty years later.",
   photo("radcliffe", "Sir Cyril Radcliffe", office('night', RAD(0.5, 'idle', 1), lamp=1), move='out', focus=[0.5, 0.35]),
   [on("viceroy", scene=photo("meeting", "Mountbatten meets Nehru, Jinnah and other leaders, 1947", viceroy('day', MB(0.5, 'idle', 1)), move='left')), on("canal", scene=headworks('dusk', canal=True, open=0.2)), on("secretary", scene=office('night', BEAU(0.5, 'idle', 1, mood='grim'), lamp=1, papers=0))]),
 B("Was the line around Ferozepur changed at the last minute? The draft says one thing. The award says another. The man who could have told us burned the papers.",
   mapdesk(draw=(0.1, 1.6), alt=(2.0, 5.0)), [on("award", scene=photo("awardmap", "Radcliffe's award for the Punjab, 1947", mapdesk(draw=(0, 0.1), final=True, pencil=False), move='out')),
    on("burned", scene=S('night', [{"type": "room", "flag": None, "window": 0.2, "night": True, "depth": 0.3, "seed": sd(), "wall": "#3a3028"}, {"type": "fire", "x": 0.45, "y": 0.8, "r": 140, "depth": 0.5}]))]),
 B("So you decide. Was the Punjab line changed at the last minute? Yes or no, and why? Tell us in the comments.",
   border('night', n=30), [on("Yes", card=BIG("YES OR NO?")), on("comments", scene=river('night'))], pause=1.2),
]})

story = {
 "id": "sb-ferozepur", "brand": "smoke", "balls": {}, "narrator": "bm_george", "film": True, "era": "1945", "musicEra": "modern",
 "title": "Did Mountbatten Move the Border?",
 "question": "Was the Punjab line changed at the last minute? Yes or no, and why? 👇",
 "hook": "16 August 1947, 5 pm: India and Pakistan get two hours to read the map that splits Punjab. A draft had put Ferozepur and Zira in Pakistan. The final line puts them in India. The judge burned his papers, the viceroy denied everything, and the secretary in the room later named a name.",
 "about": "The Radcliffe Line in Punjab from both sides: Cyril Radcliffe's five weeks, Mountbatten's deadline, the boundary commission in Lahore, Zafarullah Khan's case, Ferozepur and the Ganga Canal headworks at Hussainiwala, Bikaner joining India, the draft sent to Governor Jenkins, the change around Ferozepur and Zira, Gurdaspur, Jinnah's 'unjust, incomprehensible and perverse', the refugees, the burnt papers, and Christopher Beaumont's verdict on Mountbatten.",
 "talkNote": "Dialogue scenes are dramatized; every fact comes from the sources below. Real quotations are spoken by the people who said them; other lines belong to unnamed roles.\nPhotos: Wikimedia Commons, incl. Sir Cyril Radcliffe by Elliott & Fry (CC BY 3.0); Hussainiwala memorial by Kuldeepburjbhalaike (CC BY-SA 4.0); the Sutlej at Ferozepur by Solomon5 (CC BY-SA 4.0); Maharaja Sadul Singh (CC BY 4.0).",
 "keySources": ["Radcliffe Line (Wikipedia, with Read & Fisher's findings on the Ferozepur change)", "Zira, Punjab (Wikipedia: the draft sent to Governor Jenkins)"],
 "tags": ["radcliffe line", "ferozepur", "partition of india", "mountbatten", "india pakistan border", "punjab 1947", "zira", "cyril radcliffe", "christopher beaumont", "gurdaspur", "1947 partition", "jinnah", "nehru", "hussainiwala", "ganga canal", "bikaner", "history documentary", "animated history", "both sides", "smoke and borders"],
 "places": {"Lahore": [74.34, 31.55], "Amritsar": [74.87, 31.63], "Ferozepur": [74.61, 30.92], "Zira": [74.99, 30.97], "Kasur": [74.45, 31.12], "Delhi": [77.21, 28.61],
            "Bikaner": [73.31, 28.02], "Gurdaspur": [75.4, 32.04], "Pathankot": [75.64, 32.27], "Hussainiwala": [74.55, 31.0], "Karachi": [67.0, 24.86], "Sri Ganganagar": [73.88, 29.9],
            "Calcutta": [88.36, 22.57], "Jullundur": [75.58, 31.33], "Nankana Sahib": [73.71, 31.45], "Rawalpindi": [73.05, 33.6]},
 "intro": {"mood": "tension", "beats": intro}, "chapters": ch,
 "outro": {"text": "Every border has two sides. In Punjab in 1947 the line was drawn in five weeks by a man who had never seen the land, and around Ferozepur it moved. Why it moved, the record cannot fully tell us.",
           "question": "Was the Punjab line changed at the last minute? Yes or no, and why?", "next": "THE RANN OF KUTCH"},
 "cast": {
  "MAN1": {"preset": "punjabi_hindu", "name": "A shopkeeper"}, "MAN2": {"preset": "punjabi_muslim", "name": "His neighbour"},
  "CLERK": {"preset": "clerk", "name": "A London clerk"}, "RAD": {"preset": "radcliffe47", "name": "Sir Cyril Radcliffe"},
  "JIN": {"preset": "jinnah47", "name": "Muhammad Ali Jinnah"}, "MB": {"preset": "mountbatten47", "name": "Lord Mountbatten"},
  "LEAGUE": {"preset": "league_lawyer", "name": "A Muslim League lawyer"}, "CONG": {"preset": "congress_lawyer", "name": "A Congress lawyer"},
  "SIKH": {"preset": "sikh47", "name": "A Sikh villager"}, "SIKH2": {"preset": "sikh_farmer", "name": "Another villager"},
  "BEAU": {"preset": "beaumont47", "name": "Christopher Beaumont"},
  "AIDE": {"preset": "raj_official", "name": "A Viceroy's aide", "spec": {"beard": "none"}}, "AIDE2": {"preset": "raj_official", "name": "Another aide"},
  "ZIRVI": {"preset": "punjabi_muslim", "name": "A Muslim farmer of Zira"}, "FARMER": {"preset": "sikh_farmer", "name": "His Sikh neighbour"},
  "BIKOFF": {"preset": "clerk47", "name": "A Bikaner official", "spec": {"hat": "turban", "hatCol": "#d8822a"}}, "BIKOFF2": {"preset": "clerk47", "name": "Another official", "spec": {"hat": "turban", "hatCol": "#c8102e", "glasses": 0}},
  "GOVAIDE": {"preset": "raj_official", "name": "A Punjab official", "spec": {"beard": "none", "hair": "#5a3b22"}}, "GOV": {"preset": "raj_official", "name": "A senior Punjab official"},
  "NEHRU": {"preset": "nehru47", "name": "Jawaharlal Nehru"},
  "WAITER": {"preset": "indian_sepoy", "name": "A waiter", "spec": {"coat": "#f0ece2", "hatCol": "#f0ece2"}}, "WAITER2": {"preset": "indian_sepoy", "name": "Another waiter", "spec": {"coat": "#f0ece2", "hatCol": "#c8102e"}},
  "OFF1": {"preset": "raj_official", "name": "A British official"}, "OFF2": {"preset": "british_general47", "name": "A British officer"},
  "CHEEMA": {"preset": "league_lawyer", "name": "Mushtaq Ahmed Cheema", "spec": {"glasses": 0}}, "CLERK2": {"preset": "clerk47", "name": "A district clerk"},
  "LIAQ": {"preset": "league_lawyer", "name": "A League leader", "spec": {"glasses": 1, "beard": "mustache"}},
  "LHR": {"preset": "sikh47", "name": "A Sikh from Lahore"}, "LHR2": {"preset": "punjabi_hindu", "name": "His friend"},
  "TREAS": {"preset": "clerk", "name": "A Treasury clerk"},
  "IND": {"preset": "punjabi_hindu", "name": "A man from Ferozepur"}, "PAK": {"preset": "punjabi_muslim", "name": "A man from Kasur"},
  "BOY": {"preset": "sikh47", "name": "A boy", "spec": {"beard": "none", "hatCol": "#d8822a"}}, "GRANDPA": {"preset": "sikh_farmer", "name": "His grandfather", "spec": {"hair": "#e0dcd4"}}},
 "voices": {"MAN1": "am_puck", "MAN2": "bm_lewis", "CLERK": "bm_daniel", "RAD": "bm_fable", "JIN": "bm_daniel", "MB": "bm_lewis",
            "LEAGUE": "am_fenrir", "CONG": "am_michael", "SIKH": "am_fenrir", "SIKH2": "am_puck", "BEAU": "bm_lewis", "AIDE": "bm_daniel", "AIDE2": "bm_fable",
            "ZIRVI": "am_michael", "FARMER": "am_fenrir", "BIKOFF": "am_puck", "BIKOFF2": "am_adam", "GOVAIDE": "bm_daniel", "GOV": "bm_fable",
            "NEHRU": "am_adam", "WAITER": "am_puck", "WAITER2": "am_michael", "OFF1": "bm_daniel", "OFF2": "bm_fable", "CHEEMA": "am_michael", "CLERK2": "am_puck",
            "LIAQ": "am_adam", "LHR": "am_fenrir", "LHR2": "am_puck", "TREAS": "bm_daniel", "IND": "am_michael", "PAK": "am_fenrir", "BOY": "am_puck", "GRANDPA": "am_fenrir"},
 "photos": {},
 "portraits": {"radcliffe": "File:Cyril-John-Radcliffe-1st-Viscount-Radcliffe.jpg", "mountbatten": "File:Admiral Lord Louis Mountbatten, GCVO, KCB, DSO. (1945) (Art.IWM ART LD 5840).jpg", "jinnah": "File:Jinnah portrait.jpg"},
 "sources": [
  "Wikipedia, Radcliffe Line (published 17 August 1947; Wavell's crude border, February 1947; Mountbatten's condition of an early deadline; Labour government 'deep in wartime debt'; lawyers with 'all of the polish and none of the specialized knowledge', no UN on purpose; 'notional' line gave all Gurdaspur (51.14%) to Pakistan; Lahore two-thirds Muslim by the 1941 census; Jenkins's memorandum; Panikkar of Bikaner; Menon and Rau, 2.2 million and 1.5 million Sikhs; Mountbatten arrives March 1947, mandate before June 1948, ten days, the 13 eastern districts, six meetings, 'moth-eaten Pakistan'; Gurdaspur 51% and 35% of land revenue; Jenkins's 2+2+British judge proposal; Radcliffe appointed June 1947, two commissions; terms of reference 'contiguous majority areas... other factors'; arrived 8 July 1947, five weeks; members Mahajan, Teja Singh, Din Mohamed, Munir; judges 'could hardly bear to speak to each other'; Ismay 'splendid recruits'; Radcliffe had never visited India, only Beaumont knew Punjab, kept his distance from Mountbatten; climate and eagerness to leave; destroyed his papers, left on Independence Day; 16 August 5 pm, two hours; awards ready 9 and 12 August; Read and Fisher, Nehru and Patel informed 9 or 10 August via Mountbatten or the Indian assistant secretary; Ferozepur and Zira east of the Sutlej canal changed to India, arms depot and Bikaner canal headwaters; Punjab Boundary Force 50,000, less than one soldier per square mile, 77% rural; Indian historians accept Mountbatten probably influenced the Ferozepur award; Nehru and Mountbatten lobbied on the headworks; Ajnala, Zira, Firozpur, Nakodar, Jullundur; Chittagong Hill Tracts 97% and Khulna 51%; Lahore two-thirds Muslim; Gurdaspur 50.2%, three tehsils to India, Radcliffe's canal reason, Cheema 14-17 August; Zafarullah Khan 'a farce', tehsils argument; Shereen Ilahi on Pathankot; Mountbatten and Radcliffe denied, papers closed; Murshidabad flag three days, Chittagong Hill Tracts Indian flag; Brenton on the refused fee, the burnt drafts and silence): https://en.wikipedia.org/wiki/Radcliffe_Line",
  "Wikipedia, Cyril Radcliffe, 1st Viscount Radcliffe (born 30 March 1899, Llanychan, Wales; Labour Corps for poor eyesight; New College Oxford, first 1921; KC 1935; Director-General of the Ministry of Information 1941; 'never been east of Paris'; map submitted 9 August 1947; 14 million fled, about 7 million each side; 200,000 to 2,000,000 killed; refused salary of 40,000 rupees (then 3,000 pounds); GBE 1948; Law Lord 1949; viscount 1962; 'the Great Investigator'; 'I had no alternative...'; Auden's 1966 poem 'Partition'; died April 1977 aged 78, no children): https://en.wikipedia.org/wiki/Cyril_Radcliffe,_1st_Viscount_Radcliffe",
  "Wikipedia, Muhammad Ali Jinnah (Radcliffe reported 12 August, Mountbatten held the maps until the 17th so as not to spoil the celebrations; Radcliffe wrote that he knew neither side would be happy and declined his fee; Jinnah, over 70 and frail, toured West Pakistan supervising aid for eight million migrants; Christopher Beaumont: Mountbatten 'must take the blame—though not the sole blame—for the massacres in the Punjab in which between 500,000 to a million men, women and children perished'): https://en.wikipedia.org/wiki/Muhammad_Ali_Jinnah",
  "Wikipedia, Zira, Punjab (the Ferozepur/Zira controversy; the draft sent to Governor Evan Jenkins by George Abell, Mountbatten's private secretary, showing Ferozepur and Zira tehsils in Pakistan; Zira 51% Muslim, 35% Sikh, 14% Hindu; quiet, 'treated each other like brothers'; final award to India; Jinnah 'unjust, incomprehensible and perverse', agreed to abide; dispute settled 1960; Zira's Muslims settled in Pakpattan, Khanewal, Vehari, Sahiwal, Muzaffargarh, called themselves 'Zirvi', praised the Sikhs and Hindus): https://en.wikipedia.org/wiki/Zira,_Punjab",
  "Wikipedia, Firozpur (founded by Firoz Shah Tughlaq, r. 1351-1388; 1839 outpost; Sikhs crossed the Sutlej in December 1845; Saragarhi Memorial Gurdwara 1904, 21 soldiers, 10,000 tribesmen; Bhagat Singh, Rajguru and Sukhdev cremated at Hussainiwala on 23 March 1931, the site went to Pakistan in 1947 and back to India on 17 January 1961; Arya Orphanage, 1877, 21 acres, Dayananda Saraswati; the Firozpur-Kasur-Lahore 'composite cultural triangle'; refugees from Kasur and Chunian): https://en.wikipedia.org/wiki/Firozpur",
  "Wikipedia, Firozpur district (349,767 refugees settled by the 1951 census; in 1960 two villages of Fazilka tehsil transferred to Pakistan): https://en.wikipedia.org/wiki/Firozpur_district",
  "Wikipedia, Firozpur Cantonment (one of the largest cantonments until World War II): https://en.wikipedia.org/wiki/Firozpur_Cantonment",
  "Wikipedia, Hussainiwala (Hussainiwala Headworks, start of the Ganga Canal irrigating Sri Ganganagar and Hanumangarh; 10 km from Ferozepur; named after Pir Ghulam Hussaini (tomb in the BSF compound) by one account, Ganda Singh Wala after a Sikh soldier; closed crossing; ceremony every day at 6 pm since 1970, mostly local Punjabis who smile, wave and cheer each other's guards): https://en.wikipedia.org/wiki/Hussainiwala",
  "Wikipedia, Ganga Singh (born 13 October 1880; Bikaner Camel Corps; Versailles; built the Ganga Canal in the 1920s bringing Sutlej water from Ferozepur District; Sikh settlers; died 2 February 1943): https://en.wikipedia.org/wiki/Ganga_Singh",
  "Wikipedia, Sadul Singh of Bikaner (succeeded 1943; among the first princes to accede to India, on 7 August 1947): https://en.wikipedia.org/wiki/Sadul_Singh_of_Bikaner",
  "Wikipedia, Rawalpindi massacres (March 1947, 7,000-8,000 Sikhs and Hindus killed, 80,000 fled by the end of April): https://en.wikipedia.org/wiki/Rawalpindi_massacres",
  "Wikipedia, Louis Mountbatten, 1st Earl Mountbatten of Burma (uncle of Prince Philip; brought the date forward from June 1948 to 15 August 1947; Governor-General of India; First Sea Lord, Chief of the Defence Staff until 1965): https://en.wikipedia.org/wiki/Louis_Mountbatten,_1st_Earl_Mountbatten_of_Burma",
  "Wikipedia, Rashtrapati Bhavan (Nehru took the oath of office from Mountbatten at 8.30 am on 15 August 1947): https://en.wikipedia.org/wiki/Rashtrapati_Bhavan",
  "Wikipedia, Muhammad Zafarullah Khan (represented the Muslim League before the Radcliffe Commission in July 1947; Pakistan's first foreign minister; president of the International Court of Justice): https://en.wikipedia.org/wiki/Muhammad_Zafarullah_Khan",
  "Wikipedia, Mehr Chand Mahajan (Congress nominee on the Radcliffe Commission; later the third Chief Justice of India): https://en.wikipedia.org/wiki/Mehr_Chand_Mahajan",
  "Wikipedia, Muhammad Munir (with Din Muhammad, represented the Muslim League on the Punjab Boundary Commission; Chief Justice of Pakistan 1954-1960): https://en.wikipedia.org/wiki/Muhammad_Munir_(judge)",
  "Wikipedia, Indus Waters Treaty (signed in Karachi on 19 September 1960 by Nehru and Ayub Khan; India's contribution of £62,060,000; eastern rivers Sutlej, Beas, Ravi to India; western rivers to Pakistan): https://en.wikipedia.org/wiki/Indus_Waters_Treaty",
  "Wikipedia, Bhagat Singh (hanged on 23 March 1931 at 7:30 pm in Lahore jail; secretly cremated outside Ganda Singh Wala; National Martyrs Memorial built on the cremation spot in 1968): https://en.wikipedia.org/wiki/Bhagat_Singh",
  "Wikipedia, Vallabhbhai Patel (organised relief, refugee camps, visited border areas with Pakistani leaders): https://en.wikipedia.org/wiki/Vallabhbhai_Patel",
  "Wikipedia, Partition of India (reference: 'Partitioning India over lunch, Memoirs of a British civil servant Christopher Beaumont', BBC News, 10 August 2007): https://en.wikipedia.org/wiki/Partition_of_India"],
 "thumb": {"scene": "relief", "dread": 1, "graves": 0, "seed": 47, "topic": "PUNJAB · AUGUST 1947",
           "map": {"era": "1945", "center": [74.2, 30.8], "scale": 9000, "cx": 0.5, "cy": 0.5, "hl": [{"names": ["Pakistan"], "color": "#1f8a3a"}, {"names": ["India"], "color": "#e8141c"}]},
           "layout": "circled", "anchor": {"portrait": "smoke/portraits/radcliffe.png"}, "hidden": {"portrait": "smoke/portraits/mountbatten.png"}, "hook": ["HE MOVED IT?"], "hi": "MOVED"},
 "abTest": [{"title": "Did Mountbatten Move the Border?", "thumb": {}},
            {"title": "The Secretary Who Saw the Map Change", "thumb": {"layout": "spotlight", "anchor": {"portrait": "smoke/portraits/jinnah.png"}, "hidden": {"portrait": "smoke/portraits/radcliffe.png"}, "hook": ["5 WEEKS", "TO SPLIT"], "hi": "SPLIT"}},
            {"title": "Did Mountbatten Move the Border?", "thumb": {"layout": "dossier", "hidden": {"portrait": "smoke/portraits/radcliffe.png"}, "hook": ["HE BURNED", "THE PAPERS"], "hi": "BURNED", "caption": "Sir Cyril Radcliffe", "stamp": "UNTOLD STORY"}}],
 "shortsNote": "Shorts are separate 'Do you know' stories: sb-ferozepur-short1 (the border published two days after independence) and -short2 (a desert king's canal and Ferozepur).",
}
story["localizations"] = {
 "de": {"title": "Hat Mountbatten die Grenze verschoben?", "description": "16. August 1947, 17 Uhr: Die Führer Indiens und Pakistans bekommen zwei Stunden, um die Karte zu lesen, die den Punjab teilt. Ein Entwurf hatte Ferozepur und Zira Pakistan zugeschlagen. Die endgültige Linie gibt sie Indien. Der Richter verbrannte seine Papiere, der Vizekönig bestritt alles, und der Sekretär im Raum wartete sechzig Jahre, um einen Namen zu nennen.\n\nDie Radcliffe-Linie im Punjab von beiden Seiten: fünf Wochen für eine Grenze, Mountbattens Frist, der Kanal für Bikaner, der Entwurf für Gouverneur Jenkins, Gurdaspur, die Flüchtlinge und Christopher Beaumonts Urteil."},
 "es": {"title": "¿Movió Mountbatten la frontera?", "description": "16 de agosto de 1947, 5 de la tarde: los líderes de la India y Pakistán reciben dos horas para leer el mapa que divide el Punyab. Un borrador ponía Ferozepur y Zira en Pakistán. La línea final las pone en la India. El juez quemó sus papeles, el virrey lo negó todo y el secretario que estaba en la sala esperó sesenta años para dar un nombre.\n\nLa Línea Radcliffe en el Punyab desde los dos lados: cinco semanas para una frontera, el plazo de Mountbatten, el canal de Bikaner, el borrador enviado al gobernador Jenkins, Gurdaspur, los refugiados y el veredicto de Christopher Beaumont."},
 "fr": {"title": "Mountbatten a-t-il déplacé la frontière ?", "description": "16 août 1947, 17 heures : les dirigeants de l'Inde et du Pakistan ont deux heures pour lire la carte qui partage le Pendjab. Un brouillon plaçait Ferozepur et Zira au Pakistan. La ligne finale les donne à l'Inde. Le juge a brûlé ses papiers, le vice-roi a tout nié, et le secrétaire présent dans la pièce a attendu soixante ans pour donner un nom.\n\nLa ligne Radcliffe au Pendjab des deux côtés : cinq semaines pour une frontière, l'échéance de Mountbatten, le canal de Bikaner, le brouillon envoyé au gouverneur Jenkins, Gurdaspur, les réfugiés et le verdict de Christopher Beaumont."},
 "pt": {"title": "Mountbatten mudou a fronteira?", "description": "16 de agosto de 1947, 17h: os líderes da Índia e do Paquistão recebem duas horas para ler o mapa que divide o Punjab. Um rascunho colocava Ferozepur e Zira no Paquistão. A linha final as dá à Índia. O juiz queimou seus papéis, o vice-rei negou tudo, e o secretário que estava na sala esperou sessenta anos para dizer um nome.\n\nA Linha Radcliffe no Punjab dos dois lados: cinco semanas para uma fronteira, o prazo de Mountbatten, o canal de Bikaner, o rascunho enviado ao governador Jenkins, Gurdaspur, os refugiados e o veredito de Christopher Beaumont."}}

PH = {
 "radcliffe": ["File:Cyril-John-Radcliffe-1st-Viscount-Radcliffe.jpg", False],
 "awardmap": ["File:Map of Sir Cyril Radcliffe's award of August 1947 for the Punjab.jpg", True],
 "palam": ["File:Jawaharlal Nehru receiving Louis Mountbatten, Viceroy-designate, at Palam Airport, 22 March 1947.jpg", False],
 "lahoreriot": ["File:Lord and Lady Mountbatten visiting riot affected areas in Lahore in July 1947.jpg", False],
 "mbjinnah": ["File:Mountbatten Jinnah.jpg", False],
 "refugeetrain": ["File:A refugee train, Punjab, 1947.jpg", False],
 "columns": ["File:Columns of refugees from West Punjab.jpg", False],
 "registration": ["File:Registration of refugees from West Punjab.jpg", False],
 "enroute": ["File:Refugees en route to Pakistan;.jpg", False],
 "kotla": ["File:Kotla refugee camp.jpg", False],
 "hussainiwala": ["File:Hussainiwala-border.jpg", True],
 "martyrs": ["File:Statues of Bhagat Singh, Rajguru and Sukhdev at Hussainiwala National Martyrs Memorial.jpg", False],
 "sutlej": ["File:View of Sutlej in Ferozepur.jpg", True],
 "ferozedistrict": ["File:Map of Ferozepore district (including Faridkot State) of Punjab Province, British India, published in 'The Panjab, North-West Frontier Province and Kashmir' (1916).jpg", True],
 "gangasingh": ["File:Lt Gen Ganga Singh, Maharaja of Bikaner.jpg", False],
 "sadul": ["File:Portrait of Sir Sadul Singh Rathore.jpg", False],
 "zafrulla": ["File:Sir-Muhammad-Zafrulla-Khan.jpg", False],
 "lahorecourt": ["File:Photograph of the High Court Building, Lahore, Punjab, India, by Underwood & Underwood.jpg", True],
 "tryst": ["File:Jawaharlal Nehru delivering his \"tryst with destiny\" speech.jpg", False],
 "jinnah": ["File:Jinnah portrait.jpg", False],
 "nehrupatel": ["File:Patel, Nehru and Indira, New Delhi, Nov 1947.jpg", False],
 "nankana": ["File:Photograph captioned 'The Last Sikhs of Nankana Sahib, October 1947', showing two Sikhs guarding the entrance gateway (Darshani Deori) of Gurdwara Janam Asthan, Nankana Sahib.jpg", False],
 "saragarhi": ["File:Postcard photograph of the Saragarhi Memorial Gurdwara in Firozpur, ca.1920's.jpg", False],
 "meeting": ["File:Lord Mountbatten meets Nehru, Jinnah and other Leaders to plan Partition of India.jpg", False],
 "mountbatten45": ["File:Admiral Lord Louis Mountbatten, GCVO, KCB, DSO. (1945) (Art.IWM ART LD 5840).jpg", False]}
story["photos"] = PH
json.dump(story, open(OUT, 'w'), indent=1, ensure_ascii=False)
allb = [b for c in [story['intro']] + ch for b in c['beats']]
w = sum(len(b.get('say', '').split()) for b in allb); t = sum(1 for b in allb if 'talk' in b)
tw = sum(len(l['text'].split()) for b in allb for l in b.get('talk', []))
print('wrote', OUT, 'words', w, '+ talk', tw, 'talk beats', t, 'beats', len(allb), 'chapters', len(ch))

# ---------- the two "Do you know" Shorts (RUNBOOK 3b), each its own story, ending on the episode's question
def short(sid, title, beats, srcs):
    sh = {k: story[k] for k in ("brand", "narrator", "era", "musicEra", "places", "cast", "voices", "photos", "talkNote", "question")}
    sh.update({"balls": {}, "id": sid, "short": True, "film": True, "photosFrom": "sb-ferozepur", "title": title,
               "intro": {"mood": "tension", "beats": beats}, "chapters": [], "sources": srcs})
    json.dump(sh, open(os.path.join(os.path.dirname(OUT), sid + '.json'), 'w'), indent=1, ensure_ascii=False)
    print('wrote', sid, sum(len(b.get('say', '').split()) for b in beats), 'words')
SRC = story["sources"]
short("sb-ferozepur-short1", "Do You Know India and Pakistan Got Their BORDER After Independence? #shorts", [
 B("Do you know India and Pakistan became independent before anyone was told where the border between them was?",
   viceroy('day', NEH(0.32, 'hold', 1, prop='paper'), MB(0.52, 'idle', -1), JIN(0.72, 'hold', -1, prop='paper')), cam=MAP(74, 29, 2600)),
 B("The line was drawn by a British judge, Cyril Radcliffe, who had never been to India. He was given five weeks.",
   photo("radcliffe", "Sir Cyril Radcliffe", office('day', RAD(0.5, 'idle', 1), wall='#3a3e44'), focus=[0.5, 0.35]), [on("five", card=BIG("5 WEEKS"))]),
 B("The awards were ready by the twelfth of August. But the Viceroy, Lord Mountbatten, held the maps back, so as not to spoil the celebrations.",
   viceroy('night', MB(0.5, 'hold', 1, prop='paper'))),
 B("On the sixteenth, both sides got two hours to read it. On the seventeenth, the line was published. Two days after independence.",
   card("17 AUGUST 1947", "THE LINE IS PUBLISHED", "two days after independence", 170)),
 T([("MAN1", "So which country are we in?", "worried"), ("MAN2", "Nobody knows yet.")], street('day', crowd=20)),
 B("And around Ferozepur, a draft had put two areas in Pakistan. The final line put them in India. Was the Punjab line changed at the last minute? Yes or no, and why?",
   mapdesk(draw=(0.1, 1.6), alt=(2.0, 5.0))),
], [SRC[0], SRC[2]])
short("sb-ferozepur-short2", "Do You Know a Desert King's CANAL May Have Moved the India-Pakistan Border? #shorts", [
 B("Do you know a canal built for a desert kingdom may have moved the border between India and Pakistan?",
   headworks('day', canal=True, open=0.6), cam=MAP(74, 29.5, 9000)),
 B("In the 1920s, the Maharaja of Bikaner built a canal that took water from the Sutlej at Ferozepur, and carried it into the Thar desert.",
   photo("gangasingh", "Maharaja Ganga Singh of Bikaner", S('day', [{"type": "land", "kind": "sand", "y": 0.7, "depth": 0.5}, actors(A('maharaja', 0.5, 'hips', 1))]), focus=[0.5, 0.3])),
 B("In 1947, a draft of the new border put Ferozepur in Pakistan. Bikaner's tap would have been in another country.",
   mapdesk(draw=(0.2, 4.5), pencil=False)),
 T([("BIKOFF", "And what if they close the gates?", "worried"), ("BIKOFF2", "Then the desert comes back.")], office('day', wall='#6a4a30')),
 B("Bikaner joined India on the seventh of August. Days later, the final line put Ferozepur and its headworks in India.",
   mapdesk(draw=(0.2, 4.5), final=True)),
 B("Water, or a favour from the Viceroy? Was the Punjab line changed at the last minute? Yes or no, and why?",
   headworks('dusk', canal=True, open=0.4)),
], [SRC[7], SRC[0]])
