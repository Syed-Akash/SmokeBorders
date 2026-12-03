"""Builds studio/doc/stories/sb-cuban-missile.json (Smoke & Borders, written 3 Dec 2026) and its two "Do you know" Shorts.
Every fact is from a page opened that day (see the story's sources). Run: python3 tools/storyboard/cuban_missile.py"""
import json, os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'studio', 'doc', 'stories', 'sb-cuban-missile.json')
_seed = [400]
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

# ---- parts
def SEA(y=0.6, col=None): d = {"type": "sea", "y": y, "depth": 0.3}; (col and d.update(col=col)); return d
def WS(x=0.5, num=None, n=1, s=0.55, facing=1, y=0.64, **k): d = {"type": "warship", "x": x, "n": n, "s": s, "facing": facing, "y": y, "depth": 0.5}; (num and d.update(num=num)); d.update(k); return d
def SUB(**k): d = {"type": "sub", "depth": 0.55, "seed": sd()}; d.update(k); return d
def JET(kind='u2', x=0.5, y=0.3, s=0.5, facing=1, **k): d = {"type": "jet", "kind": kind, "x": x, "y": y, "s": s, "facing": facing, "depth": 0.45}; d.update(k); return d
def MIS(x=0.3, up=0, canvas=False, n=1, s=0.55, y=0.84, **k): d = {"type": "missile", "x": x, "up": up, "canvas": canvas, "n": n, "s": s, "y": y, "depth": 0.6}; d.update(k); return d
def PALMS(n=7, y=0.74, wind=0.15, h=380): return {"type": "palms", "n": n, "y": y, "wind": wind, "h": h, "seed": sd(), "depth": 0.4}
def HILLS(y=0.6, n=3): return {"type": "hills", "y": y, "n": n, "seed": sd(), "depth": 0.15}

# ---- places
def ocean(time, *parts, weather=None, fx=None, who=()):
    p = [SEA()] + list(parts) + ([actors(*who)] if who else [])
    return S(time, p, weather, fx)
def under(*bursts, x=0.5, s=0.8, facing=1, drive=None, lights=False):
    d = SUB(under=True, x=x, s=s, facing=facing, bursts=[list(b) for b in bursts])
    if drive: d["drive"] = drive
    return S('night', [d], clouds=0)
def surfaced(time, *extra, x=0.5, s=0.7, lights=False, num="B-59", fx=None):
    return S(time, [SEA(0.62)] + list(extra) + [SUB(x=x, s=s, y=0.66, lights=lights, num=num)], fx=fx)
def ctrl(*who, red=False, heat=True, shake=None, px=0.5):
    d = {"type": "subroom", "red": red, "heat": heat, "px": px, "depth": 0.3, "seed": sd(), "bunks": _seed[0] % 3 == 0, "tube": _seed[0] % 5 == 0}
    if shake: d["shake"] = shake
    return S('night', [d] + ([actors(*who)] if who else []), clouds=0)
def cabinet(time='day', *who, flag='us', wall='#5a6a7a', lamp=0, papers=4):
    p = [{"type": "room", "flag": flag, "window": 0.35, "night": time == 'night', "depth": 0.3, "seed": sd(), "wall": wall},
         {"type": "table", "lamp": lamp, "candles": 0, "papers": papers, "w": 1000, "depth": 0.6, "seed": sd()}]
    if who: p.append(actors(*who))
    return S(time, p)
def kremlin(time='day', *who, lamp=1):
    p = [{"type": "room", "flag": "red", "window": 0.3, "night": time == 'night', "depth": 0.3, "seed": sd(), "wall": '#6a3a30'},
         {"type": "table", "lamp": lamp, "candles": 0, "papers": 3, "w": 900, "depth": 0.6, "seed": sd()}]
    if who: p.append(actors(*who))
    return S(time, p)
def office(time='night', *who, wall='#4a4a46', lamp=1, papers=3, flag=None):
    p = [{"type": "room", "flag": flag, "window": 0.45, "night": time == 'night', "depth": 0.3, "seed": sd(), "wall": wall},
         {"type": "table", "lamp": lamp, "candles": 0, "papers": papers, "w": 760, "depth": 0.6, "seed": sd()}]
    if who: p.append(actors(*who))
    return S(time, p)
def hall(time='day', *who, n=40, wall='#5a6a72'):
    p = [{"type": "room", "flag": None, "window": 0, "night": False, "depth": 0.3, "seed": sd(), "wall": wall},
         {"type": "table", "lamp": 0, "candles": 0, "papers": 4, "w": 1200, "depth": 0.5, "seed": sd()}]
    if who: p.append(actors(*who))
    if n: p.append({"type": "crowd", "y": 1.05, "n": n, "hats": False, "depth": 0.9})
    return S(time, p)
def cuba(time, *parts, who=(), weather=None, fx=None, palms=True):
    p = [HILLS(0.58, 2), {"type": "land", "kind": "grass", "y": 0.72, "depth": 0.6}] + ([PALMS()] if palms else []) + list(parts) + ([actors(*who)] if who else [])
    return S(time, p, weather, fx)
def sky(time, *jets, ground='sea', fx=None):
    g = [SEA(0.82)] if ground == 'sea' else [HILLS(0.8, 2), {"type": "land", "kind": "grass", "y": 0.86, "depth": 0.6}]
    return S(time, g + list(jets), fx=fx)
def port(time, *who, cargo=True, weather=None, n=1):
    p = [{"type": "town", "y": 0.62, "n": 10, "gap": 170, "h": 150, "col": '#4a4a48', "depth": 0.25, "seed": sd()}, SEA(0.64),
         WS(0.55, s=0.5, cargo='canvas' if cargo else True, n=n, y=0.68), {"type": "land", "kind": "street", "y": 0.86, "depth": 0.7}]
    if who: p.append(actors(*who))
    return S(time, p, weather)
def beach(time, *who):
    return S(time, [SEA(0.6), {"type": "land", "kind": "sand", "y": 0.74, "depth": 0.6}] + ([actors(*who)] if who else []))

intro = [
 B("Saturday, the twenty seventh of October 1962. Somewhere under the sea, east of Cuba.",
   card("27 OCT 1962", "THE SARGASSO SEA", "Saturday, Black Saturday", 170), [on("Cuba", sfx="tension")], date="27 OCTOBER 1962"),
 B("Above the water, the American president, John F. Kennedy, is waiting to hear if the world will end this weekend. Below the water, nobody is waiting for anything. They think it already has.",
   photo("excomm", "President Kennedy with his advisers, October 1962", cabinet('day', A('whitehouse62', 0.5, 'think', 1))),
   [on("Kennedy", card=NAME("John F. Kennedy", "President of the United States")),
    on("Below", scene=under((1.0, 0.3, 0.3), x=0.5))]),
 B("A Soviet submarine called B-59 is hiding deep under the water. American warships are dropping explosives on it. The air inside is so hot, men are fainting at their posts.",
   ctrl(A('soviet_sub', 0.35, 'idle', 1, mood='sad'), A('soviet_sub', 0.62, 'hold', -1), red=True, shake=[1.5]),
   [on("explosives", scene=under((0.3, 0.35, 0.3), (1.4, 0.62, 0.22), x=0.48), sfx="braam"), on("fainting", scene=ctrl(A('soviet_sub', 0.45, 'think', 1, mood='sad'), red=True))]),
 B("They have not heard from Moscow for days. For all they know, the war has started without them.",
   ctrl(A('sub_officer', 0.5, 'think', 1), red=True, px=0.25)),
 T([("SAV", "Maybe the war has already started.", "angry"), ("SAV", "We're going to blast them now!", "angry"), ("SAV", "We will die, but we will sink them all.", "angry")],
   ctrl(red=True, shake=[0.5])),
 B("On board is one torpedo with a nuclear warhead. About as strong as the bomb on Hiroshima. To fire it, three officers must agree.",
   card("1 TORPEDO", "≈ 15 KILOTONS", "about the Hiroshima bomb", 170),
   [on("three", scene=card("3 OFFICERS", "ALL MUST AGREE", "on board B-59", 170), sfx="riser")]),
 B("The captain says yes. The political officer says yes. The third man is called Vasili Arkhipov. He is thirty six years old. And almost nobody on Earth has heard of him.",
   photo("arkhipov", "Vasili Arkhipov", ctrl(A('sub_officer', 0.5, 'idle', 1, mood='calm'), red=True), focus=[0.5, 0.35]),
   [on("Arkhipov", card=NAME("Vasili Arkhipov", "chief of staff, Soviet submarine brigade")), on("thirty", card=BIG("AGED 36"))]),
 B("This is the Cuban Missile Crisis. Thirteen days in October 1962, when the United States and the Soviet Union came closer to nuclear war than ever before or since.",
   OFF, [on("United", hl=["United States"], color="#2a6ab0"), on("Soviet", hl=["USSR"], color="#c8102e"), on("Thirteen", card=BIG("13 DAYS"))], cam=MAP(-40, 40, 900)),
 B("We will tell it from both sides, minute by minute. And we will keep coming back to one question. What did the man in the submarine say... and why?",
   under(x=0.5, s=0.9), [on("question", sfx="braam", scene=ctrl(A('sub_officer', 0.5, 'think', 1), red=True, px=0.8))]),
 {"do": [{"logo": 1}], "pause": 3.6},
]

ch = []
ch.append({"title": "A Hedgehog in the Trousers", "years": "1961–1962", "mood": "uneasy", "beats": [
 B("To understand a submarine in the Caribbean, start eighteen months earlier, on a beach in Cuba. April 1961.",
   beach('dawn'), date="APRIL 1961"),
 B("About fourteen hundred Cuban exiles, trained and paid for by the CIA, land at the Bay of Pigs to overthrow Fidel Castro.",
   photo("bayofpigs", "Captured invaders, Bay of Pigs, April 1961", beach('day', A('cuban_militia', 0.4, 'rifle', 1), A('cuban_militia', 0.6, 'rifle', -1))),
   [on("fourteen", scene=card("≈ 1,400", "EXILES LAND", "Bay of Pigs, 17 April 1961", 170)), on("Castro", card=NAME("Fidel Castro", "Prime Minister of Cuba"))]),
 B("Kennedy, the new president, refuses to send more air support. The invasion is crushed in three days.",
   cabinet('day', A('whitehouse62', 0.45, 'cross', 1, spec={"hair": "#8a5a32"})), [on("three", card=BIG("CRUSHED IN 3 DAYS"))]),
 B("About twelve hundred men are captured. Castro later swaps them back to the Americans, for fifty three million dollars in food and medicine.",
   cuba('day', who=(A('cuban_militia', 0.3, 'rifle', 1), A('refugee', 0.55, 'idle', -1, mood='sad'), A('refugee', 0.7, 'idle', -1, mood='sad'))),
   [on("fifty", scene=card("$53,000,000", "IN FOOD AND MEDICINE", "the price of 1,113 prisoners", 170))]),
 T([("EXILE", "So we were traded for medicine?"), ("EXILE2", "Better than a cell.", "sad")], cuba('day', palms=False)),
 B("Former president Eisenhower warns Kennedy that this failure will embolden the Soviets to do something they would otherwise not do.",
   office('day', A('politician', 0.4, 'point', 1, spec={"hair": "#d8d3cb"}), A('whitehouse62', 0.62, 'think', -1, spec={"hair": "#8a5a32"}), wall='#4a5a6a')),
 B("After the Bay of Pigs, the Americans do not stop. A secret campaign of sabotage against Cuba begins, called Operation Mongoose. Cuba expects a second invasion. So does Moscow.",
   cuba('night', who=(A('cuban_militia', 0.5, 'rifle', 1),), fx=["smoke"]),
   [on("Mongoose", scene=doc("letter", "Operation Mongoose, 1962 (in short)", ["Sabotage inside Cuba.", "Guerrilla operations: August, September.", "Hoped-for revolt: October."], hl=2))]),
 B("Now the other side. Moscow's leader, Nikita Khrushchev, has his own fear. In 1961 and 1962, the Americans put Jupiter nuclear missiles in Italy, and in Turkey. Right on the Soviet border.",
   photo("jupiter", "A Jupiter missile on its launch pad", S('day', [HILLS(0.62, 2), {"type": "land", "kind": "grass", "y": 0.78, "depth": 0.6}, MIS(0.45, up=1, s=0.5)])),
   [on("Khrushchev", scene=photo("khrushchev", "Nikita Khrushchev, 1962", kremlin('day', A('kremlin62', 0.5, 'hips', 1))), card=NAME("Nikita Khrushchev", "leader of the Soviet Union")),
    on("Turkey", scene=OFF, hl=["Turkey", "Italy"], color="#2a6ab0", cam=MAP(32, 42, 2600))]),
 B("April 1962. Khrushchev walks on a Black Sea beach with his defence minister. They talk about the Jupiters in Turkey, which could reach the Soviet Union in about ten minutes.",
   beach('day', A('kremlin62', 0.4, 'point', 1), A('soviet_officer', 0.6, 'idle', -1)),
   [on("ten", scene=card("≈ 10 MINUTES", "TURKEY TO THE USSR", "Jupiter missile flight time", 170))], date="APRIL 1962"),
 B("And the numbers are worse than anyone in Moscow admits. The Americans have about twenty seven thousand nuclear warheads. The Soviets, about thirty six hundred.",
   card("27,000 vs 3,600", "NUCLEAR WARHEADS", "USA vs USSR, 1962", 170), [on("thirty", card=BIG("MORE THAN 7 TO 1"))]),
 B("Khrushchev has boasted that his factories make missiles like sausages. They do not. So he has an idea. Put Soviet missiles in Cuba, just across the water from Florida.",
   kremlin('day', A('kremlin62', 0.45, 'toast', 1)),
   [on("Cuba", scene=OFF, hl=["Cuba"], color="#c8102e", pin="Havana", cam=MAP(-80, 25, 3000))]),
 T([("KHRU", "We will put one of our hedgehogs", "happy"), ("KHRU", "down the Americans' trousers.", "happy")], kremlin('day')),
 B("He has also met Kennedy, at a summit in Vienna in 1961. One Soviet aide calls the president too young, too intellectual, and too weak.",
   photo("vienna", "Kennedy and Khrushchev in Vienna, June 1961", office('day', A('whitehouse62', 0.4, 'idle', 1, spec={"hair": "#8a5a32"}), A('kremlin62', 0.6, 'point', -1))),
   [on("weak", card=BIG("\"TOO WEAK\""))]),
 B("Khrushchev tells his son what Kennedy will do about missiles in Cuba. He will make a fuss, make more of a fuss, and then agree. Hold on to that sentence.",
   doc("letter", "Khrushchev, to his son Sergei", ["\"He would make a fuss,", "make more of a fuss,", "and then agree.\""], hl=2), [on("sentence", sfx="braam")]),
]})

ch.append({"title": "Ski Boots for the Tropics", "years": "May–September 1962", "mood": "tension", "beats": [
 B("May 1962. The plan is written by hand. Not even a secretary may type it. Only five officers on the Soviet General Staff know the details.",
   kremlin('night', A('soviet_officer', 0.45, 'hold', 1, prop='paper'), lamp=1),
   [on("five", card=BIG("5 OFFICERS KNEW"))], date="MAY 1962"),
 B("Its code name is Anadyr. That is a river in the frozen far north east of Russia, on the Bering Sea. If an American spy hears the word, he will look in the wrong place, at the other end of the world.",
   doc("telegram", "Code name", ["OPERATION ANADYR"], hl=0),
   [on("river", scene=OFF, pin="Anadyr", cam=MAP(177, 64.7, 3500)), on("wrong", scene=S('day', [HILLS(0.6, 3), {"type": "land", "kind": "snow", "y": 0.72, "depth": 0.6}], weather='snow'))]),
 B("The soldiers are fooled too. They are told they are going somewhere cold, and handed ski boots and fleece lined parkas.",
   port('dusk', A('soviet_civvy62', 0.35, 'hold', 1, prop='paper'), A('soviet_civvy62', 0.55, 'idle', -1, spec={"hair": "#4a3626"}), cargo=False)),
 T([("SOLD", "Ski boots. So, Siberia?"), ("SOLD2", "Or the Arctic."), ("SOLD", "Then why is it getting warmer every day?", "worried")], port('dusk', cargo=False)),
 B("Eighty six ships make a hundred and eighty trips. Missiles ride under metal sheets, with farm machinery stacked on deck. The men may only go up at night.",
   port('night', cargo=True, n=2), [on("Eighty", scene=card("86 SHIPS", "180 VOYAGES", "Operation Anadyr, 1962", 170)),
                                     on("night", scene=ocean('night', WS(0.5, s=0.45, cargo='canvas', y=0.66), who=(A('soviet_civvy62', 0.5, 'idle', 1, h=0.3, y=0.6),)))]),
 B("Each captain gets a sealed envelope from a KGB officer on board. He may open it only at sea. Inside, one word. Cuba.",
   office('night', A('sub_officer', 0.4, 'hold', 1, prop='paper'), A('soviet_civvy62', 0.62, 'idle', -1, spec={"coat": "#3a3a3a"}), wall='#3a3e44'),
   [on("Cuba", scene=doc("letter", "Sealed orders, opened at sea (in short)", ["Destination:", "CUBA"], hl=1))]),
 B("In the end, about forty three thousand Soviet troops arrive. They wear civilian clothes. Moscow says they are farm advisers.",
   cuba('day', who=(A('soviet_civvy62', 0.3, 'dig', 1, prop='shovel'), A('soviet_civvy62', 0.5, 'hold', 1), A('soviet_civvy62', 0.72, 'idle', -1, spec={"hair": "#3b2a1a"}))),
   [on("forty", scene=card("≈ 43,000", "SOVIET TROOPS", "in civilian clothes", 170))]),
 B("A Soviet marshal had promised that palm trees would hide the missiles. Palm trees are thin. Missiles are not.",
   cuba('day', MIS(0.35, canvas=True, s=0.6), who=(A('soviet_civvy62', 0.7, 'shrug', -1),))),
 T([("SOLD2", "The marshal said the palms would hide it."), ("SOLD", "Which palm? That one?", "worried"), ("SOLD2", "Stand closer to it.")],
   cuba('day', MIS(0.4, canvas=True, s=0.5))),
 B("The tropics fight back. Fuses fail. Metal rusts. Generators black out. On the night of the eighth of September, the first R-12 missiles arrive. Each can carry a warhead of about a megaton.",
   cuba('night', MIS(0.3, canvas=True, s=0.55, y=0.86), weather='rain'),
   [on("eighth", card=BIG("8 SEPTEMBER: FIRST MISSILES")), on("megaton", scene=card("1 MEGATON", "PER WARHEAD", "the R-12, range 2,000 km", 170))], date="8 SEPTEMBER 1962"),
 B("And the lies are just as careful. On the seventh of September, the Soviet ambassador in Washington, Anatoly Dobrynin, promises the Americans: only defensive weapons are going to Cuba.",
   office('day', A('kremlin62', 0.42, 'idle', 1, spec={"hair": "#3a3028", "glasses": 1}), A('whitehouse62', 0.62, 'think', -1, spec={"hair": "#a8a49a"}), wall='#5a5a6a'),
   [on("Dobrynin", card=NAME("Anatoly Dobrynin", "Soviet ambassador in Washington"))]),
]})

ch.append({"title": "The Man From K-19", "years": "1961 & 1 October 1962", "mood": "uneasy", "beats": [
 B("Monday, the first of October 1962, at night. Four Soviet submarines slip out of their base on the Kola Peninsula, in the Arctic.",
   S('night', [HILLS(0.56, 2), SEA(0.62), SUB(x=0.6, s=0.45, y=0.66, num="B-59")], weather='snow'),
   [on("Kola", pin="Murmansk", scene=OFF, cam=MAP(20, 62, 2200))], date="1 OCTOBER 1962"),
 B("B-4, B-36, B-130, and the flagship, B-59. Foxtrot class, diesel and batteries. Their crews were told they are the best in the world.",
   photo("b59", "B-59, a Foxtrot-class submarine, October 1962", surfaced('day', num="B-59"), move='left'),
   [on("Foxtrot", card=NAME("B-59", "Soviet Foxtrot-class submarine"))]),
 B("Each carries twenty two torpedoes. One of them has a nuclear warhead. Their destination is the Cuban port of Mariel, where Moscow wants a naval base.",
   card("22 TORPEDOES", "1 NUCLEAR", "on each submarine", 170),
   [on("Mariel", scene=doc("letter", "Orders for the brigade (in short)", ["Destination: Mariel, Cuba.", "A Soviet naval base.", "Special weapon: on board."], hl=2))]),
 B("Riding on B-59 is the brigade's chief of staff, Vasili Arkhipov. Because he is aboard, this one boat needs three signatures to fire. On the others, two are enough.",
   ctrl(A('sub_officer', 0.38, 'idle', 1), A('sub_officer', 0.62, 'hold', -1, prop='paper', spec={"hair": "#2a1d12"})),
   [on("three", card=BIG("B-59: 3 SIGNATURES")), on("two", card=BIG("THE OTHERS: 2"))]),
 B("To know why the others listen to Arkhipov, go back one year. July 1961. He is second in command of a brand new nuclear missile submarine, K-19, south east of Greenland.",
   S('day', [SEA(0.6), SUB(x=0.5, s=0.6, y=0.66, num="K-19")], weather='fog'), [on("K-19", card=BIG("K-19, JULY 1961"))], date="JULY 1961"),
 B("The reactor's cooling system leaks. The radio is dead. There is no backup.",
   ctrl(A('sub_officer', 0.45, 'idle', 1, mood='shock'), red=True, heat=True, shake=[0.6])),
 B("Seven engineers go into the reactor section and build a new cooling line with their own hands. They stop a meltdown.",
   ctrl(A('soviet_sub', 0.35, 'dig', 1), A('soviet_sub', 0.55, 'dig', 1), A('soviet_sub', 0.72, 'hold', -1), red=True, px=0.85),
   [on("Seven", card=BIG("7 ENGINEERS"))]),
 B("All seven, and their officer, die of radiation within a month. Within two years, fifteen more of the crew are dead. Arkhipov is exposed too.",
   S('dusk', [SEA(0.62), {"type": "graves", "rows": 2, "n": 8, "y": 0.8, "col": "#a8a294", "depth": 0.7}]),
   [on("fifteen", card=BIG("15 MORE"))], pause=1.0),
 B("So when this quiet, polite man says no, the men around him know he has already seen what a broken reactor does to a human body.",
   ctrl(A('sub_officer', 0.5, 'think', 1, mood='calm'))),
 B("The four submarines head south, into the Atlantic, toward Cuba. They do not know they are sailing into the middle of the crisis.",
   under(x=0.5, s=0.7, drive=[0.2, 0.8, 0, 8])),
]})

ch.append({"title": "The Photo Gap", "years": "August – 14 October 1962", "mood": "tension", "beats": [
 B("Now the American side. In August, the head of the CIA, John McCone, has a hunch. Why would Moscow send anti aircraft missiles to Cuba, unless there is something to protect?",
   office('day', A('whitehouse62', 0.45, 'think', 1, spec={"hair": "#e8e4dc", "glasses": 1}), wall='#4a5a5a'),
   [on("McCone", card=NAME("John McCone", "director of the CIA")), on("anti", scene=photo("sa2", "An S-75 (SA-2) anti-aircraft missile", cuba('day', MIS(0.45, up=0.6, s=0.4))))]),
 B("On the tenth of August, he writes to Kennedy. The Soviets, he guesses, are getting ready to bring in ballistic missiles.",
   doc("letter", "McCone to the President, 10 August 1962 (in short)", ["The Soviets may be preparing", "to bring ballistic missiles", "into Cuba."], hl=2)),
 B("Then, the American spy planes stop looking. In late August, a U-2 strays over a Soviet island by mistake. In September, a Taiwanese U-2 is shot down over China.",
   sky('day', JET('u2', 0.5, 0.35, 0.5, drive=[0.1, 0.9, 0, 8], trail=True)),
   [on("China", scene=sky('day', JET('u2', 0.5, 0.3, 0.45, hit=1.2, missile=0.0)))]),
 B("So on the tenth of September, two of Kennedy's top men limit the flights over Cuba. For five weeks, nobody photographs the middle of the island. Historians call it the Photo Gap.",
   card("5 WEEKS", "THE PHOTO GAP", "10 September – 14 October 1962", 170)),
 B("Meanwhile, hundreds of reports reach Miami from Cubans who have seen strange things. Most are nonsense. Five are not.",
   S('day', [{"type": "city", "y": 0.74, "n": 8, "h": 220, "seed": 12, "depth": 0.35}, PALMS(6, 0.78), {"type": "land", "kind": "street", "y": 0.82, "depth": 0.6},
             actors(A('clerk', 0.4, 'hold', 1, prop='paper'), A('refugee', 0.6, 'point', -1))])),
 B("Five reports describe huge trucks, at night, carrying long objects under canvas. Too long to turn a corner in a village street. They have to back up, and try again.",
   cuba('night', MIS(0.4, canvas=True, s=0.55, y=0.86), {"type": "houses", "y": 0.78, "n": 5, "night": True, "seed": 3, "depth": 0.45}, palms=False)),
 T([("DRIVER", "Back up. Back up!"), ("DRIVER2", "It's a farm tractor, remember?"), ("DRIVER", "A farm tractor that long?", "worried")],
   cuba('night', palms=False)),
 B("Sunday, the fourteenth of October. A U-2 piloted by Major Richard Heyser flies over western Cuba and takes nine hundred and twenty eight pictures.",
   photo("u2plane", "A U-2 spy plane", sky('day', JET('u2', 0.5, 0.35, 0.6, drive=[0.2, 0.8, 0, 9]))), [on("nine", card=BIG("928 PHOTOS"))], date="14 OCTOBER 1962"),
 B("Near a town called San Cristóbal, the camera catches something that is not a farm.",
   photo("u2photo", "U-2 photo of a missile site, San Cristóbal, October 1962", cuba('day', MIS(0.4, canvas=True)), move='in', focus=[0.5, 0.5],
         mark={"x": 0.5, "y": 0.5, "r": 0.14, "label": "missile site"}), [on("San", pin="San Cristóbal")]),
]})

ch.append({"title": "The Tapes in the Cabinet Room", "years": "15–21 October 1962", "mood": "tension", "beats": [
 B("Monday, the fifteenth. CIA photo analysts spend the day over the film. By the evening they are sure. Medium range ballistic missiles. In Cuba.",
   office('day', A('clerk', 0.4, 'hold', 1, prop='paper'), A('clerk', 0.62, 'point', -1, spec={"glasses": 0}), lamp=1, papers=6),
   [on("ballistic", scene=photo("u2image", "Missile site photo, annotated by US analysts", office('day', A('clerk', 0.5, 'point', 1)), move='out'))], date="15 OCTOBER 1962"),
 B("At half past eight that night, Kennedy's security adviser, McGeorge Bundy, is told. He decides to let the president sleep.",
   office('night', A('whitehouse62', 0.5, 'think', 1, spec={"glasses": 1, "hair": "#8a8478"}), lamp=1), [on("half", card=BIG("20:30: WAIT TILL MORNING"))]),
 T([("AIDE", "Shall we wake the president?"), ("AIDE2", "Mr Bundy says: in the morning.")], office('night', lamp=1)),
 B("Tuesday, the sixteenth of October, the morning. Bundy shows Kennedy the photographs. This is day one of the thirteen days.",
   card("DAY 1", "THE WHITE HOUSE", "Tuesday, 16 October 1962", 170), date="16 OCTOBER 1962"),
 B("That evening, Kennedy gathers his closest advisers in the Cabinet Room. It will be called the Executive Committee, ExComm. And without telling them, he switches on a hidden tape recorder.",
   cabinet('night', A('whitehouse62', 0.35, 'idle', 1, spec={"hair": "#8a5a32"}), A('whitehouse62', 0.55, 'think', -1, spec={"glasses": 1}), A('us_officer', 0.75, 'point', -1)),
   [on("recorder", scene=office('night', lamp=1, papers=1), sfx="tension")]),
 B("The generals have one answer. All of the Joint Chiefs of Staff want bombing, then invasion. They believe the Soviets will not dare to stop them.",
   photo("lemay", "General Curtis LeMay, October 1962", cabinet('day', A('us_officer', 0.5, 'point', 1))),
   [on("invasion", card=BIG("BOMB, THEN INVADE"))]),
 B("Kennedy is not so sure. He says so, on his own tapes.",
   cabinet('day', A('whitehouse62', 0.5, 'think', 1, spec={"hair": "#8a5a32"}))),
 T([("JFK", "They can't permit us to take out their missiles,"), ("JFK", "kill a lot of Russians, and then do nothing."), ("JFK", "If they don't take action in Cuba, they certainly will in Berlin.")],
   cabinet('night')),
 B("The defence secretary, Robert McNamara, does the arithmetic. America has about five thousand strategic warheads. Moscow, about three hundred. Forty more in Cuba change little.",
   photo("mcnamara", "Robert McNamara with President Kennedy", cabinet('day', A('whitehouse62', 0.5, 'point', 1, spec={"glasses": 1, "hair": "#3a2a1a"}))),
   [on("McNamara", card=NAME("Robert McNamara", "Secretary of Defense")), on("five", scene=card("5,000 vs 300", "STRATEGIC WARHEADS", "McNamara's count, October 1962", 170))]),
 B("But Kennedy had promised Americans, a month before, that if Cuba could attack the United States, he would act. Now it is about appearances. And appearances, he says later, contribute to reality.",
   doc("letter", "Kennedy, after the crisis", ["\"It would have appeared to,", "and appearances", "contribute to reality.\""], hl=2)),
 B("Thursday, the eighteenth. The Soviet foreign minister, Andrei Gromyko, meets Kennedy. He says the weapons in Cuba are only defensive. Kennedy already knows. He says nothing.",
   photo("gromyko", "Andrei Gromyko, October 1962", office('day', A('kremlin62', 0.4, 'idle', 1, spec={"hair": "#2a1d12"}), A('whitehouse62', 0.62, 'cross', -1, spec={"hair": "#8a5a32"}), flag='us')),
   [on("Gromyko", card=NAME("Andrei Gromyko", "Soviet foreign minister"))], date="18 OCTOBER 1962"),
 T([("GROM", "Our weapons in Cuba are defensive only.")], office('day', flag='us')),
 B("Six options are on the table. Do nothing. Talk. A secret warning to Castro. Invade. Bomb. Or blockade. By Friday afternoon, most of the room has moved to the blockade.",
   doc("letter", "ExComm's options, 16–21 October", ["Do nothing", "Diplomacy", "A secret approach to Castro", "Invasion", "Air strike", "Blockade"], hl=5)),
]})

ch.append({"title": "Quarantine", "years": "22–23 October 1962", "mood": "war", "beats": [
 B("But a blockade is an act of war. So the lawyers find a softer word. Quarantine.",
   doc("letter", "The word", ["Blockade = an act of war", "\"Quarantine\" = ..."], hl=1)),
 B("Monday, the twenty second of October. Five in the afternoon. Kennedy briefs the leaders of Congress. They do not like a blockade. They want something stronger.",
   cabinet('day', A('politician', 0.35, 'point', 1), A('politician', 0.55, 'hips', 1, spec={"hair": "#d8d3cb"}), A('whitehouse62', 0.75, 'cross', -1, spec={"hair": "#8a5a32"})),
   [on("Five", card=BIG("17:00"))], date="22 OCTOBER 1962"),
 B("Seven p.m. Every American television network. The president speaks.",
   card("19:00", "WASHINGTON", "Monday, 22 October 1962", 170)),
 T([("JFK", "Any nuclear missile launched from Cuba..."), ("JFK", "...as an attack by the Soviet Union on the United States,"), ("JFK", "requiring a full retaliatory response upon the Soviet Union.")],
   office('night', flag='us', lamp=1)),
 B("He announces the quarantine. Every ship bound for Cuba, carrying offensive weapons, will be turned back. As he speaks, American forces around the world go to DEFCON 3.",
   S('day', [SEA(0.62), WS(0.6, num="DD", n=3, s=0.45)]),
   [on("DEFCON", scene=card("DEFCON 3", "US FORCES WORLDWIDE", "22 October 1962, during the speech", 170))]),
 B("Somewhere in the Sargasso Sea, B-59's radio men pick up the speech. They hear the American president warn of thermonuclear war.",
   ctrl(A('soviet_sub', 0.4, 'hold', 1), A('sub_officer', 0.62, 'think', -1)), [on("thermonuclear", sfx="riser")]),
 T([("RADIO", "Comrade officer. The American president."), ("OFFICER2", "What does he say?"), ("RADIO", "Blockade. And something about nuclear war.", "worried")],
   ctrl()),
 B("The next day, the twenty third, Kennedy signs the quarantine order.",
   photo("quarantine", "Kennedy signs the quarantine proclamation, 23 October 1962", office('day', A('whitehouse62', 0.5, 'hold', 1, prop='paper'), flag='us')), date="23 OCTOBER 1962"),
 B("Then something goes wrong under the sea. B-130's diesel engines break down, all three of them. It has to surface, in plain sight. Now the Americans know Soviet submarines are out there.",
   surfaced('day', WS(0.15, num="DD", s=0.35), x=0.6, num="B-130"),
   [on("three", card=BIG("ALL 3 ENGINES DEAD"))]),
 B("The US Navy turns to the hunt. More than two hundred warships. About two hundred aircraft. Four carrier groups. Eighty five percent of its anti submarine forces in the Atlantic.",
   S('day', [SEA(0.6), WS(0.3, carrier=True, s=0.45), WS(0.8, num="DD", n=2, s=0.35, facing=-1), JET('fighter', 0.5, 0.25, 0.25, drive=[0.1, 0.9, 0, 6])]),
   [on("two", scene=card("200+ SHIPS", "≈ 200 AIRCRAFT", "hunting 4 submarines", 170)), on("Eighty", card=BIG("85%"))]),
 B("Their method has a name. Hunt to exhaustion. Find a diesel submarine, and stay on top of it until its batteries run out and it has to come up for air.",
   under(x=0.5, s=0.75), [on("exhaustion", card=BIG("HUNT TO EXHAUSTION"))]),
]})

ch.append({"title": "Eyeball to Eyeball", "years": "24–26 October 1962", "mood": "tension", "beats": [
 B("Wednesday, the twenty fourth of October. The quarantine begins. Soviet freighters are still steaming toward the line.",
   ocean('day', WS(0.3, s=0.45, cargo='canvas', y=0.66), WS(0.78, num="DD", s=0.4, facing=-1)), date="24 OCTOBER 1962"),
 B("From the air, American Navy planes follow them, and photograph every deck.",
   photo("neptune", "A US Navy patrol plane over a Soviet freighter, October 1962", ocean('day', WS(0.45, s=0.5, cargo='canvas', y=0.68), JET('bomber', 0.5, 0.25, 0.25, drive=[0.1, 0.9, 0, 7])), move='right')),
 B("In Rome, Pope John the Twenty Third sends a message to the Kremlin. We beg all governments, he writes, not to remain deaf to this cry of humanity.",
   doc("letter", "Pope John XXIII, 24 October 1962", ["\"We beg all governments", "not to remain deaf", "to this cry of humanity.\""], hl=2)),
 B("Then, the first sign. British listeners intercept a Soviet ship, the Kislovodsk, reporting its position. It is further north east than the day before. It has turned around.",
   office('night', A('clerk', 0.45, 'hold', 1, prop='paper'), A('clerk', 0.62, 'point', -1, spec={"glasses": 0}), lamp=1, wall='#3e4a4a'),
   [on("turned", scene=ocean('dusk', WS(0.5, s=0.45, cargo='canvas', y=0.66, facing=-1, drive=[0.6, 0.3, 0, 8])))]),
 B("Over the next day, more Soviet ships change course. Kennedy will later say fourteen ships turned back.",
   card("14 SHIPS", "TURNED BACK", "24–25 October 1962", 170)),
 T([("SONAR", "Sir, the freighter's turning."), ("OFFICER", "Turning where?"), ("SONAR", "Home, sir. It's going home.")],
   ocean('dusk', WS(0.4, num="DD", s=0.5))),
 B("But the ships that already reached Cuba have unloaded. And the missile sites keep working, day and night.",
   cuba('night', MIS(0.3, up=0.4, s=0.5), MIS(0.7, canvas=True, s=0.45), who=(A('soviet_civvy62', 0.5, 'dig', 1, prop='shovel'),))),
 B("That evening, Khrushchev answers. The American blockade, he says, is outright piracy. Soviet ships will ignore it.",
   kremlin('night', A('kremlin62', 0.45, 'point', 1, mood='angry')), [on("piracy", card=BIG("\"OUTRIGHT PIRACY\""))]),
 B("Thursday, the twenty fifth. The United Nations Security Council, New York. America's ambassador, Adlai Stevenson, faces the Soviet ambassador, Valerian Zorin, on live television.",
   photo("stevenson", "Adlai Stevenson at the UN Security Council, 25 October 1962", hall('day', A('whitehouse62', 0.45, 'point', 1, spec={"hair": "#d8d3cb"}))),
   [on("Stevenson", card=NAME("Adlai Stevenson", "US ambassador to the UN"))], date="25 OCTOBER 1962"),
 T([("STEV", "Don't wait for the translation!", "angry"), ("STEV", "Yes or no?", "angry"), ("ZORIN", "I am not in an American court of law."), ("STEV", "I am prepared to wait for my answer until hell freezes over.")],
   hall('day', n=30)),
 B("Then he shows the U-2 photographs, on big boards, to the whole world.",
   photo("stevenson", "The U-2 photographs at the UN", hall('day', n=50), move='out', focus=[0.3, 0.5])),
 B("At sea, the Americans let a Soviet tanker, the Bucharest, through. They are fairly sure it carries no weapons. The next day they stop and search a Lebanese freighter, the Marucla. Nothing. They let it go.",
   ocean('day', WS(0.35, s=0.5, cargo=True, y=0.68), WS(0.72, num="DD", s=0.45, facing=-1), who=(A('us_navy62', 0.5, 'hold', 1, prop='paper', h=0.3, y=0.62),))),
 B("And Strategic Air Command goes to DEFCON 2. For the only confirmed time in American history, B-52 bombers carrying nuclear weapons stay in the air around the clock. One in every eight of its fourteen hundred bombers is airborne at any moment.",
   sky('dusk', JET('bomber', 0.5, 0.35, 0.45, drive=[0.1, 0.9, 0, 8], trail=True)),
   [on("Strategic", card=BIG("DEFCON 2")), on("eight", scene=card("1 IN 8", "OF 1,436 BOMBERS", "airborne at any moment", 170))]),
 T([("PILOT", "Orbit point reached."), ("PILOT2", "How long do we circle?"), ("PILOT", "Until someone tells us to stop. Or to go.")],
   sky('night', JET('bomber', 0.5, 0.4, 0.4))),
 B("And on the other side? American officers later noticed something strange. The Soviet forces did not raise their alert at all. They froze in place.",
   S('day', [HILLS(0.6, 3), {"type": "land", "kind": "snow", "y": 0.74, "depth": 0.6}, MIS(0.5, canvas=True, s=0.5)], weather='snow')),
]})

ch.append({"title": "The Spy, the Reporter and the Long Letter", "years": "26 October 1962", "mood": "uneasy", "beats": [
 B("Friday, the twenty sixth. Morning. Kennedy tells ExComm he now thinks only an invasion will remove the missiles. He is talked into waiting. Low level spy flights over Cuba go from two a day to one every two hours.",
   cabinet('day', A('whitehouse62', 0.4, 'think', 1, spec={"hair": "#8a5a32"}), A('us_officer', 0.62, 'point', -1)),
   [on("invasion", card=BIG("ONLY AN INVASION?")), on("two", scene=sky('day', JET('fighter', 0.5, 0.45, 0.35, drive=[0.0, 1.0, 0, 3]), ground='land'))], date="26 OCTOBER 1962"),
 B("One p.m. In Washington, a television reporter for ABC News, John Scali, meets a Soviet embassy man called Alexander Fomin, at Fomin's request. Fomin is really the KGB's chief in Washington.",
   office('day', A('reporter', 0.4, 'idle', 1, spec={"female": 0, "hairStyle": "short", "hair": "#2a1d12", "glasses": 0}), A('kremlin62', 0.62, 'hold', -1, prop='cup', spec={"hair": "#3a3028"}), wall='#6a5a48', lamp=0),
   [on("Scali", card=NAME("John Scali", "ABC News")), on("KGB", card=NAME("\"Alexander Fomin\"", "really Alexander Feklisov, KGB"))]),
 T([("FOMIN", "War seems about to break out."), ("FOMIN", "Ask your high level friends."), ("SCALI", "Ask them what?")], office('day', wall='#6a5a48', lamp=0)),
 B("Fomin's idea: the Soviets take the missiles out, under United Nations eyes. In return, America promises never to invade Cuba.",
   doc("letter", "Fomin's offer (in short)", ["USSR: missiles out, under UN supervision.", "USA: a public promise", "not to invade Cuba."], hl=2)),
 B("Six p.m. A letter from Khrushchev starts to arrive at the State Department. In Moscow, it is two in the morning. It is so long it takes minutes just to come through, and more time to translate.",
   card("18:00", "WASHINGTON", "26 October · 02:00 in Moscow", 170),
   [on("long", scene=photo("letter", "A page of Khrushchev's letter to Kennedy", office('night', A('clerk', 0.5, 'hold', 1, prop='paper'), lamp=1), move='in'))]),
 B("Robert Kennedy, the president's brother, calls it very long and emotional. And in it is the same deal Fomin offered.",
   photo("rfk", "Robert F. Kennedy, Attorney General", cabinet('night', A('whitehouse62', 0.5, 'hold', 1, prop='paper'))),
   [on("Robert", card=NAME("Robert F. Kennedy", "Attorney General, the president's brother"))]),
 B("Khrushchev writes: you will declare that the United States will not invade Cuba. Then the need for our military specialists in Cuba will disappear.",
   doc("letter", "Khrushchev to Kennedy, 26 October 1962", ["\"You will declare that the United States", "will not invade Cuba...", "Then the necessity of the presence", "of our military specialists in Cuba", "will disappear.\""], hl=4)),
 T([("AIDE", "Is this real?"), ("AIDE2", "It's signed Khrushchev."), ("AIDE", "Then it's the best letter I've read all week.")], office('night', lamp=1, flag='us')),
 B("Years later it turns out Fomin was almost certainly acting without orders. But that night, his offer makes the letter look real.",
   office('night', A('kremlin62', 0.5, 'think', 1, spec={"hair": "#3a3028"}), wall='#3a3a3a')),
 B("Now the third side, the one nobody asked. In Havana, Fidel Castro is sure the invasion is coming. He orders his guns to fire at any American plane.",
   photo("castro_p", "Fidel Castro", cuba('day', who=(A('castro', 0.5, 'point', 1),))),
   [on("Castro", card=NAME("Fidel Castro", "Prime Minister of Cuba")), on("fire", scene=cuba('day', who=(A('cuban_militia', 0.4, 'aim', 1), A('cuban_militia', 0.62, 'aim', 1))))]),
 B("And he writes to Khrushchev. If the Americans invade, he says, that would be the moment to eliminate the danger forever. However harsh and terrible the solution.",
   doc("letter", "Castro to Khrushchev, 26 October 1962", ["\"...that would be the moment", "to eliminate such danger forever...", "however harsh and terrible", "the solution would be.\""], hl=1),
   [on("forever", sfx="braam")]),
 B("Historians call it the Armageddon Letter. Khrushchev receives it on Saturday.",
   card("SATURDAY", "27 OCTOBER 1962", "the Armageddon Letter arrives", 170)),
]})

ch.append({"title": "Black Saturday", "years": "27 October 1962, morning", "mood": "war", "beats": [
 B("Saturday, the twenty seventh of October. Six a.m. A CIA report: three of the four missile sites at San Cristóbal look fully operational. So do both sites at Sagua la Grande.",
   card("06:00", "WASHINGTON", "Saturday, 27 October 1962", 170),
   [on("operational", scene=cuba('dawn', MIS(0.3, up=1, s=0.45), MIS(0.62, up=1, s=0.45))), on("Sagua", pin="Sagua la Grande")], date="27 OCTOBER 1962"),
 B("Nine a.m. Radio Moscow reads a new message from Khrushchev. It is not the deal from last night. Now he wants more. Take your missiles out of Turkey, and we take ours out of Cuba.",
   kremlin('day', A('kremlin62', 0.45, 'point', 1)),
   [on("Turkey", scene=OFF, hl=["Turkey"], color="#2a6ab0", cam=MAP(30, 38, 2600))]),
 B("You are disturbed over Cuba, he writes, because it is ninety nine miles by sea from your coast. But you have placed missiles in Turkey, literally next to us.",
   doc("letter", "Khrushchev to Kennedy, 27 October 1962", ["\"...it is ninety-nine miles by sea", "from the coast of the United States...", "But... you have placed", "destructive missile weapons...", "in Italy and Turkey, literally next to us.\""], hl=4)),
 B("In the Cabinet Room, Kennedy sees the trap. The missiles in Turkey are not much use militarily. They are being removed anyway. And to the world, he says, this will look like a very fair trade.",
   cabinet('day', A('whitehouse62', 0.4, 'think', 1, spec={"hair": "#8a5a32"}), A('whitehouse62', 0.62, 'cross', -1, spec={"glasses": 1})),
   [on("fair", card=BIG("\"A VERY FAIR TRADE\""))]),
 T([("BUNDY", "The current threat to peace is not in Turkey."), ("BUNDY", "It is in Cuba.")], cabinet('day')),
 B("At almost the same time, over eastern Cuba, a lone U-2 is flying its route. The pilot is Major Rudolf Anderson, from Greenville, South Carolina.",
   photo("anderson", "Major Rudolf Anderson Jr., US Air Force", sky('day', JET('u2', 0.5, 0.3, 0.45, drive=[0.1, 0.8, 0, 8], trail=True), ground='land'), focus=[0.5, 0.35]),
   [on("Anderson", card=NAME("Maj. Rudolf Anderson Jr.", "U-2 pilot, aged 35"))]),
 B("He flew in Korea. He is his wing's top U-2 pilot, with over a thousand hours. This is his sixth mission over Cuba.",
   S('dawn', [{"type": "land", "kind": "street", "y": 0.8, "depth": 0.6}, JET('u2', 0.5, 0.72, 0.5), actors(A('us_pilot', 0.25, 'walk', 1, walk=[0.15, 0.35, 0, 5]))]),
   [on("thousand", card=BIG("1,000+ HOURS")), on("sixth", card=BIG("MISSION No. 6"))]),
 B("In Havana, two Soviet generals must decide what to do about him. They try to reach their commander, General Pliyev, for permission. He cannot be reached. So they decide themselves.",
   office('day', A('soviet_officer', 0.4, 'point', 1), A('soviet_officer', 0.62, 'think', -1, spec={"hair": "#5a4a3a"}), wall='#4a5040', lamp=1)),
 T([("GEN1", "Get Pliyev on the line."), ("GEN2", "He can't be reached."), ("GEN1", "Then it's us.", "worried")], office('day', wall='#4a5040', lamp=1)),
 B("Over the town of Banes, two S-75 missiles go up. One explodes near the plane. The fragments pierce his helmet and his pressure suit. Major Anderson is killed.",
   sky('day', JET('u2', 0.55, 0.28, 0.45, hit=2.0, missile=0.0), ground='land'),
   [on("Banes", pin="Banes"), on("killed", scene=photo("wreck", "Part of Anderson's U-2, on display in Havana", sky('dusk', ground='land')))], pause=1.2),
 B("Major Anderson is the only person killed by enemy fire in the whole crisis.",
   S('dusk', [HILLS(0.62, 2), {"type": "land", "kind": "grass", "y": 0.76, "depth": 0.6}, {"type": "flagpole", "flag": "us", "x": 0.5, "y": 0.78, "h": 380, "depth": 0.5}]), pause=0.8),
 B("And the same day, by accident, another U-2 wanders into Soviet airspace in the far east, for ninety minutes. Soviet MiGs scramble. American fighters go up to meet them, armed with nuclear air to air missiles.",
   photo("f102", "US F-102 interceptors, the type sent up that day", sky('day', JET('fighter', 0.4, 0.3, 0.3), JET('fighter', 0.6, 0.4, 0.3)), move='left'),
   [on("ninety", card=BIG("90 MINUTES OVER THE USSR")), on("nuclear", sfx="braam")]),
 B("Kennedy's men had agreed in advance. If a U-2 is shot down, there is no meeting. We simply attack. Now one is down. And they do not attack.",
   doc("letter", "Robert McNamara, forty years later", ["\"We agreed that if it was shot down", "we wouldn't meet, we'd simply attack...", "Fortunately, we changed our mind.\""], hl=2)),
 B("They do not know that Khrushchev had ordered his men never to shoot down a U-2. The generals in Havana broke his order. Each side is starting to lose control of its own people.",
   kremlin('day', A('kremlin62', 0.5, 'cross', 1, mood='angry'))),
 B("And that afternoon, under the sea east of Cuba, the Americans find B-59.",
   under((2.0, 0.4, 0.25), x=0.55), [on("B-59", sfx="riser")]),
]})

ch.append({"title": "Hunt to Exhaustion", "years": "27 October 1962, afternoon", "mood": "war", "beats": [
 B("They have been searching for three days. An aircraft carrier, the USS Randolph, and eleven destroyers, with sonar buoys dropped from planes.",
   S('day', [SEA(0.6), WS(0.35, carrier=True, s=0.5), WS(0.78, num="DD", n=3, s=0.35, facing=-1)]),
   [on("Randolph", card=NAME("USS Randolph", "aircraft carrier")), on("eleven", card=BIG("1 CARRIER + 11 DESTROYERS"))]),
 B("The destroyer USS Cony makes contact first. Then the Beale. Their orders: make any submarine come up and show itself.",
   ocean('day', WS(0.45, num="DD", s=0.55), who=(A('us_navy62', 0.5, 'point', 1, h=0.3, y=0.6),)),
   [on("Cony", card=NAME("USS Cony", "US Navy destroyer"))]),
 B("To say surface, they drop signalling depth charges. Practice charges, the size of hand grenades. Not meant to hurt anyone.",
   ocean('day', WS(0.5, num="DD", s=0.55), fx=["dust"]),
   [on("grenades", scene=under((0.2, 0.3, 0.25), (0.9, 0.6, 0.3), (1.6, 0.45, 0.2), x=0.5))]),
 T([("SONAR", "Contact, bearing two seven zero."), ("OFFICER", "Drop the signals. Tell him to come up."), ("SONAR", "Signals away.")],
   ocean('day', WS(0.5, num="DD", s=0.6))),
 B("But inside B-59, nobody knows these are only signals. Down there, they sound like the real thing.",
   ctrl(A('soviet_sub', 0.4, 'idle', 1, mood='shock'), A('soviet_sub', 0.6, 'idle', -1, mood='shock'), shake=[0.4, 2.2], red=True)),
 B("For about four hours, the boat is under what feels like attack. Fourteen ships circle above, closing in.",
   under((0.3, 0.3, 0.2), (1.1, 0.7, 0.3), (2.0, 0.5, 0.18), (2.8, 0.35, 0.28), x=0.5), [on("Fourteen", card=BIG("14 SHIPS ABOVE"))]),
 B("Inside, there are seventy crew, and nine extra men, a radio intercept team with all their gear. Only the emergency lights are on.",
   ctrl(A('soviet_sub', 0.3, 'idle', 1), A('soviet_sub', 0.48, 'idle', 1, spec={"hair": "#c8a060"}), A('soviet_sub', 0.66, 'hold', -1), A('sub_officer', 0.82, 'idle', -1), red=True),
   [on("seventy", card=BIG("70 CREW + 9"))]),
 B("The air is poisoned with carbon dioxide and diesel fumes. Drinking water is running out. The heat is unbearable. Men collapse with heat stroke.",
   ctrl(A('soviet_sub', 0.4, 'idle', 1, mood='sad'), red=True, heat=True),
   [on("collapse", scene=ctrl(A('soviet_sub', 0.5, 'think', 1, mood='sad', y=1.05), red=True, heat=True, px=0.8))]),
 T([("SAILOR", "Is there water?"), ("SAILOR2", "One cup. Share it.", "sad"), ("SAILOR", "Will we see the sun again?", "sad")], ctrl(red=True, heat=True, px=0.2)),
 B("One officer on board, Vadim Orlov, the head of the radio team, will later describe what happens next.",
   ctrl(A('sub_officer', 0.5, 'idle', 1, spec={"hair": "#5a4a3a"}), red=True),
   [on("Orlov", card=NAME("Vadim Orlov", "head of the radio team on B-59"))]),
 B("Something hits harder than the grenades. The captain, Valentin Savitsky, totally exhausted, explodes with anger.",
   ctrl(A('sub_officer', 0.5, 'point', 1, mood='angry'), red=True, shake=[0.3]),
   [on("Savitsky", card=NAME("Capt. Valentin Savitsky", "commander of B-59"))]),
 B("He orders the officer in charge of the nuclear torpedo to make it ready for battle, and load it into the tube. The target: the carrier, Randolph.",
   ctrl(A('soviet_sub', 0.4, 'dig', 1), A('soviet_sub', 0.62, 'hold', 1), red=True, px=0.9),
   [on("tube", sfx="braam"), on("Randolph", scene=S('dusk', [SEA(0.6), WS(0.5, carrier=True, s=0.6)]))]),
 T([("SAV", "We're going to blast them now!", "angry"), ("SAV", "We will die, but we will sink them all.", "angry"), ("SAV", "We will not disgrace our navy!", "angry")],
   ctrl(red=True, shake=[0.2])),
 B("Remember the rule. To launch the special weapon, all three senior officers must agree. The captain. The political officer. And Vasili Arkhipov.",
   card("3 OFFICERS", "ALL MUST AGREE", "B-59, 27 October 1962", 170), pause=1.0),
]})

ch.append({"title": "Three Signatures", "years": "27 October 1962", "mood": "tension", "beats": [
 B("The political officer is Ivan Maslennikov. He agrees with the captain.",
   ctrl(A('sub_officer', 0.4, 'idle', 1, spec={"hair": "#2a1d12"}), A('sub_officer', 0.62, 'point', -1), red=True),
   [on("Maslennikov", card=NAME("Ivan Maslennikov", "political officer")), on("agrees", card=BIG("YES · YES · ?"))]),
 B("Two votes. One to go. Every eye in the control room turns to Arkhipov.",
   ctrl(A('sub_officer', 0.5, 'idle', 1, mood='calm'), red=True, px=0.2), pause=0.8),
 B("Arkhipov is equal in rank to the captain. But as chief of staff of the whole brigade, he is the senior man on board. And everyone knows what he lived through on K-19.",
   photo("arkhipov", "Vasili Arkhipov", ctrl(A('sub_officer', 0.5, 'think', 1), red=True), move='out', focus=[0.5, 0.35])),
 B("He refuses. An argument breaks out, in the heat, in the red light. He is the only one of the three who says no.",
   ctrl(A('sub_officer', 0.4, 'point', 1, mood='angry'), A('sub_officer', 0.62, 'cross', -1, mood='calm'), red=True, heat=True)),
 T([("SAV", "The war may have started!", "angry"), ("ARKH", "We don't know that."), ("ARKH", "I do not agree.")], ctrl(red=True)),
 B("His argument is simple. They cannot know there is a war. Surface. Wait for orders from Moscow.",
   doc("letter", "Arkhipov's position (in short)", ["We do not know that war has begun.", "Surface.", "Await orders from Moscow."], hl=2)),
 B("And slowly, the captain calms down. The torpedo stays in its tube. Savitsky gives the order to surface.",
   ctrl(A('sub_officer', 0.45, 'idle', 1, mood='calm'), A('sub_officer', 0.62, 'idle', -1), red=False), [on("surface", sfx="riser")]),
 B("That is the story as the survivors told it, forty years later. How dramatic it really was, historians still argue.",
   doc("letter", "What we know, and how", ["Told by Vadim Orlov, 2002.", "Orlov: the captain lost his temper,", "then calmed down.", "Some captains doubted the order was given."], hl=1)),
 B("In 2024, the historian Sergey Radchenko pointed out that the story rests on spoken memories. Russian navy files released in 2022 do not mention it.",
   doc("letter", "The other side of the argument", ["2022: Russian Defence Ministry", "releases documents.", "The B-59 incident: not mentioned."], hl=2)),
 B("Every account agrees on two things. There was a nuclear torpedo on board. And the third man did not give his consent.",
   under(x=0.5, s=0.85), pause=1.0),
]})

ch.append({"title": "Searchlights", "years": "27 October 1962, evening", "mood": "uneasy", "beats": [
 B("Late in the evening, with its batteries almost dead and its air conditioning broken, B-59 comes up.",
   under(x=0.5, s=0.8, drive=[0.5, 0.5, 0, 1]), [on("comes", scene=surfaced('night', WS(0.15, num="DD", s=0.4), lights=True, x=0.55))]),
 B("It surfaces right in the middle of the American warships. Searchlights. Helicopters. Planes diving low over the deck.",
   photo("b59", "B-59 on the surface, with a US Navy helicopter overhead", surfaced('night', lights=True), move='in', focus=[0.5, 0.5],
         mark={"x": 0.5, "y": 0.55, "r": 0.16, "label": "B-59"})),
 B("Arkhipov later describes it. A plane switches on powerful searchlights and blinds the men on the bridge. Then it opens fire. Past the boat, and along it.",
   doc("letter", "Vasili Arkhipov, 1997", ["\"...turned on powerful searchlights", "and blinded the people on the bridge...", "the plane was firing past", "and along the boat.\""], hl=3),
   [on("fire", scene=surfaced('night', JET('fighter', 0.5, 0.25, 0.3, drive=[0.0, 1.0, 0, 2]), lights=True), sfx="braam")]),
 T([("SAILOR", "They're shooting!", "shock"), ("OFFICER2", "Past us. They're shooting past us."), ("SAILOR", "Then we're alive.", "sad")], surfaced('night', lights=True)),
 B("B-59 makes contact with the destroyer Cony. Then Moscow orders it home.",
   ocean('night', WS(0.3, num="DD", s=0.45), SUB(x=0.7, s=0.45, y=0.66, num="B-59"))),
 B("The Americans have no idea that the boat they just chased had a nuclear torpedo on board. They will not find out for forty years.",
   card("40 YEARS", "BEFORE THE AMERICANS KNEW", "about the torpedo on B-59", 170)),
 B("Meanwhile, in Washington, the president has two letters from Khrushchev. The soft one from Friday night, and the hard one from Saturday morning. Which one to answer?",
   cabinet('night', A('whitehouse62', 0.4, 'hold', 1, prop='paper', spec={"hair": "#8a5a32"}), A('whitehouse62', 0.6, 'think', -1, spec={"glasses": 1}))),
 B("The answer is a trick. Ignore the second letter. Reply to the first, as if the second never came. Ted Sorensen and Robert Kennedy leave the room and come back forty five minutes later with a draft.",
   office('night', A('whitehouse62', 0.4, 'hold', 1, prop='paper', spec={"hair": "#3a2a1a"}), A('whitehouse62', 0.6, 'idle', -1, spec={"hair": "#5a3b22"}), lamp=1),
   [on("forty", card=BIG("45 MINUTES"))]),
 B("At five past eight that evening, the letter goes. Your proposals, it says, seem generally acceptable. Remove the weapons. We remove the quarantine, and promise not to invade Cuba.",
   doc("letter", "Kennedy to Khrushchev, 27 October 1962, 20:05", ["\"...the key elements of your proposals,", "which seem generally acceptable...", "(b) to give assurances", "against the invasion of Cuba.\""], hl=3)),
 B("And there is a second, secret message. Robert Kennedy meets the Soviet ambassador, Dobrynin. The missiles in Turkey will go. Not now, not in writing, but within a short time after this crisis is over.",
   office('night', A('whitehouse62', 0.4, 'point', 1, spec={"hair": "#5a3b22"}), A('kremlin62', 0.62, 'idle', -1, spec={"hair": "#3a3028", "glasses": 1}), lamp=1, flag='us'),
   [on("secret", sfx="tension"), on("Turkey", card=BIG("SECRET: TURKEY"))]),
 B("That same evening, the reporter John Scali meets Fomin again, and loses his temper. Two different letters? He calls it a stinking double cross. An invasion, he says, is only hours away.",
   office('night', A('reporter', 0.4, 'point', 1, mood='angry', spec={"female": 0, "hairStyle": "short", "hair": "#2a1d12", "glasses": 0}), A('kremlin62', 0.62, 'shrug', -1, spec={"hair": "#3a3028"}), wall='#4a4038', lamp=1)),
 T([("SCALI", "A stinking double cross!", "angry"), ("FOMIN", "Poor communications."), ("SCALI", "Nobody will believe that.", "angry")], office('night', wall='#4a4038', lamp=1)),
 B("Robert Kennedy goes to bed that night with little hope. The expectation, he writes later, was military confrontation by Tuesday.",
   doc("letter", "Robert F. Kennedy", ["\"It was a hope, not an expectation.", "The expectation was military", "confrontation by Tuesday...\""], hl=0), pause=1.0),
]})

ch.append({"title": "Sunday Morning, Radio Moscow", "years": "28 October – December 1962", "mood": "hope", "beats": [
 B("Now the other side again. Khrushchev knows things Kennedy does not.",
   kremlin('night', A('kremlin62', 0.5, 'think', 1), lamp=1)),
 B("He knows the U-2 was shot down against his orders. He knows his men in Cuba already have about a hundred and sixty two nuclear warheads the Americans have never found.",
   card("162 WARHEADS", "ALREADY IN CUBA", "unknown to the Americans", 170)),
 B("And he has been told what Robert Kennedy said to Dobrynin. The president is under pressure from his own generals. Time is running out.",
   kremlin('night', A('kremlin62', 0.45, 'hold', 1, prop='paper'), A('soviet_officer', 0.65, 'idle', -1), lamp=1)),
 B("Sunday, the twenty eighth of October. At his country house, without asking the Politburo, Khrushchev writes his answer, and sends it straight to Radio Moscow. No time for diplomats.",
   S('day', [{"type": "forest", "y": 0.66, "n": 40, "seed": sd(), "h": 170, "depth": 0.4}, {"type": "land", "kind": "grass", "y": 0.74, "depth": 0.6}, actors(A('kremlin62', 0.5, 'hold', 1, prop='paper'))]),
   date="28 OCTOBER 1962"),
 B("Nine a.m. in Washington. The Soviet government has ordered the weapons dismantled, crated, and returned to the Soviet Union.",
   doc("telegram", "Radio Moscow, 28 October 1962", ["\"...a new order on the dismantling", "of the weapons which you describe", "as 'offensive' and their crating", "and return to the Soviet Union.\""], hl=3),
   [on("Nine", card=BIG("09:00"))]),
 T([("AIDE", "Mr President. Radio Moscow."), ("JFK", "This is a pretty good play of his.")], cabinet('day')),
 B("Remember what Khrushchev told his son? Kennedy would make a fuss, make more of a fuss, and then agree. Kennedy made the fuss. And in the end, it was Khrushchev who agreed.",
   doc("letter", "Khrushchev, to his son Sergei", ["\"He would make a fuss,", "make more of a fuss,", "and then agree.\""], hl=2), [on("Khrushchev", sfx="braam")]),
 B("Forty two missiles are loaded onto eight Soviet ships, and leave between the fifth and ninth of November. The Americans check every one as it passes the line.",
   ocean('day', WS(0.3, s=0.45, cargo='canvas', y=0.66, n=2), JET('bomber', 0.6, 0.25, 0.22, drive=[0.2, 0.9, 0, 7])),
   [on("Forty", scene=card("42 MISSILES", "8 SHIPS", "leaving Cuba, 5–9 November 1962", 170))]),
 B("Fidel Castro is furious. Nobody asked him. Moscow and Washington settled Cuba's fate without Cuba.",
   cuba('day', who=(A('castro', 0.5, 'hips', 1, mood='angry'),)), [on("furious", card=BIG("NOBODY ASKED CUBA"))]),
 B("And about a hundred small battlefield nuclear weapons are still on the island. The Americans never asked for them, because they never knew.",
   cuba('night', MIS(0.4, canvas=True, s=0.4), who=(A('soviet_civvy62', 0.7, 'idle', -1),))),
 B("So Moscow sends Anastas Mikoyan to Havana. On the twenty second of November, in a four hour meeting, he tells Castro that Soviet law forbids handing over such weapons. There is no such law. Castro gives way.",
   photo("mikoyan", "Anastas Mikoyan with President Kennedy, November 1962", office('day', A('kremlin62', 0.4, 'point', 1, spec={"hair": "#2a1d12"}), A('castro', 0.62, 'cross', -1), wall='#6a5a48', lamp=0)),
   [on("Mikoyan", card=NAME("Anastas Mikoyan", "Soviet deputy premier")), on("no", card=BIG("THE LAW DID NOT EXIST"))], date="22 NOVEMBER 1962"),
 T([("CLERK", "Which law is that, comrade?"), ("CLERK2", "The one he made up this afternoon.")], office('day', wall='#6a5a48', lamp=0)),
 B("The quarantine ends on the twentieth of November. The Jupiter missiles in Turkey and Italy are taken down by the twenty fourth of April 1963. The Americans call it Operation Pot Pie. The deal stays secret until 1989.",
   photo("jupiter", "A Jupiter missile, the type removed from Turkey and Italy", S('day', [HILLS(0.62, 2), {"type": "land", "kind": "grass", "y": 0.78, "depth": 0.6}, MIS(0.45, up=0, s=0.5)]), move='out'),
   [on("Pot", card=BIG("OPERATION POT PIE")), on("1989", card=BIG("SECRET UNTIL 1989"))]),
]})

ch.append({"title": "What the Sea Remembers", "years": "After 1962", "mood": "grief", "beats": [
 B("Major Rudolf Anderson is buried in Greenville, South Carolina. He is the first man ever awarded the Air Force Cross.",
   photo("anderson", "Major Rudolf Anderson Jr.", S('dusk', [HILLS(0.62, 2), {"type": "land", "kind": "grass", "y": 0.76, "depth": 0.6}, {"type": "graves", "rows": 1, "n": 3, "y": 0.82, "col": "#c8c2b4", "depth": 0.7}]), move='out', focus=[0.5, 0.35])),
 B("He was not the only one. Eleven American airmen died in three reconnaissance plane crashes, and seven more when a transport crashed at Guantánamo.",
   S('dusk', [SEA(0.66), {"type": "graves", "rows": 2, "n": 9, "y": 0.82, "col": "#a8a294", "depth": 0.7}]), pause=1.0),
 B("In Moscow, the Politburo is embarrassed. Two years later, he is removed from power, partly because of Cuba. His own ambassador calls it a blow to Soviet prestige, bordering on humiliation.",
   photo("khrushchev", "Nikita Khrushchev", kremlin('day', A('kremlin62', 0.5, 'idle', 1, mood='sad')), move='out'),
   [on("humiliation", card=BIG("\"BORDERING ON HUMILIATION\""))]),
 B("In Washington, General Curtis LeMay calls the peace the greatest defeat in American history.",
   cabinet('day', A('us_officer', 0.5, 'hips', 1, mood='angry'))),
 T([("LEMAY", "The greatest defeat in our history.", "angry")], cabinet('day')),
 B("But the two leaders learned something. A direct line is set up between Washington and Moscow, the hotline, so they never again have to send letters through reporters and radio stations. And a treaty bans nuclear tests in the air.",
   office('day', A('clerk', 0.5, 'hold', 1, prop='paper'), lamp=0, papers=2), [on("hotline", card=BIG("THE HOTLINE"))]),
 B("B-59's crew comes home to no welcome at all. They broke secrecy. They surfaced in front of the enemy. One admiral tells them it would have been better if they had gone down with their ship.",
   port('day', A('soviet_sub', 0.35, 'idle', 1, mood='sad'), A('soviet_sub', 0.5, 'idle', 1, mood='sad'), A('soviet_officer', 0.72, 'point', -1, mood='angry'), cargo=False)),
 T([("ADM", "It would have been better", "angry"), ("ADM", "if you'd gone down with your ship.", "angry")], port('day', cargo=False)),
 B("And when the defence ministry learns that the navy had sent diesel boats, not nuclear ones, a marshal takes off his glasses and smashes them on the table.",
   kremlin('day', A('soviet_officer', 0.5, 'hold', 1, mood='angry')), [on("smashes", sfx="braam")]),
 B("Vasili Arkhipov rarely talks about that day. His wife, Olga, says he felt their ordeal was never appreciated. He becomes an admiral, and runs a naval academy.",
   ctrl(A('sub_officer', 0.5, 'idle', 1, mood='calm', spec={"hair": "#a8a49a"}), px=0.85),
   [on("Olga", card=NAME("Olga Arkhipova", "his wife")), on("admiral", scene=S('day', [{"type": "town", "y": 0.7, "n": 12, "gap": 150, "h": 200, "col": "#6a6258", "depth": 0.35, "seed": sd()}, {"type": "land", "kind": "street", "y": 0.8, "depth": 0.6}, actors(A('sub_officer', 0.4, 'walk', 1, walk=[0.3, 0.6, 0, 5], spec={"hair": "#a8a49a"}), A('soviet_sub', 0.7, 'idle', -1))]))]),
 B("She remembers a shy, calm, polite man, who hunted for newspapers on holiday. And once, she found him burning their old love letters. Keeping them, he said, would bring bad luck.",
   S('night', [{"type": "room", "flag": None, "window": 0.3, "night": True, "depth": 0.3, "seed": sd(), "wall": "#4a4038"}, {"type": "fire", "x": 0.5, "y": 0.78, "r": 120, "depth": 0.5},
               actors(A('sub_officer', 0.4, 'hold', 1, prop='paper', spec={"hair": "#a8a49a"}))])),
 B("He dies on the nineteenth of August 1998, aged seventy two, of kidney cancer. Some think it was the radiation from K-19.",
   S('dusk', [HILLS(0.6, 2), {"type": "land", "kind": "grass", "y": 0.76, "depth": 0.6}, {"type": "graves", "rows": 1, "n": 1, "y": 0.84, "col": "#c8c2b4", "depth": 0.7}]),
   [on("seventy", card=BIG("1926–1998"))], date="19 AUGUST 1998", pause=1.0),
 B("Four years later, in October 2002, veterans of both sides meet in Havana. That is where the Americans first hear about the torpedo. Robert McNamara says they came very, very close. Closer than we knew at the time.",
   hall('day', A('whitehouse62', 0.5, 'idle', 1, spec={"hair": "#e8e4dc", "glasses": 1}), n=30), [on("torpedo", scene=under(x=0.4, s=0.7)), on("McNamara", scene=photo("mcnamara", "Robert McNamara", hall('day', n=20), move='out')), on("closer", card=BIG("\"CLOSER THAN WE KNEW\""))], date="OCTOBER 2002"),
 B("The head of the National Security Archive, Thomas Blanton, puts it simply. Vasili Arkhipov saved the world.",
   ctrl(A('sub_officer', 0.5, 'idle', 1, mood='calm', spec={"hair": "#a8a49a"}), px=0.15),
   [on("saved", scene=surfaced('dawn', x=0.5, s=0.6))]),
 B("Even Castro changed his mind. In 2010, about his call for a nuclear strike, he said: knowing what I know now, it wasn't worth it at all.",
   doc("letter", "Fidel Castro, 2010", ["\"After I've seen what I've seen,", "and knowing what I know now,", "it wasn't worth it at all.\""], hl=2),
   [on("Castro", scene=cuba('dusk', who=(A('castro', 0.5, 'think', 1, spec={"beard": "full", "hair": "#a8a49a"}),))), on("knowing", scene=doc("letter", "Fidel Castro, 2010", ["\"After I've seen what I've seen,", "and knowing what I know now,", "it wasn't worth it at all.\""], hl=2))]),
 B("During the crisis, Kennedy put the chance of war somewhere between one in three and even. That is a coin toss, for the whole world.",
   card("1 IN 3 TO 50/50", "KENNEDY'S ODDS OF WAR", "October 1962", 170)),
 B("Thirteen days. Two leaders, two letters, a reporter and a spy. But on the worst day, it came down to three officers in a hot steel tube, and one vote.",
   ctrl(A('sub_officer', 0.3, 'point', 1), A('sub_officer', 0.5, 'idle', 1), A('sub_officer', 0.7, 'cross', -1), red=True),
   [on("three", card=BIG("YES · YES · NO"))]),
 B("Two said yes. One said no. And that is why you are here to watch this.",
   under(x=0.5, s=0.9), pause=1.4),
]})

story = {
 "id": "sb-cuban-missile", "brand": "smoke", "balls": {}, "narrator": "bm_george", "film": True, "era": "1960", "musicEra": "modern",
 "title": "How the Cuban Missile Crisis Happened — Minute by Minute",
 "hook": "27 October 1962: American warships drop explosives on a Soviet submarine hiding near Cuba. Inside, in the heat and the red light, the captain orders a nuclear torpedo made ready. Three officers must agree to fire it. Two say yes. The third is Vasili Arkhipov.",
 "about": "The Cuban Missile Crisis from both sides, 1961-1962: the Bay of Pigs, the Jupiter missiles in Turkey, Khrushchev's 'hedgehog', Operation Anadyr and the ski boots, the Photo Gap and the U-2 over San Cristóbal, ExComm and Kennedy's secret tapes, the quarantine, Stevenson and Zorin at the UN, John Scali and the KGB man, Castro's Armageddon Letter, Major Rudolf Anderson, Black Saturday, and the submarine B-59, where Vasili Arkhipov refused to fire a nuclear torpedo.",
 "talkNote": "Dialogue scenes are dramatized; every fact comes from the sources below. Real quotations are spoken by the people who said them; other lines belong to unnamed roles.",
 "tags": ["cuban missile crisis", "vasili arkhipov", "arkhipov", "b-59 submarine", "cuban missile crisis 1962", "13 days", "kennedy khrushchev", "the man who saved the world", "black saturday 1962", "rudolf anderson", "operation anadyr", "bay of pigs", "cold war", "nuclear war", "history documentary", "animated history", "both sides", "smoke and borders"],
 "places": {"Havana": [-82.37, 23.11], "Washington": [-77.04, 38.9], "Moscow": [37.62, 55.75], "Miami": [-80.19, 25.76], "San Cristóbal": [-83.05, 22.72], "Banes": [-75.72, 20.96],
            "Sagua la Grande": [-80.08, 22.81], "Anadyr": [177.5, 64.73], "Murmansk": [33.08, 68.97], "Mariel": [-82.75, 23.01]},
 "intro": {"mood": "tension", "beats": intro}, "chapters": ch,
 "outro": {"text": "Every border has two sides. In October 1962 the line ran through the sea around Cuba, and on its worst day the world was saved not by a president or a premier, but by an officer nobody had heard of, who would not sign.",
           "question": "If you had been the third officer on B-59, out of contact with Moscow, under attack, with two votes already cast, what would you have done?", "next": "THE SHORTEST WAR"},
 "cast": {
  "SAV": {"preset": "sub_officer", "name": "Capt. Valentin Savitsky", "spec": {"hair": "#2a1d12"}}, "ARKH": {"preset": "sub_officer", "name": "Vasili Arkhipov"},
  "EXILE": {"preset": "refugee", "name": "A captured exile"}, "EXILE2": {"preset": "refugee", "name": "Another prisoner", "spec": {"hair": "#2a1d12"}},
  "KHRU": {"preset": "kremlin62", "name": "Nikita Khrushchev"},
  "SOLD": {"preset": "soviet_civvy62", "name": "A Soviet soldier"}, "SOLD2": {"preset": "soviet_civvy62", "name": "Another soldier", "spec": {"hair": "#3b2a1a"}},
  "DRIVER": {"preset": "soviet_civvy62", "name": "A truck driver", "spec": {"coat": "#6a6a5a"}}, "DRIVER2": {"preset": "soviet_civvy62", "name": "His mate", "spec": {"hair": "#2a1d12", "coat": "#5a5a4a"}},
  "AIDE": {"preset": "whitehouse62", "name": "A White House aide", "spec": {"hair": "#3a2a1a"}}, "AIDE2": {"preset": "whitehouse62", "name": "Another aide", "spec": {"hair": "#8a6a3a", "glasses": 1}},
  "JFK": {"preset": "whitehouse62", "name": "John F. Kennedy", "spec": {"hair": "#8a5a32"}}, "BUNDY": {"preset": "whitehouse62", "name": "McGeorge Bundy", "spec": {"glasses": 1, "hair": "#8a8478"}},
  "GROM": {"preset": "kremlin62", "name": "Andrei Gromyko", "spec": {"hair": "#2a1d12"}},
  "RADIO": {"preset": "soviet_sub", "name": "A radio operator on B-59"}, "OFFICER2": {"preset": "sub_officer", "name": "A Soviet officer", "spec": {"hair": "#6b4a2a"}},
  "SONAR": {"preset": "us_sailor", "name": "A US Navy sonar man"}, "OFFICER": {"preset": "us_navy62", "name": "A destroyer captain"},
  "STEV": {"preset": "whitehouse62", "name": "Adlai Stevenson", "spec": {"hair": "#d8d3cb"}}, "ZORIN": {"preset": "kremlin62", "name": "Valerian Zorin", "spec": {"hair": "#a8a49a", "glasses": 1}},
  "PILOT": {"preset": "us_pilot", "name": "A B-52 pilot"}, "PILOT2": {"preset": "us_pilot", "name": "His co-pilot", "spec": {"hair": "#8a5a32"}},
  "FOMIN": {"preset": "kremlin62", "name": "\"Alexander Fomin\" (KGB)", "spec": {"hair": "#3a3028"}}, "SCALI": {"preset": "reporter", "name": "John Scali, ABC News", "spec": {"female": 0, "hairStyle": "short", "hair": "#2a1d12", "glasses": 0}},
  "GEN1": {"preset": "soviet_officer", "name": "A Soviet general in Havana"}, "GEN2": {"preset": "soviet_officer", "name": "Another general", "spec": {"hair": "#5a4a3a"}},
  "SAILOR": {"preset": "soviet_sub", "name": "A sailor on B-59", "spec": {"hair": "#c8a060"}}, "SAILOR2": {"preset": "soviet_sub", "name": "Another sailor", "spec": {"hair": "#2a1d12"}},
  "CLERK": {"preset": "clerk", "name": "A Cuban clerk", "spec": {"skin": "#d8a070"}}, "CLERK2": {"preset": "clerk", "name": "Another clerk", "spec": {"glasses": 0, "skin": "#c89060"}},
  "LEMAY": {"preset": "us_officer", "name": "Gen. Curtis LeMay", "spec": {"hair": "#2a1d12"}}, "ADM": {"preset": "soviet_officer", "name": "A Soviet admiral", "spec": {"hair": "#d8d3cb"}}},
 "voices": {"SAV": "am_fenrir", "ARKH": "bm_fable", "EXILE": "am_puck", "EXILE2": "am_michael", "KHRU": "bm_daniel", "SOLD": "am_puck", "SOLD2": "bm_lewis",
            "DRIVER": "bm_lewis", "DRIVER2": "am_puck", "AIDE": "am_michael", "AIDE2": "am_adam", "JFK": "am_adam", "BUNDY": "am_michael", "GROM": "am_fenrir",
            "RADIO": "am_puck", "OFFICER2": "bm_daniel", "SONAR": "am_puck", "OFFICER": "am_michael", "STEV": "bm_lewis", "ZORIN": "bm_daniel",
            "PILOT": "am_adam", "PILOT2": "am_puck", "FOMIN": "bm_daniel", "SCALI": "am_michael", "GEN1": "am_fenrir", "GEN2": "bm_lewis",
            "SAILOR": "am_puck", "SAILOR2": "bm_lewis", "CLERK": "bm_lewis", "CLERK2": "am_puck", "LEMAY": "am_fenrir", "ADM": "am_fenrir"},
 "photos": {
  "b59": ["File:Soviet b-59 submarine.jpg", False], "arkhipov": ["File:Vasili Arkhipov.jpg", False],
  "u2photo": ["File:Cuba Missiles Crisis U-2 photo.jpg", True], "u2image": ["File:U2 Image of Cuban Missile Crisis.jpg", True],
  "excomm": ["File:EXCOMM meeting, Cuban Missile Crisis, 29 October 1962.jpg", False],
  "stevenson": ["File:Adlai Stevenson shows missiles to UN Security Council with David Parker standing.jpg", False],
  "quarantine": ["File:President Kennedy signs Cuba quarantine proclamation, 23 October 1962.jpg", False],
  "neptune": ["File:P-2H Neptune over Soviet ship Oct 1962.jpg", True], "jupiter": ["File:Jupiter IRBM.jpg", True],
  "vienna": ["File:John F. Kennedy, Nikita Khruchchev 1961.jpg", False], "khrushchev": ["File:Nikita Khrushchev 1962.jpg", False],
  "letter": ["File:Khrushchev letter to kennedy.gif", True], "lemay": ["File:LeMay Cuban Missile Crisis.jpg", False],
  "mcnamara": ["File:McNamara and Kennedy.jpg", False], "rfk": ["File:Robert F Kennedy crop.jpg", False], "anderson": ["File:Rudolf Anderson.jpg", False],
  "u2plane": ["File:Usaf.u2.750pix.jpg", True], "wreck": ["File:U2 Wreckage Apr 2002.jpg", True], "gromyko": ["File:CMC Gromyko.jpg", False],
  "bayofpigs": ["File:Brigadistas capturados na Baía dos Porcos 1961.jpg", True],
  "f102": ["File:525th Fighter-Interceptor Squadron Convair F-102 Delta Dagger Four-Ship formation.jpg", True],
  "mikoyan": ["File:John F. Kennedy, Anastas Mikoyan.jpg", False], "sa2": ["File:S-75 Dzwina RB2.jpg", True],
  "castro_p": ["File:Fidel in Sierra Maestra after Revolution.jpg", False]},
 "portraits": {"arkhipov": "File:Vasili Arkhipov.jpg"},
 "sources": [
  "Wikipedia, Cuban Missile Crisis (13 days, 16-28 October; Jupiters in Italy and Turkey; Bay of Pigs and the sabotage campaign; Mongoose timetable; Eisenhower's warning; 'too weak'; 'make a fuss'; 'like sausages'; 27,000 vs 3,600 warheads; Biryuzov and the palm trees; ski boots and parkas; 43,000 troops; fuses, corrosion, generators; R-12 on 8 September; Dobrynin 7 September; McCone 10 August; Sakhalin and the Taiwanese U-2; 10 September and the Photo Gap; five truck reports; Heyser's 928 pictures, San Cristóbal; NPIC; Bundy at 8:30 pm; ExComm and the tapes; Joint Chiefs; Kennedy's 'They can't...'; McNamara 5,000 vs 300; 'appearances contribute to reality'; Gromyko 18 October; six options; quarantine; 22 October 5 pm and 7 pm; the speech; DEFCON 3; Pope John XXIII; Kislovodsk and GCHQ; 14 ships; 'outright piracy'; Bucharest and Marucla; DEFCON 2, B-52 airborne alert, 1/8 of 1,436 bombers; Burchinal 'froze in place'; 26 October invasion talk and flights every two hours; Scali and Fomin; the 6 pm letter, 2 am Moscow, 'very long and emotional'; Castro's orders and the Armageddon Letter; 6 am CIA report; 9 am Radio Moscow; 'very fair trade'; Bundy; 'ninety-nine miles'; Anderson shot down over Banes, Garbuz and Grechko, Pliyev unreachable; the far-east U-2, MiGs and F-102s; McNamara 'we'd simply attack'; B-59 and the signalling charges; the reply to the first letter, Sorensen and RFK, 45 minutes, 8:05 pm; RFK-Dobrynin; 'stinking double cross'; RFK 'a hope, not an expectation'; 162 warheads; Khrushchev's dacha and Radio Moscow 9 am; 'a pretty good play of his'; 42 missiles, eight ships, 5-9 November; quarantine ended 20 November; Castro not consulted; 100 tactical weapons and Mikoyan's non-existent law, 22 November; Pot Pie, 24 April 1963, secret until 1989; Khrushchev's fall and Dobrynin's 'humiliation'; LeMay 'greatest defeat'; hotline and test ban; casualties; Havana 2002; Kennedy's odds 1 in 3 to even; Castro 2010): https://en.wikipedia.org/wiki/Cuban_Missile_Crisis",
  "Wikipedia, Vasily Arkhipov (born 1926; K-19 July 1961, seven engineers and their officer, 15 more; B-59 third signature; Savitsky, Maslennikov; persuaded to surface; reprimand 'better if you'd gone down with your ship'; Grechko's glasses; 1997 searchlight testimony; Orlov 2002; McNamara and Schlesinger 2002; Radchenko 2024 and the 2022 documents; rear admiral 1975, Kirov Naval Academy; died 19 August 1998 aged 72, kidney cancer; Olga, newspapers, burnt love letters; Blanton 'saved the world'): https://en.wikipedia.org/wiki/Vasily_Arkhipov",
  "Wikipedia, Soviet submarine B-59 (1 October from the Kola Peninsula, B-4, B-36, B-130, Mariel, 'the best in the world', 22 torpedoes one nuclear, Sargasso Sea, heard Kennedy's speech, B-130's three engines, 200+ ships, ~200 aircraft, four carrier groups, 85%, hunt to exhaustion, Randolph, Cony and Beale, about four hours, 14 ships, 70 crew + 9, CO2, heat stroke, Savitsky's words via Orlov, controversy, three officers, surfaced late on 27 October, searchlights, contact with Cony, ordered home; Havana 2002): https://en.wikipedia.org/wiki/Soviet_submarine_B-59",
  "Wikipedia, Operation Anadyr (Black Sea beach with Malinovsky, Jupiters ~10 minutes, 'hedgehogs down the Americans' trousers', code name and the Anadyr river, five officers, handwritten plans, 86 ships and 180 voyages, metal sheets and farm machinery, deck only at night, KGB envelopes opened at sea, civilian clothes, 'agricultural assistance'): https://en.wikipedia.org/wiki/Operation_Anadyr",
  "Wikipedia, Rudolf Anderson (born 1927, Greenville, Korea, top U-2 pilot with over 1,000 hours, sixth mission, McCoy AFB, Banes, shrapnel through helmet and pressure suit, buried in Greenville, first Air Force Cross, wreckage in Havana museums, RB-47 and C-135 crashes): https://en.wikipedia.org/wiki/Rudolf_Anderson",
  "Wikipedia, Bay of Pigs Invasion (17 April 1961, over 1,400 exiles, defeated within three days, about 1,202 captured, 1,113 prisoners exchanged for US$53 million in food and medicine): https://en.wikipedia.org/wiki/Bay_of_Pigs_Invasion",
  "Wikipedia, Adlai Stevenson II (Zorin exchange: 'Don't wait for the translation', 'I am not in an American court of law', 'until Hell freezes over'; the U-2 photographs): https://en.wikipedia.org/wiki/Adlai_Stevenson_II",
  "Wikipedia, John A. Scali (ABC News, Fomin/Feklisov, the warning that an invasion was hours away): https://en.wikipedia.org/wiki/John_A._Scali",
  "Wikipedia, Executive Committee of the National Security Council (Cabinet Room, secret tape machines): https://en.wikipedia.org/wiki/Executive_Committee_of_the_National_Security_Council"],
 "thumb": {"scene": "relief", "dread": 1, "graves": 1, "seed": 62, "topic": "CUBA · 27 OCT 1962",
           "map": {"era": "1960", "center": [-79.0, 18.5], "scale": 3600, "cx": 0.5, "cy": 0.5, "hl": [{"names": ["Cuba"], "color": "#e8141c"}, {"names": ["United States"], "color": "#f4f4f4"}]},
           "layout": "spotlight", "hidden": {"portrait": "smoke/portraits/arkhipov.png"}, "hook": ["HE SAID", "NO"], "hi": "NO"},
 "abTest": [{"title": "How the Cuban Missile Crisis Happened — Minute by Minute", "thumb": {}},
            {"title": "The 13 Days That Made the Cuban Missile Crisis", "thumb": {"layout": "circled", "anchor": {"portrait": "smoke/portraits/castro.png"}, "hidden": {"portrait": "smoke/portraits/arkhipov.png"}, "hook": ["HE STOPPED IT"], "hi": "STOPPED"}},
            {"title": "How the Cuban Missile Crisis Happened — Minute by Minute", "thumb": {"layout": "dossier", "hidden": {"portrait": "smoke/portraits/arkhipov.png"}, "hook": ["ONE VOTE", "SAVED US"], "hi": "SAVED", "caption": "Vasili Arkhipov", "stamp": "UNTOLD STORY"}}],
 "shortsNote": "Shorts are separate 'Do you know' stories: sb-cuban-missile-short1 (Arkhipov's 'no') and -short2 (ski boots for Cuba).",
}
story["localizations"] = {
 "de": {"title": "Wie die Kubakrise geschah — Minute für Minute", "description": "27. Oktober 1962: Amerikanische Kriegsschiffe werfen Sprengkörper auf ein sowjetisches U-Boot vor Kuba. Drinnen, in Hitze und rotem Licht, lässt der Kapitän einen Atomtorpedo scharf machen. Drei Offiziere müssen zustimmen. Zwei sagen ja. Der dritte heißt Wassili Archipow.\n\nDie Kubakrise von beiden Seiten, 1961–1962: die Schweinebucht, die Jupiter-Raketen in der Türkei, Operation Anadyr und die Skistiefel, das U-2-Foto von San Cristóbal, Kennedys geheime Tonbänder, die Quarantäne, Stevenson und Sorin vor der UNO, Castros Armageddon-Brief, Major Rudolf Anderson, der Schwarze Samstag und das U-Boot B-59."},
 "es": {"title": "Cómo ocurrió la Crisis de los Misiles en Cuba — Minuto a minuto", "description": "27 de octubre de 1962: buques de guerra estadounidenses lanzan cargas sobre un submarino soviético cerca de Cuba. Dentro, con calor y luz roja, el capitán ordena preparar un torpedo nuclear. Tres oficiales deben estar de acuerdo. Dos dicen que sí. El tercero es Vasili Arjípov.\n\nLa Crisis de Octubre desde los dos lados, 1961-1962: Bahía de Cochinos, los misiles Júpiter en Turquía, la Operación Anádyr y las botas de esquí, la foto del U-2 en San Cristóbal, las cintas secretas de Kennedy, la cuarentena, Stevenson y Zorin en la ONU, la carta del Armagedón de Castro, el mayor Rudolf Anderson, el Sábado Negro y el submarino B-59."},
 "fr": {"title": "Comment la crise des missiles de Cuba a eu lieu — minute par minute", "description": "27 octobre 1962 : des navires américains lancent des charges sur un sous-marin soviétique près de Cuba. À bord, dans la chaleur et la lumière rouge, le capitaine fait préparer une torpille nucléaire. Trois officiers doivent être d'accord. Deux disent oui. Le troisième s'appelle Vassili Arkhipov.\n\nLa crise de Cuba des deux côtés, 1961-1962 : la baie des Cochons, les missiles Jupiter en Turquie, l'opération Anadyr et les chaussures de ski, la photo du U-2 à San Cristóbal, les enregistrements secrets de Kennedy, la quarantaine, Stevenson et Zorine à l'ONU, la lettre de l'Armageddon de Castro, le commandant Rudolf Anderson, le Samedi noir et le sous-marin B-59."},
 "pt": {"title": "Como aconteceu a Crise dos Mísseis de Cuba — Minuto a minuto", "description": "27 de outubro de 1962: navios de guerra americanos lançam cargas sobre um submarino soviético perto de Cuba. Lá dentro, no calor e na luz vermelha, o capitão manda preparar um torpedo nuclear. Três oficiais precisam concordar. Dois dizem sim. O terceiro é Vasili Arkhipov.\n\nA Crise dos Mísseis dos dois lados, 1961-1962: a Baía dos Porcos, os mísseis Júpiter na Turquia, a Operação Anadyr e as botas de esqui, a foto do U-2 em San Cristóbal, as gravações secretas de Kennedy, a quarentena, Stevenson e Zorin na ONU, a carta do Armagedom de Castro, o major Rudolf Anderson, o Sábado Negro e o submarino B-59."}}
json.dump(story, open(OUT, 'w'), indent=1, ensure_ascii=False)
allb = [b for c in [story['intro']] + ch for b in c['beats']]
w = sum(len(b.get('say', '').split()) for b in allb); t = sum(1 for b in allb if 'talk' in b)
tw = sum(len(l['text'].split()) for b in allb for l in b.get('talk', []))
print('wrote', OUT, 'words', w, '+ talk', tw, 'talk beats', t, 'beats', len(allb), 'chapters', len(ch))

# ---------- the two "Do you know" Shorts (RUNBOOK 3b), each its own story
def short(sid, title, beats, srcs):
    sh = {k: story[k] for k in ("brand", "narrator", "era", "musicEra", "places", "cast", "voices", "photos", "talkNote")}
    sh.update({"balls": {}, "id": sid, "short": True, "film": True, "photosFrom": "sb-cuban-missile", "title": title,
               "intro": {"mood": "tension", "beats": beats}, "chapters": [], "sources": srcs})
    json.dump(sh, open(os.path.join(os.path.dirname(OUT), sid + '.json'), 'w'), indent=1, ensure_ascii=False)
    print('wrote', sid, sum(len(b.get('say', '').split()) for b in beats), 'words')
SRC = story["sources"]
short("sb-cuban-missile-short1", "Do You Know One Soviet Officer Said NO to a Nuclear Torpedo? #shorts", [
 B("Do you know that in 1962, one Soviet officer refused to fire a nuclear torpedo... and nobody found out for forty years?",
   ctrl(A('sub_officer', 0.5, 'idle', 1, mood='calm'), red=True), cam=MAP(-70, 25, 3000)),
 B("October 1962, the Cuban Missile Crisis. The Soviet submarine B-59 is hiding near Cuba. American destroyers drop practice depth charges to make it surface.",
   under((0.5, 0.35, 0.25), (1.6, 0.62, 0.3), x=0.5)),
 B("Inside, it is unbearably hot. No word from Moscow for days. The captain thinks the war has started, and orders the nuclear torpedo made ready.",
   ctrl(A('sub_officer', 0.5, 'point', 1, mood='angry'), red=True, shake=[0.4])),
 T([("SAV", "We will die, but we will sink them all.", "angry")], ctrl(red=True)),
 B("But on this boat, three officers must agree. The captain says yes. The political officer says yes. Vasili Arkhipov says no.",
   ctrl(A('sub_officer', 0.3, 'point', 1), A('sub_officer', 0.5, 'idle', 1), A('sub_officer', 0.7, 'cross', -1), red=True), [on("no", card=BIG("YES · YES · NO"))]),
 B("B-59 surfaces among the American ships. The Americans only learned about the torpedo in 2002. The head of the National Security Archive put it simply: Arkhipov saved the world.",
   photo("b59", "B-59 on the surface, October 1962", surfaced('night', lights=True))),
], [SRC[1], SRC[2]])
short("sb-cuban-missile-short2", "Do You Know Soviet Troops Went to CUBA With Ski Boots? #shorts", [
 B("Do you know the Soviet soldiers sent to tropical Cuba in 1962 were handed ski boots?",
   port('dusk', A('soviet_civvy62', 0.4, 'hold', 1, prop='paper'), A('soviet_civvy62', 0.6, 'idle', -1, spec={"hair": "#4a3626"}), cargo=False), cam=MAP(-70, 25, 3000)),
 B("It was a trick. Moscow was secretly sending nuclear missiles to Cuba. The operation was named Anadyr, after a river in the frozen far north.",
   doc("telegram", "Code name", ["OPERATION ANADYR"], hl=0)),
 B("So even the troops were told they were going somewhere cold. Ski boots. Fleece lined parkas. Winter kit.",
   port('night', A('soviet_civvy62', 0.5, 'idle', 1, mood='shock'), cargo=True)),
 T([("SOLD", "Ski boots. So, Siberia?"), ("SOLD2", "Then why is it getting warmer?", "worried")], port('dusk', cargo=False)),
 B("The plans were written by hand. Ship captains opened sealed orders only at sea. In Cuba, the soldiers wore civilian clothes, posing as farm advisers.",
   cuba('day', who=(A('soviet_civvy62', 0.35, 'dig', 1, prop='shovel'), A('soviet_civvy62', 0.6, 'hold', -1)))),
 B("It almost worked. Until an American spy plane photographed the missile sites. The Cuban Missile Crisis had begun.",
   photo("u2photo", "U-2 photo of a missile site, October 1962", cuba('day', MIS(0.4, canvas=True)))),
], [SRC[3], SRC[0]])
