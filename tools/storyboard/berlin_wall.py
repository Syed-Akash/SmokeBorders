"""Builds studio/doc/stories/sb-berlin-wall.json (Smoke & Borders, written 1 Dec 2026) and its two "Do you know" Shorts.
Every fact is from a page opened that day (see the story's sources). Run: python3 tools/storyboard/berlin_wall.py"""
import json, os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'studio', 'doc', 'stories', 'sb-berlin-wall.json')
_seed = [0]
def sd(): _seed[0] += 1; return _seed[0]
def A(preset, x, pose='idle', facing=1, h=0.62, y=0.95, **k): d = {"preset": preset, "x": x, "pose": pose, "facing": facing, "h": h, "y": y}; d.update(k); return d
def actors(*l, depth=0.88): return {"type": "actors", "list": list(l), "depth": depth}
def S(time, parts, weather=None, fx=None, **k):
    d = {"shot": "set", "time": time, "parts": parts}
    if weather: d["weather"] = weather
    if fx: d["fx"] = fx
    d.update(k); return d
def town(col='#5a5650', h=200, n=14, y=0.74): return {"type": "town", "y": y, "n": n, "gap": 130, "h": h, "col": col, "depth": 0.35, "seed": sd()}
def street(time, *who, col='#5a5650', weather=None, fx=None, crowd=0):
    p = [town(col), {"type": "land", "kind": "street", "y": 0.78, "depth": 0.6}]
    if crowd: p.append({"type": "crowd", "y": 0.95, "n": crowd, "hats": True, "depth": 0.8})
    if who: p.append(actors(*who))
    return S(time, p, weather, fx)
def wall61(time, *who, weather=None, fx=None, houses=True, h=150):
    p = ([town('#6a6258', 230)] if houses else [{"type": "hills", "y": 0.6, "n": 2, "seed": sd(), "depth": 0.15}]) + [
        {"type": "land", "kind": "street", "y": 0.8, "depth": 0.55}, {"type": "bwall", "gen": 1961, "y": 0.82, "h": h, "seed": sd(), "depth": 0.6}]
    if who: p.append(actors(*who))
    return S(time, p, weather, fx)
def wall75(time, *who, graffiti=False, strip=False, gap=None, tower=None, light=False, weather=None, fx=None, crowd=0, gate=False):
    p = [town('#4e4c48' if time == 'night' else '#7a746a', 240, 12, 0.62)]
    if gate: p.append({"type": "bgate", "x": 0.5, "y": 0.66, "s": 0.55, "depth": 0.3})
    if tower: p.append({"type": "tower", "x": tower, "y": 0.72, "s": 0.7, "light": light, "seed": sd(), "depth": 0.4})
    p.append({"type": "land", "kind": "street", "y": 0.8, "depth": 0.55})
    w = {"type": "bwall", "y": 0.86, "h": 280, "graffiti": graffiti, "strip": strip, "night": time == 'night', "seed": sd(), "depth": 0.6}
    if gap is not None: w["gap"] = gap
    p.append(w)
    if crowd: p.append({"type": "crowd", "y": 0.97, "n": crowd, "hats": False, "depth": 0.8})
    if who: p.append(actors(*who))
    return S(time, p, weather, fx)
def room(time='night', *who, wall='#4a4a46', lamp=1, papers=2):
    p = [{"type": "room", "flag": None, "window": 0.45, "night": time == 'night', "depth": 0.3, "seed": sd(), "wall": wall},
         {"type": "table", "lamp": lamp, "candles": 0, "papers": papers, "w": 700, "depth": 0.6, "seed": sd()}]
    if who: p.append(actors(*who))
    return S(time, p)
def press(time, *who, n=40):
    p = [{"type": "room", "flag": None, "window": 0, "night": False, "depth": 0.3, "seed": sd(), "wall": "#6a5a4a"},
         {"type": "table", "lamp": 0, "candles": 0, "papers": 4, "w": 1000, "depth": 0.5, "seed": sd()}]
    if who: p.append(actors(*who))
    if n: p.append({"type": "crowd", "y": 1.05, "n": n, "hats": False, "depth": 0.9})
    return S(time, p)
def gate(time, *who, raise_=None, open_=0, sign=None, crowd=0, light=True, fx=None):
    p = [town('#3e3c3a' if time == 'night' else '#6a665e', 200, 12, 0.64), {"type": "land", "kind": "street", "y": 0.82, "depth": 0.55}]
    if light: p.append({"type": "tower", "x": 0.9, "y": 0.74, "s": 0.55, "light": time == 'night', "seed": sd(), "depth": 0.4})
    cp = {"type": "checkpoint", "x": 0.45, "y": 0.84, "night": time == 'night', "open": open_, "depth": 0.6}
    if raise_: cp["raise"] = raise_
    if sign: cp["sign"] = sign
    p.append(cp)
    if crowd: p.append({"type": "crowd", "y": 0.98, "n": crowd, "hats": False, "depth": 0.85})
    if who: p.append(actors(*who))
    return S(time, p, fx=fx)
def tanks(time, col, star=None, facing=1, fx=None, who=()):
    p = [town('#5e5a54', 220, 12, 0.66), {"type": "land", "kind": "street", "y": 0.8, "depth": 0.55},
         {"type": "tank", "x": 0.78 if facing == 1 else 0.22, "y": 0.9, "s": 1.05, "n": 2, "col": col, "facing": facing, "depth": 0.65, **({"star": star} if star else {})}]
    if who: p.append(actors(*who))
    return S(time, p, fx=fx)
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
TV = lambda time='night', *who: S(time, [{"type": "room", "flag": None, "window": 0.2, "night": True, "depth": 0.3, "seed": sd(), "wall": "#3a3430"},
                                          {"type": "tv", "x": 0.62, "y": 0.5, "w": 560, "depth": 0.5}] + ([actors(*who)] if who else []))

intro = [
 B("Thursday, the ninth of November 1989. Six fifty three in the evening. East Berlin.",
   card("18:53", "EAST BERLIN", "Thursday, 9 November 1989"), [on("East", sfx="tension")], date="9 NOVEMBER 1989"),
 B("A party official called Günter Schabowski is ending an hour long press conference. Someone has handed him a note. He was not there when it was discussed.",
   photo("schabowski", "Günter Schabowski at the press conference, 9 November 1989", press('day', A('sed_official', 0.5, 'hold', 1, prop='paper'))),
   [on("Schabowski", card=NAME("Günter Schabowski", "East Berlin party chief, aged 60")),
    on("note", scene=press('day', A('sed_official', 0.45, 'hold', 1, prop='paper'), A('sed_official', 0.62, 'idle', -1, spec={"hair": "#5a5650"}), n=20))]),
 B("He reads it out. East Germans may now apply to travel abroad, and leave through any border crossing. Even into West Berlin.",
   doc("letter", "The note, 9 November 1989 (in short)", ["Travel abroad: may be applied for", "without the old conditions.", "Through all border crossings,", "including to West Berlin."], hl=3)),
 B("A journalist in the front row asks the obvious question. When does this start?",
   press('day', A('reporter', 0.35, 'point', 1), A('sed_official', 0.66, 'think', -1, prop='paper'), n=30)),
 T([("JOUR", "When does it take effect?"), ("SCHAB", "As far as I know... immediately. Without delay.", "worried")],
   press('day', n=25)),
 B("It was not supposed to be immediately. The note said the next day. But it is too late. The words are out, and they are going live, on television.",
   doc("letter", "What the note meant", ["New rules: from the next day.", "Said on live TV: immediately."], hl=1),
   [on("television", scene=TV('night', A('berliner89', 0.3, 'idle', 1, mood='shock')))]),
 B("Across the city, at a border crossing on Bornholmer Street, a Stasi officer called Harald Jäger is eating a sandwich in the break room. When he hears Schabowski, he almost chokes on it.",
   room('night', A('passport_officer', 0.42, 'hold', 1, prop='cup'), A('grenzer', 0.66, 'idle', -1, mood='shock'), wall='#5a5e52'),
   [on("Jäger", card=NAME("Lt Col Harald Jäger", "head of passport control, Bornholmer Straße")),
    on("chokes", scene=room('night', A('passport_officer', 0.45, 'idle', 1, mood='shock'), A('grenzer', 0.58, 'hold', -1), wall='#4e5248'))]),
 B("In less than five hours, this man will have to decide what to do with twenty thousand people. Nobody will give him an order.",
   gate('night', A('passport_officer', 0.55, 'think', 1), crowd=60),
   [on("twenty", scene=card("≈ 20,000", "PEOPLE AT ONE GATE", "within one hour", 170))]),
 B("This is the Berlin Wall, from 1961 to 1989. East Germany on one side, West Berlin on the other. And one question. How does a wall that killed at least a hundred and forty people fall... because of a sentence that was not meant to be read until the next morning?",
   OFF, [on("East", hl=["East Germany"], color="#c8102e"), on("West", hl=["West Germany"], color="#2a6ab0"),
         on("killed", scene=wall75('night', strip=True, tower=0.7, light=True)), on("sentence", scene=card("ONE SENTENCE", "ONE NIGHT", "9 November 1989", 170), sfx="braam")],
   cam=MAP(11.5, 51.5, 4200)),
]

ch = []
ch.append({"title": "A City With an Open Door", "years": "1945–1961", "mood": "uneasy", "beats": [
 B("To understand the night the Wall fell, you have to see the city before it was built. 1945. Germany has lost the war, and the winners cut it into four zones.",
   S('dawn', [town('#5a5048', 220), {"type": "land", "kind": "street", "y": 0.8, "depth": 0.55}, {"type": "fire", "x": 0.7, "y": 0.66, "r": 160, "depth": 0.4}, actors(A('soviet_officer', 0.35, 'idle', 1), A('us_soldier61', 0.6, 'idle', -1))], fx=["smoke", "dust"]),
   [on("four", scene=OFF, hl=["East Germany"], color="#c8102e")], cam=MAP(11.5, 51.5, 4200)),
 B("Berlin sits deep inside the Soviet zone. But the city itself is cut into four sectors too: American, British, French, and Soviet.",
   street('day', A('us_soldier61', 0.3, 'idle', 1), A('soviet_officer', 0.7, 'idle', -1), col='#6a6258'),
   [on("Berlin", pin="Berlin"), on("sectors", scene=card("4 SECTORS", "ONE CITY", "Berlin, 1945"))], cam=MAP(13.4, 52.52, 9000)),
 B("In 1949 two German states are born. In the West, the Federal Republic. In the East, the German Democratic Republic, run by one party, the SED.",
   room('day', A('sed_official', 0.42, 'point', 1), A('sed_official', 0.62, 'idle', -1, spec={"hair": "#3a3028"}), wall='#6a4a40'),
   [on("1949", card=BIG("1949: TWO GERMANIES"))]),
 B("The West grows rich. Its economy booms for twenty years. And East Germans can see it, because in Berlin, the border is a street you can walk across.",
   street('day', A('berliner61', 0.3, 'walk', 1, walk=[0.15, 0.6, 0, 5]), A('berlinerin', 0.7, 'idle', -1)),
   [on("walk", scene=street('dusk', A('berlinerin', 0.25, 'walk', 1, walk=[0.1, 0.55, 0, 5]), A('berliner61', 0.45, 'walk', 1, walk=[0.3, 0.75, 0, 5]), col='#4e4a44'))]),
 B("So they leave. Before 1961, about three and a half million East Germans go West. That is one person in every five.",
   street('day', A('berliner61', 0.4, 'walk', 1, prop='paper', walk=[0.2, 0.7, 0, 6]), A('berlinerin', 0.55, 'walk', 1, walk=[0.3, 0.8, 0, 6]), crowd=40),
   [on("three", scene=card("3,500,000", "LEFT FOR THE WEST", "about 20% of East Germany", 170)), on("five", card=BIG("1 IN 5"))]),
 B("And the ones who leave are young, and trained. Engineers, doctors, teachers. By 1960 only sixty one percent of East Germans are of working age.",
   street('day', A('clerk', 0.35, 'walk', 1, walk=[0.15, 0.55, 0, 5]), A('worker', 0.55, 'walk', 1, walk=[0.35, 0.8, 0, 5])),
   [on("sixty", scene=card("61%", "OF WORKING AGE", "East Germany, 1960"))]),
 T([("CLERK", "Where's the doctor today?"), ("CLERK2", "West Berlin. Since Tuesday."), ("CLERK", "And the nurse?"), ("CLERK2", "Wednesday.")],
   room('day', wall='#5a5a50')),
 B("On the fifteenth of June 1961, the East German leader Walter Ulbricht holds an international press conference in East Berlin.",
   photo("ulbricht", "Walter Ulbricht at his press conference, 15 June 1961", press('day', A('sed_official', 0.5, 'hold', 1, spec={"beard": "goatee", "hair": "#3a3028"}))),
   [on("Ulbricht", card=NAME("Walter Ulbricht", "East German leader"))], date="15 JUNE 1961"),
 T([("ULB", "No one has the intention of building a wall!", "angry")], press('day', n=30)),
 B("Nobody had said the word wall. He is the first. Remember that sentence. A sentence started this story, and a sentence will end it.",
   doc("letter", "Walter Ulbricht, 15 June 1961", ["\"Niemand hat die Absicht,", "eine Mauer zu errichten!\"", "No one has the intention", "of building a wall!"], hl=1),
   [on("sentence", sfx="braam")]),
]})

ch.append({"title": "Barbed Wire Sunday", "years": "12–13 August 1961", "mood": "tension", "beats": [
 B("Saturday, the twelfth of August 1961. A garden party at a government guesthouse in the woods at Döllnsee, north of East Berlin.",
   S('dusk', [{"type": "forest", "y": 0.66, "n": 40, "seed": sd(), "h": 170, "depth": 0.4}, {"type": "land", "kind": "grass", "y": 0.74, "depth": 0.6},
              actors(A('sed_official', 0.35, 'toast', 1, prop='cup'), A('sed_official', 0.55, 'toast', -1, prop='cup', spec={"hair": "#3a3028"}), A('berlinerin', 0.75, 'idle', -1))]),
   [on("Döllnsee", card=NAME("Döllnsee", "a government guesthouse"))], date="12 AUGUST 1961"),
 B("There, among the guests, Ulbricht signs the order. Close the border. Build a wall.",
   room('night', A('sed_official', 0.45, 'hold', 1, prop='paper', spec={"beard": "goatee", "hair": "#3a3028"}), wall='#4a3a30'),
   [on("order", scene=doc("letter", "The order (in short)", ["Close the border", "to West Berlin.", "Erect a wall."], hl=2))]),
 B("At midnight, police and army units move out. By Sunday morning, the thirteenth of August, the border with West Berlin is closed.",
   card("00:00", "EAST BERLIN", "Sunday, 13 August 1961"),
   [on("units", scene=street('night', A('vopo61', 0.35, 'rifle', 1), A('vopo61', 0.5, 'rifle', 1), A('vopo61', 0.65, 'rifle', 1), col='#3a3834')),
    on("closed", scene=photo("kampfgruppen", "Workers' militia at the Brandenburg Gate, 13 August 1961", wall61('dawn', A('vopo61', 0.5, 'rifle', 1))))]),
 B("Streets are torn up. Barbed wire goes down. A hundred and fifty six kilometres around the western sectors, and forty three straight through the middle of the city.",
   wall61('dawn', A('worker', 0.35, 'dig', 1, prop='shovel'), A('worker', 0.6, 'dig', -1, prop='shovel'), h=60),
   [on("hundred", scene=card("156 KM", "AROUND WEST BERLIN", "and 43 km through the city", 170))]),
 B("Germans will call it Barbed Wire Sunday. And the wall is built a little inside East Berlin, so it never touches Western ground.",
   wall61('day', A('vopo61', 0.5, 'rifle', -1), h=40, fx=["dust"])),
 B("Four days later, on the seventeenth, the first concrete blocks arrive.",
   photo("masons", "East German masons building the Wall, 1961", wall61('day', A('worker', 0.4, 'dig', 1), A('worker', 0.6, 'hold', -1))),
   [on("concrete", card=BIG("17 AUGUST: CONCRETE"))]),
 B("Now the other side. The American president, John F. Kennedy, is on his yacht off Massachusetts. The warning reaches him only at noon that Sunday.",
   S('day', [{"type": "sea", "y": 0.6, "depth": 0.3}, {"type": "ships", "n": 1, "x": 0.5, "s": 0.6, "flag": "us", "y": 0.66, "gap": 300, "steam": True, "depth": 0.5}]),
   [on("Kennedy", card=NAME("John F. Kennedy", "President of the United States")),
    on("noon", scene=card("12:00", "HYANNIS PORT", "13 August 1961, the news arrives"))]),
 B("He is angry that nobody warned him. But in private, he is relieved. The Soviets have walled in their own people. They have not marched on West Berlin.",
   room('day', A('politician', 0.45, 'think', 1, spec={"hair": "#8a5a32"}), wall='#5a6a7a', lamp=0)),
 T([("JFK", "It's not a very nice solution."), ("JFK", "But a wall is a hell of a lot better than a war.")],
   room('day', wall='#4a5a6a', lamp=0)),
 B("That same year, a young East German from Bautzen, trained to make stoves, volunteers for the border police. He is eighteen. His name is Harald Jäger.",
   S('day', [town('#6a6258', 180), {"type": "land", "kind": "street", "y": 0.8, "depth": 0.55}, actors(A('grenzer', 0.48, 'idle', 1, mood='calm'))]),
   [on("Jäger", card=NAME("Harald Jäger", "born 1943, Bautzen")), on("eighteen", card=BIG("AGED 18"))]),
 B("He will work at this border for twenty eight years. And on its last night, he will be the man at the gate.",
   gate('night', A('grenzer', 0.5, 'rifle', 1), light=True)),
]})

ch.append({"title": "The Leap", "years": "15 August 1961", "mood": "tension", "beats": [
 B("Tuesday, the fifteenth of August 1961. Half past four in the morning. The corner of Ruppiner Street and Bernauer Street.",
   card("04:30", "BERNAUER STRASSE", "Tuesday, 15 August 1961"), date="15 AUGUST 1961"),
 B("A nineteen year old East German policeman, Conrad Schumann, arrives with his unit. The Wall here is still a single coil of barbed wire.",
   wall61('dawn', A('vopo61', 0.4, 'rifle', 1), A('vopo61', 0.58, 'idle', 1), houses=True, h=50),
   [on("Schumann", card=NAME("Conrad Schumann", "East German police, aged 19"))]),
 B("An officer tells them to protect the border from the enemies of socialism. Nobody tells them how.",
   wall61('dawn', A('vopo61', 0.35, 'idle', 1), A('grenzer', 0.6, 'point', -1), h=50)),
 T([("SCHU", "Nobody told us how that's done."), ("VOPO2", "Taking control of a border?"), ("SCHU", "We just stood there. Looking stupid.")],
   wall61('dawn', h=50)),
 B("All morning, West Berliners shout at him. Pigs. Traitors. Then a young woman on the eastern side passes a bunch of flowers over the wire, to her mother on the western side.",
   wall61('day', A('berlinerin', 0.38, 'hold', 1, prop='paper'), A('berlinerin', 0.62, 'hold', -1, spec={"hair": "#c8c0b0"}), h=50),
   [on("flowers", scene=wall61('day', A('berlinerin', 0.42, 'point', 1), A('vopo61', 0.66, 'idle', -1), h=50))]),
 T([("WOMAN", "I'm sorry, Mama. I can't come over."), ("WOMAN", "Those people there won't let me cross anymore.", "sad")],
   wall61('day', h=50)),
 B("Schumann looks at the wire, and sees the rest of his life. Guarding his own people. A prisoner himself.",
   wall61('day', A('vopo61', 0.5, 'think', 1, mood='sad'), h=50)),
 B("By the afternoon, trucks arrive with concrete posts. The window is closing. He steps on the wire, and presses it down.",
   wall61('day', A('worker', 0.25, 'hold', 1), A('vopo61', 0.55, 'idle', 1), h=50, fx=["dust"]),
   [on("steps", scene=wall61('day', A('vopo61', 0.5, 'dig', 1), h=30))]),
 T([("SCHU", "Get back at once!", "angry"), ("SCHU", "I'm going to jump.")], wall61('day', h=30)),
 B("About four in the afternoon, he runs. He jumps the wire, throws down his gun, and dives into a West Berlin police van.",
   photo("schumann", "Conrad Schumann's leap, Bernauer Straße, 15 August 1961", wall61('day', A('vopo61', 0.5, 'run', 1), h=30), move='right', focus=[0.5, 0.4]),
   [on("four", card=BIG("16:00")), on("van", scene=street('day', A('vopo61', 0.6, 'run', 1, walk=[0.3, 0.7, 0, 2]), A('berliner61', 0.8, 'wave', -1)))]),
 B("A photographer catches the moment. The picture is called Leap into Freedom. It goes around the world.",
   photo("schumann", "'Leap into Freedom', 15 August 1961", wall61('day', h=30), move='out', focus=[0.5, 0.35],
         mark={"x": 0.5, "y": 0.35, "r": 0.12, "label": "Conrad Schumann"}), [on("world", sfx="riser")]),
 B("Hold on to Conrad Schumann. A guard who jumped out. Twenty eight years later, another guard will open the door.",
   gate('night', A('grenzer', 0.5, 'think', 1), light=False)),
]})

ch.append({"title": "Bernauer Street", "years": "August 1961", "mood": "grief", "beats": [
 B("Bernauer Street is a strange place. The houses on the south side are in the East. The pavement in front of them is in the West.",
   street('day', A('berlinerin', 0.4, 'idle', 1), col='#7a6e60'),
   [on("East", card=BIG("HOUSES: EAST")), on("West", card=BIG("PAVEMENT: WEST"))]),
 B("So people escape straight out of their own front doors and windows. On the eighteenth of August, Ulbricht orders the doors and ground floor windows bricked up.",
   street('day', A('worker', 0.4, 'dig', 1), A('vopo61', 0.6, 'rifle', -1), col='#6a6258'),
   [on("bricked", scene=photo("bernauer", "Bernauer Straße at the sector border", street('day', A('worker', 0.5, 'dig', 1), col='#6a6258')))]),
 B("West Berlin firemen hold out jumping sheets below the upper windows. People jump into them, from their own homes.",
   street('day', A('worker', 0.3, 'hold', 1), A('worker', 0.5, 'hold', -1), A('berliner61', 0.72, 'point', -1), col='#7a6e60')),
 B("At number forty eight lives Ida Siekmann. She is a nurse, a widow, fifty eight years old. Her sister lives a few blocks away, in the West.",
   room('day', A('berlinerin', 0.45, 'think', 1, spec={"hair": "#a8a49a"}), wall='#6a5a4a', lamp=0),
   [on("Siekmann", card=NAME("Ida Siekmann", "nurse, Bernauer Straße 48"))]),
 B("On the twenty first of August, they start barring her entrance too.",
   street('day', A('worker', 0.45, 'dig', 1), A('vopo61', 0.65, 'idle', -1), col='#6a6258')),
 B("The next morning, she throws a quilt and a few things down into the street. Then she jumps, from the third floor, before the firemen can open their sheet.",
   card("22 AUGUST 1961", "BERNAUER STRASSE 48", "the day before her 59th birthday"),
   [on("quilt", scene=street('dawn', A('worker', 0.4, 'run', 1), col='#5a5048'))], date="22 AUGUST 1961"),
 B("She dies on the way to hospital. The day before her fifty ninth birthday. Ida Siekmann is the first person to die at the Berlin Wall.",
   street('dawn', col='#4a443e', weather='fog'), pause=1.4),
 B("Two days later, a twenty four year old tailor, Günter Litfin, tries to swim across the river Spree to the West. That day, the police have received orders to shoot.",
   S('dusk', [town('#4a4844', 200), {"type": "sea", "y": 0.72, "depth": 0.5}, actors(A('vopo61', 0.7, 'aim', -1))]),
   [on("Litfin", card=NAME("Günter Litfin", "tailor, aged 24"))]),
 B("He is shot and killed. The first person shot dead at the Wall.",
   S('dusk', [town('#3e3c3a', 200), {"type": "sea", "y": 0.72, "depth": 0.5}], weather='fog'), pause=1.4),
 B("The Wall is eleven days old.", card("11 DAYS", "2 DEAD", "August 1961", 200)),
]})

ch.append({"title": "Tanks at Checkpoint Charlie", "years": "October 1961", "mood": "war", "beats": [
 B("Now the stakes go up. Way up. And it starts with a night at the opera.",
   street('night', A('politician', 0.5, 'idle', 1, spec={"hair": "#5a4030"}), col='#3a3834')),
 B("Sunday, the twenty second of October 1961. An American diplomat in West Berlin, Allan Lightner, goes to the crossing called Checkpoint Charlie. He has tickets for the opera in the East.",
   gate('night', A('politician', 0.35, 'hold', 1, prop='paper'), A('grenzer', 0.6, 'point', -1), sign="YOU ARE LEAVING|THE AMERICAN SECTOR", light=False),
   [on("Lightner", card=NAME("E. Allan Lightner", "US diplomat, West Berlin")), on("opera", card=BIG("OPERA TICKETS"))], date="22 OCTOBER 1961"),
 B("East German guards want to see his papers. The Americans say only the Soviets may check them. Neither side gives way.",
   gate('night', A('politician', 0.38, 'cross', 1), A('grenzer', 0.6, 'hips', -1), sign="YOU ARE LEAVING|THE AMERICAN SECTOR", light=False)),
 T([("GREN", "Papers, please."), ("LIGHT", "Not to you. Get me a Soviet officer."), ("GREN", "Then no opera tonight.")],
   gate('night', sign="YOU ARE LEAVING|THE AMERICAN SECTOR", light=False)),
 B("Within days, American tanks roll up to the checkpoint.",
   photo("ustanks", "US tanks at Checkpoint Charlie, October 1961", tanks('day', '#4a5236', facing=1), move='left')),
 B("A Soviet commander warns them in writing. We have tanks too.",
   doc("letter", "Soviet commandant Colonel Solovyev, October 1961", ["Such actions can provoke", "corresponding actions from our side.", "We have tanks too."], hl=2)),
 B("Then thirty three Soviet tanks drive to the Brandenburg Gate. Are they really Soviet? An American lieutenant, Vern Pike, is sent to find out. He climbs into one, and comes out with a Red Army newspaper.",
   S('day', [{"type": "bgate", "x": 0.5, "y": 0.72, "s": 0.6, "depth": 0.3}, {"type": "land", "kind": "street", "y": 0.78, "depth": 0.55}, {"type": "tank", "x": 0.75, "y": 0.92, "s": 0.8, "n": 3, "col": "#3e4a34", "facing": -1, "star": "#c8102e", "depth": 0.65}]),
   [on("Pike", scene=tanks('dusk', '#3e4a34', star="#c8102e", facing=-1, who=(A('us_soldier61', 0.75, 'hold', -1, prop='paper'),))),
    on("newspaper", card=BIG("PROOF: A RED ARMY NEWSPAPER"))]),
 B("Friday, the twenty seventh of October. Ten Soviet tanks and ten American tanks face each other, about a hundred yards apart, across a street in the middle of Berlin.",
   photo("sovtanks", "Soviet tanks near Checkpoint Charlie, October 1961", tanks('day', '#3e4a34', star="#c8102e", facing=-1), move='right'),
   [on("Ten", scene=card("10 vs 10", "TANKS", "≈ 100 yards apart, 27 October 1961", 180)), on("Berlin", sfx="tension")], date="27 OCTOBER 1961"),
 T([("GI", "What are they doing?"), ("GI2", "Same as us. Waiting."), ("GI", "For what?"), ("GI2", "For somebody to blink.")],
   tanks('night', '#4a5236', facing=1)),
 B("Behind the scenes, the president's brother, Robert Kennedy, talks with a Soviet intelligence officer. And on the twenty eighth, the tanks pull back.",
   room('night', A('politician', 0.38, 'point', 1, spec={"hair": "#6a4a2a"}), A('soviet_officer', 0.62, 'think', -1), wall='#3a3a40'),
   [on("pull", scene=photo("sovtanksleave", "Soviet tanks leave Checkpoint Charlie, 28 October 1961", tanks('day', '#3e4a34', star="#c8102e", facing=1), move='left'))]),
 B("The world came within a hundred yards of a war. It began with a man who wanted to see an opera.",
   card("100 YARDS", "FROM WAR", "over a ticket check", 180)),
]})

ch.append({"title": "An Hour on the Death Strip", "years": "17 August 1962", "mood": "grief", "beats": [
 B("A year passes. The barbed wire becomes a real wall. Behind it, a second wall is built further into the East. Houses in between are knocked down. The empty ground between the two is raked sand, with no cover anywhere.",
   wall61('day', A('worker', 0.4, 'dig', 1), houses=False, h=160),
   [on("knocked", scene=wall75('day', strip=True, tower=0.75)), on("raked", sfx="tension")]),
 B("People call it the death strip.", wall75('dusk', strip=True, tower=0.3, light=False), pause=0.8),
 B("Peter Fechter is an eighteen year old bricklayer in East Berlin. His older sister married and lives in the West. The Wall cut him off from her.",
   street('day', A('worker', 0.45, 'idle', 1, spec={"hair": "#3a2a1a"}), col='#6a6258'),
   [on("Fechter", card=NAME("Peter Fechter", "bricklayer, aged 18"))]),
 B("Friday, the seventeenth of August 1962. Fechter and his workmate Helmut Kulbeik hide in a carpenter's workshop near the Wall on Zimmer Street, close to Checkpoint Charlie.",
   room('day', A('worker', 0.4, 'think', 1), A('worker', 0.6, 'idle', -1, spec={"hair": "#8a6a3a"}), wall='#6a5a42', lamp=0, papers=0),
   [on("Kulbeik", card=NAME("Helmut Kulbeik", "his workmate"))], date="17 AUGUST 1962"),
 T([("HELM", "When they look away. Out the window, and run."), ("PETER", "And the wall at the end?"), ("HELM", "Two metres. We climb.")],
   room('day', wall='#5a4a36', lamp=0, papers=0)),
 B("They jump out of the window, and run across the strip. Both reach the last wall. The guards open fire.",
   wall75('day', A('worker', 0.35, 'run', 1, walk=[0.15, 0.45, 0, 3]), A('worker', 0.5, 'run', 1, walk=[0.3, 0.6, 0, 3]), strip=True),
   [on("fire", scene=wall75('day', A('grenzer', 0.3, 'aim', 1), strip=True, tower=0.15), sfx="impact")]),
 B("Kulbeik makes it over. Peter Fechter is hit while he is still climbing. He falls back, on the eastern side.",
   wall75('day', strip=True, fx=["dust"]), pause=1.0),
 B("For about an hour, he lies there, in full view of hundreds of people on the western side, and of the press. He screams for help. West Berlin police throw him bandages. He cannot reach them.",
   wall75('day', A('berliner61', 0.3, 'point', 1), A('berlinerin', 0.5, 'idle', 1), crowd=50, graffiti=False),
   [on("hour", scene=card("≈ 1 HOUR", "NO HELP CAME", "Zimmerstraße, 17 August 1962", 170)),
    on("bandages", scene=wall75('day', A('berliner61', 0.4, 'hold', 1), A('berliner61', 0.6, 'point', 1, spec={"hair": "#8a6a3a"}), crowd=30))]),
 B("Nobody crosses to him. The Westerners fear the guns of the East. The East German guards fear the guns of the West. An American officer at the scene is ordered to stand firm, and do nothing.",
   wall75('day', A('us_soldier61', 0.3, 'idle', 1), A('grenzer', 0.72, 'rifle', -1), strip=True)),
 B("Peter Fechter bleeds to death at the foot of the Wall. He is eighteen.",
   photo("fechtercross", "The memorial at the spot where Peter Fechter died, Zimmerstraße", wall75('dusk', strip=True), move='in'), pause=1.6),
 B("Hundreds of West Berliners gather and shout at the guards. Murderers. An American magazine, Time, writes of the Wall of Shame. The name sticks.",
   wall75('dusk', crowd=80), [on("Murderers", sfx="tension"), on("Shame", card=BIG("\"WALL OF SHAME\""))]),
 B("Thirty five years later, two of the guards will stand trial. They will say that if they could take it back, they would.",
   room('day', A('grenzer', 0.5, 'think', 1, spec={"hair": "#a8a49a"}), wall='#5a5a5a', lamp=0)),
]})

ch.append({"title": "Under, Over and Through", "years": "1962–1964", "mood": "hope", "beats": [
 B("So East Germans stop running at the Wall. They start going under it, over it, and through it.",
   wall75('night', strip=True, tower=0.6, light=True)),
 B("In April 1963, a nineteen year old called Wolfgang Engels steals a Soviet armoured personnel carrier, and drives it straight into the Wall.",
   tanks('dusk', '#3e4a34', star="#c8102e", facing=1),
   [on("Engels", card=NAME("Wolfgang Engels", "aged 19, April 1963"))]),
 B("It gets stuck in the barbed wire. He is shot and badly hurt. A West German policeman fires back at the guards, and pulls him out.",
   wall61('night', A('berliner61', 0.4, 'hold', 1), houses=False, h=120)),
 B("Others use hot air balloons. Wires to slide along. A sports car whose windscreen breaks away, so it can race under the barrier at a checkpoint.",
   gate('day', A('berliner89', 0.3, 'point', 1), open_=0, light=False),
   [on("balloons", scene=S('night', [town('#2a2a30', 220), {"type": "fire", "x": 0.5, "y": 0.3, "r": 120, "depth": 0.3}], fx=["light"])),
    on("car", scene=gate('day', light=False, open_=0))]),
 B("And they dig. At least seventy tunnels are dug under the Wall. Only nineteen work. About four hundred people escape through them.",
   S('night', [{"type": "land", "kind": "mud", "y": 0.42, "depth": 0.5}, actors(A('berliner89', 0.4, 'dig', 1, prop='shovel', h=0.5, y=0.9), A('berliner61', 0.62, 'hold', -1, prop='lamp', h=0.5, y=0.9))]),
   [on("seventy", scene=card("70+ TUNNELS", "19 WORKED", "about 400 people escaped", 170))]),
 B("The longest starts in the basement of an empty bakery, at ninety seven Bernauer Street, on the western side.",
   photo("tunnel", "Tunnel 57 under Bernauer Straße, 1964", S('night', [{"type": "land", "kind": "mud", "y": 0.4, "depth": 0.5}]), move='in')),
 B("Thirty five West Berliners dig it, from April to October 1964. Many are students. One of them, Reinhard Furrer, will later fly into space as an astronaut.",
   S('night', [{"type": "land", "kind": "mud", "y": 0.42, "depth": 0.5}, actors(A('berliner89', 0.35, 'dig', 1, prop='shovel', h=0.5, y=0.9), A('berliner89', 0.55, 'dig', -1, prop='shovel', h=0.5, y=0.9, spec={"hair": "#c8a060"}))]),
   [on("Furrer", card=NAME("Reinhard Furrer", "tunnel digger, later an astronaut"))]),
 B("It is a hundred and forty five metres long, twelve metres down. It comes up in an old outhouse in a courtyard in the East.",
   card("145 M", "LONG", "12 metres underground", 200)),
 T([("DIG1", "Where does it come out?"), ("DIG2", "An outhouse."), ("DIG1", "Freedom smells wonderful.")],
   S('night', [{"type": "land", "kind": "mud", "y": 0.42, "depth": 0.5}])),
 B("On the nights of the third and fourth of October 1964, fifty seven people crawl through it to the West.",
   S('night', [town('#2a2a2e', 200), {"type": "land", "kind": "street", "y": 0.8, "depth": 0.6}, actors(A('berlinerin', 0.35, 'run', 1), A('berliner61', 0.5, 'run', 1), A('berlinerin', 0.65, 'run', 1, spec={"hair": "#2a1d12"}))]),
   [on("fifty", card=BIG("57 ESCAPED"))], date="3–4 OCTOBER 1964"),
 B("Then the Stasi finds out. Border guards come to the courtyard. There is shooting, and an East German guard, Egon Schultz, is killed.",
   S('night', [town('#1e1e22', 220), {"type": "land", "kind": "street", "y": 0.8, "depth": 0.6}, actors(A('grenzer', 0.6, 'aim', -1))], fx=["smoke"]),
   [on("Schultz", card=NAME("Egon Schultz", "East German border guard"))]),
 B("The East calls it murder by West Berlin terrorists, and makes him a martyr. Only after 1990 do the files show the truth. He was hit by a bullet from one of his own comrades.",
   doc("newspaper", "~ 1964 ~ The East German version (in short)", ["Guard murdered", "by West Berlin terrorists"], hl=1),
   [on("truth", scene=doc("letter", "The Stasi's own files, read after 1990", ["Egon Schultz: hit by", "a shot from a fellow guard."], hl=1))]),
 B("The tunnel helper who fired, Christian Zobel, died believing he had killed him. Today one plaque remembers both the escape, and Egon Schultz.",
   S('day', [town('#7a6e60', 200), {"type": "land", "kind": "street", "y": 0.8, "depth": 0.6}]), pause=1.0),
]})

ch.append({"title": "Two Presidents at the Wall", "years": "1963–1987", "mood": "hope", "beats": [
 B("Wednesday, the twenty sixth of June 1963. John F. Kennedy comes to West Berlin. About four hundred and fifty thousand people fill the square in front of Schöneberg town hall.",
   photo("kennedy", "John F. Kennedy speaking in West Berlin, 26 June 1963", street('day', A('politician', 0.5, 'point', 1, spec={"hair": "#8a5a32"}), crowd=90)),
   [on("four", scene=card("≈ 450,000", "PEOPLE", "Rathaus Schöneberg, 26 June 1963", 170))], date="26 JUNE 1963"),
 B("He goes off his script, and says it in German.",
   street('day', crowd=120, col='#7a7468')),
 T([("JFK", "Ich bin ein Berliner!"), ("JFK", "Let them come to Berlin.")], street('day', crowd=100, col='#6a665e')),
 B("You may have heard that he called himself a jelly doughnut. He did not. In Berlin that doughnut has a different name, and nobody in the crowd laughed. The story only appeared twenty years later.",
   doc("letter", "The doughnut story", ["\"Berliner\" = a doughnut?", "In Berlin it is called a Pfannkuchen.", "A legend, born ~20 years later."], hl=2)),
 B("The Wall keeps growing. Its final version, built from 1975, is made of forty five thousand concrete sections, each three point six metres high. A smooth pipe runs along the top, so no hand can grip it.",
   wall75('day', graffiti=False),
   [on("forty", scene=card("45,000", "CONCRETE SECTIONS", "each 3.6 m high, 1.2 m wide", 170)), on("pipe", scene=wall75('day', A('grenzer', 0.5, 'point', 1), graffiti=False))]),
 B("By 1989, there are three hundred and two watchtowers. The western side fills with graffiti. The eastern side, facing the death strip, stays bare.",
   photo("strip84", "The death strip seen from West Berlin, 1984", wall75('day', strip=True, tower=0.3), move='right'),
   [on("graffiti", scene=wall75('day', A('berliner89', 0.4, 'point', 1), graffiti=True))]),
 B("Meanwhile, Harald Jäger joins the Stasi, the secret police, in 1964. In 1981 he becomes a major. His thesis, to become a major, has a title of more than fifty words, in English.",
   room('day', A('passport_officer', 0.45, 'hold', 1, prop='paper'), wall='#5e5a4e'),
   [on("fifty", scene=doc("letter", "Harald Jäger's thesis title (part of it)", ["The education of specialist forces,", "security and counter-terrorism", "in the border customs offices", "of the Customs Administration of the GDR", "as a prerequisite for..."], hl=0))]),
 T([("STASI", "Jäger. Your thesis title is longer than the Wall."), ("STASI2", "He's still reading it out.")],
   room('day', wall='#4e4a42')),
 B("Friday, the twelfth of June 1987. Another American president comes. Ronald Reagan speaks at the Brandenburg Gate at two in the afternoon, behind two panes of bulletproof glass.",
   photo("reagan", "Ronald Reagan at the Brandenburg Gate, 12 June 1987", S('day', [{"type": "bgate", "x": 0.5, "y": 0.75, "s": 0.6, "depth": 0.3}, {"type": "land", "kind": "street", "y": 0.8, "depth": 0.55}, actors(A('politician', 0.5, 'point', 1, spec={"hair": "#3a2a1a"}))])),
   [on("glass", card=BIG("BULLETPROOF GLASS"))], date="12 JUNE 1987"),
 T([("REAGAN", "Mr. Gorbachev, open this gate!"), ("REAGAN", "Mr. Gorbachev, tear down this wall!")],
   S('day', [{"type": "bgate", "x": 0.5, "y": 0.78, "s": 0.65, "depth": 0.3}, {"type": "bwall", "y": 0.9, "h": 200, "depth": 0.5, "seed": sd()}])),
 B("The Wall does not move. And in East Berlin, the leadership refuses all but cosmetic change.",
   wall75('dusk', strip=True, tower=0.6)),
]})

ch.append({"title": "The Last Shot", "years": "February 1989", "mood": "grief", "beats": [
 B("Chris Gueffroy is twenty years old. A former gymnast, now a waiter in East Berlin. He dreamed of being an actor, or a pilot.",
   room('night', A('berliner89', 0.45, 'hold', 1, prop='cup', spec={"hair": "#3a2a1a"}), wall='#5a4a5a'),
   [on("Gueffroy", card=NAME("Chris Gueffroy", "waiter, aged 20"))]),
 B("He refused to train as an army officer. So he was not allowed to go to university.",
   room('day', A('berliner89', 0.4, 'shrug', 1), A('sed_official', 0.62, 'cross', -1), wall='#5a5a50', lamp=0)),
 B("In early 1989, he and his friend Christian Gaudian come to believe two things. That the order to shoot has been lifted. And that the Swedish prime minister is on a state visit to East Berlin.",
   room('night', A('berliner89', 0.38, 'think', 1), A('berliner89', 0.6, 'point', -1, spec={"hair": "#8a6a3a"}), wall='#4a3e4a'),
   [on("Gaudian", card=NAME("Christian Gaudian", "his friend"))]),
 T([("CHRIS", "The shooting order has been lifted."), ("CHRISF", "And the Swedish prime minister is here."), ("CHRIS", "Then it's now.")],
   room('night', wall='#3e3440')),
 B("Neither is true. The order is still in force. The Swedish prime minister has already left.",
   doc("letter", "The truth, February 1989", ["Order to shoot: still in force.", "The foreign visitor: already left."], hl=0)),
 B("The night of the fifth to the sixth of February 1989. A canal in the south of the city. They reach the last metal fence.",
   wall75('night', A('berliner89', 0.35, 'run', 1, walk=[0.2, 0.45, 0, 3]), A('berliner89', 0.5, 'run', 1, walk=[0.35, 0.6, 0, 3]), strip=True, tower=0.75, light=True),
   date="6 FEBRUARY 1989"),
 B("The border troops open fire. Chris Gueffroy is hit twice in the chest, and dies in the border strip. Gaudian is wounded, arrested, and sentenced to three years.",
   wall75('night', strip=True, tower=0.75, light=True, weather='fog'), pause=1.6),
 B("The four guards receive an award, and a bonus of a hundred and fifty marks each.",
   doc("letter", "February 1989 (in short)", ["Four border guards:", "an award for good performance,", "150 marks each."], hl=2)),
 B("Chris Gueffroy is the last person shot dead trying to cross the Berlin Wall. A month later, a man called Winfried Freudenberg dies when his homemade gas balloon crashes. He is the last to die escaping.",
   photo("gueffroy", "The memorial to Chris Gueffroy on the Britz canal", wall75('dawn', strip=True), move='in'),
   [on("Freudenberg", scene=S('night', [town('#1e2028', 240), {"type": "fire", "x": 0.6, "y": 0.25, "r": 80, "depth": 0.3}], weather='fog'))]),
 B("The Wall has nine months left.", card("9 MONTHS", "LEFT", "February 1989", 200), pause=1.0),
]})

ch.append({"title": "The Summer the Fence Opened", "years": "May–November 1989", "mood": "clock", "beats": [
 B("The first crack is not in Berlin at all. It is in Hungary. In May 1989, the Hungarians start taking down their fence with Austria.",
   S('day', [{"type": "hills", "y": 0.56, "n": 3, "seed": sd(), "depth": 0.2}, {"type": "land", "kind": "grass", "y": 0.72, "depth": 0.6}, {"type": "fence", "y": 0.86, "h": 220, "depth": 0.6}, actors(A('grenzer', 0.5, 'rifle', 1, spec={"coat": "#5a6a4a"}))]),
   [on("Hungary", scene=OFF, hl=["Hungary"], color="#2a8a4a"), on("Austria", hl=["Austria"], color="#2a6ab0"),
         on("fence", scene=S('day', [{"type": "hills", "y": 0.56, "n": 3, "seed": sd(), "depth": 0.2}, {"type": "land", "kind": "grass", "y": 0.72, "depth": 0.6}, {"type": "fence", "y": 0.86, "h": 220, "broken": 0.5, "depth": 0.6}, actors(A('worker', 0.4, 'dig', 1))]))],
   cam=MAP(16.5, 48.5, 6000)),
 B("On the nineteenth of August, at a so called Pan European Picnic, a border gate is opened. East Germans on holiday in Hungary start walking through. In September, more than thirteen thousand get out to Austria.",
   S('day', [{"type": "forest", "y": 0.66, "n": 30, "seed": sd(), "h": 150, "depth": 0.4}, {"type": "land", "kind": "grass", "y": 0.74, "depth": 0.6}, {"type": "fence", "y": 0.86, "h": 200, "broken": 0.45, "depth": 0.6},
              actors(A('berliner89', 0.3, 'walk', 1, walk=[0.2, 0.6, 0, 5]), A('berlinerin', 0.45, 'walk', 1, walk=[0.3, 0.75, 0, 5]))]),
   [on("thirteen", scene=card("13,000 +", "THROUGH HUNGARY", "September 1989", 180))], date="19 AUGUST 1989"),
 B("Thousands more crowd into the West German embassy in Prague. On the thirtieth of September, the West German foreign minister, Hans Dietrich Genscher, comes out on its balcony.",
   S('dusk', [town('#6a5e50', 260), {"type": "land", "kind": "street", "y": 0.8, "depth": 0.55}, {"type": "crowd", "y": 0.96, "n": 120, "hats": False, "depth": 0.8}, actors(A('politician', 0.5, 'wave', 1, y=0.55, h=0.4, spec={"hair": "#d8d3cb", "glasses": 1}))]),
   [on("Genscher", card=NAME("Hans-Dietrich Genscher", "West German foreign minister"))], date="30 SEPTEMBER 1989"),
 B("He says, we have come to tell you that today, your departure... and the rest is drowned out by cheering.",
   S('dusk', [town('#5a5048', 260), {"type": "crowd", "y": 0.96, "n": 160, "hats": False, "depth": 0.8}], fx=["light"]), [on("cheering", sfx="crowd")]),
 B("Saturday, the seventh of October. East Germany turns forty. The Soviet leader Mikhail Gorbachev comes to the party. And young members of the party's own youth movement start chanting at him.",
   photo("gorby", "Mikhail Gorbachev arrives in East Berlin, 6 October 1989", street('day', A('soviet_officer', 0.5, 'wave', 1), crowd=60)),
   [on("Gorbachev", card=NAME("Mikhail Gorbachev", "Soviet leader"))], date="7 OCTOBER 1989"),
 T([("FDJ", "Gorby, help us! Gorby, save us!"), ("FDJ2", "Gorby! Gorby!")], street('night', crowd=100, col='#3a3834')),
 B("The East German leader, Erich Honecker, has told Gorbachev they have no need of his reforms. Gorbachev warns him.",
   room('day', A('sed_official', 0.38, 'cross', 1, spec={"glasses": 1, "hair": "#d8d3cb"}), A('politician', 0.62, 'point', -1, spec={"hair": "#3a2a1a"}), wall='#6a5a4a', lamp=0),
   [on("Honecker", card=NAME("Erich Honecker", "East German leader since 1971"))]),
 T([("HON", "We have done our perestroika."), ("GORB", "He who is too late is punished by life.")],
   room('day', wall='#5a4a3e', lamp=0)),
 B("Monday, the ninth of October. Leipzig. The police and the army are allowed to use force. Seventy thousand people march anyway. There is no bloodbath.",
   photo("leipzig", "A Monday demonstration in Leipzig, October 1989", street('night', crowd=150, col='#2e2c2a'), move='left'),
   [on("Seventy", scene=card("70,000", "MARCH IN LEIPZIG", "9 October 1989", 180))], date="9 OCTOBER 1989"),
 B("Nine days later, Honecker is pushed out. His successor, Egon Krenz, promises change. People do not believe him. On the fourth of November, a great demonstration fills Alexanderplatz in East Berlin.",
   street('day', crowd=160, col='#5a5650'),
   [on("Krenz", card=NAME("Egon Krenz", "new East German leader")), on("Alexanderplatz", card=BIG("4 NOVEMBER: ALEXANDERPLATZ"))]),
 B("On the sixth, the government publishes a new draft travel law. It changes almost nothing. The mayor of West Berlin calls it complete trash.",
   doc("letter", "Draft travel law, 6 November 1989 (in short)", ["Travel: still by permission.", "Approval: still unclear.", "Hard currency: still uncertain."], hl=0),
   [on("trash", card=BIG("\"COMPLETE TRASH\""))]),
 B("The government needs a new law, fast. So somebody writes one. In a hurry.",
   room('night', A('clerk', 0.5, 'hold', 1, prop='paper'), wall='#4a4a46')),
]})

ch.append({"title": "The Note", "years": "9 November 1989, 18:00–20:00", "mood": "clock", "beats": [
 B("The new rules are drafted by officials at the Interior Ministry and the Stasi. East Germans may apply to travel, without the old conditions, and leave through any crossing, including into West Berlin.",
   room('day', A('clerk', 0.38, 'hold', 1, prop='paper'), A('passport_officer', 0.6, 'point', -1), wall='#5a5a52')),
 B("The rules are to take effect the next day. The text is not to be released before the next morning.",
   doc("letter", "The new travel rules (in short)", ["In force: from the next day.", "Not to be published", "before the next morning."], hl=0)),
 B("Thursday, the ninth. Egon Krenz reads the text to some Politburo members during a cigarette break. Schabowski is not there.",
   room('day', A('sed_official', 0.38, 'hold', 1, prop='paper', spec={"hair": "#3a3028"}), A('sed_official', 0.6, 'hold', -1, prop='cup', spec={"hair": "#a8a49a"}), wall='#5e544a'),
   [on("cigarette", card=BIG("A CIGARETTE BREAK"))], date="9 NOVEMBER 1989"),
 B("Shortly before his press conference, Krenz hands Schabowski the note. No instructions on what to do with it.",
   room('day', A('sed_official', 0.38, 'hold', 1, prop='paper', spec={"hair": "#3a3028"}), A('sed_official', 0.6, 'idle', -1), wall='#4e4840'),
   [on("note", scene=photo("zettel", "Schabowski's note, 9 November 1989", doc("letter", "The note", ["Travel abroad...", "all border crossings..."]), move='in'))]),
 T([("KRENZ", "Here. The new travel rules."), ("SCHAB", "Good. I'll mention them.")],
   room('day', wall='#4a4438')),
 B("Schabowski spent most of his career as a party newspaper editor. He said later that to give a press conference, all you need is to speak German and read a text without mistakes.",
   press('day', A('sed_official', 0.5, 'idle', 1), n=10)),
 B("Six in the evening. The press conference begins, live on East German television and radio. For almost an hour, it is party business.",
   card("18:00", "EAST BERLIN", "the press conference begins, live"),
   [on("nothing", scene=press('day', A('sed_official', 0.5, 'think', 1), n=40))]),
 T([("JOUR2", "Is he still talking about the Central Committee?"), ("JOUR3", "Wake me up at seven.")], press('day', n=35)),
 B("Six fifty three. An Italian reporter, Riccardo Ehrman, asks about the travel law. Schabowski remembers the note, and starts reading it out.",
   card("18:53", "THE QUESTION", "Riccardo Ehrman, ANSA"),
   [on("Ehrman", scene=press('day', A('reporter', 0.4, 'point', 1, spec={"female": 0, "hair": "#8a8478", "hairStyle": "short"}), A('sed_official', 0.65, 'hold', -1, prop='paper'), n=30)),
    on("reading", card=NAME("Riccardo Ehrman", "Italian news agency ANSA"))]),
 B("Then the question. When does it take effect? Either Ehrman or a German reporter, Peter Brinkmann, asks it. They both say it was them.",
   press('day', A('reporter', 0.35, 'point', 1, spec={"female": 0, "hair": "#3a2a1a", "hairStyle": "short"}), A('sed_official', 0.65, 'think', -1, prop='paper'), n=30),
   [on("Brinkmann", card=NAME("Peter Brinkmann", "Bild-Zeitung"))]),
 B("Schabowski hesitates for a few seconds. He scans the note. It does not say when in so many words. So he assumes.",
   photo("schabowski", "9 November 1989", press('day', A('sed_official', 0.5, 'think', 1, prop='paper')), move='out', focus=[0.5, 0.35])),
 T([("SCHAB", "As far as I know... immediately. Without delay.")], press('day', n=30)),
 B("Someone asks: does it apply to West Berlin too? He shrugs, and reads point three. Yes, it does.",
   doc("letter", "Point 3 of the note (in short)", ["Permanent departures may go through", "all border crossings", "of the GDR to West Germany", "and to West Berlin."], hl=3)),
 B("Then a British reporter, Daniel Johnson of the Daily Telegraph, asks what this means for the Berlin Wall. Schabowski sits frozen. Then he talks about disarmament. At seven o'clock, he ends the press conference.",
   press('day', A('sed_official', 0.5, 'idle', 1, mood='worried'), n=30),
   [on("seven", scene=card("19:00", "PRESS CONFERENCE OVER", "journalists run for the phones"))]),
 B("Ehrman phones his office in Rome. He shouts, the Berlin Wall has fallen. It has not. Not yet.",
   room('night', A('reporter', 0.45, 'hold', 1, spec={"female": 0, "hair": "#8a8478", "hairStyle": "short"}), wall='#5a4a3a'),
   [on("shouts", sfx="riser")]),
 B("Four minutes after seven, a West German news agency reports that East Germans can cross immediately. At seventeen past seven, it is on West German television. At eight, it leads the main evening news.",
   TV('night', A('berliner89', 0.3, 'idle', 1)),
   [on("seventeen", scene=card("19:17", "ZDF HEUTE", "the news is on TV")), on("eight", scene=card("20:00", "ARD TAGESSCHAU", "the lead story"))]),
 B("And most East Germans watch West German television. So all over East Berlin, people start heading for the six crossings in the Wall.",
   TV('night', A('berliner89', 0.3, 'walk', 1, walk=[0.3, 0.1, 0, 3]), A('berlinerin', 0.45, 'idle', 1)),
   [on("coats", scene=street('night', A('berliner89', 0.3, 'walk', 1, walk=[0.1, 0.6, 0, 5]), A('berlinerin', 0.45, 'walk', 1, walk=[0.2, 0.7, 0, 5]), col='#2e2c2a'))]),
]})

ch.append({"title": "The Gate at Bornholmer Street", "years": "9 November 1989, 20:00–23:30", "mood": "tension", "beats": [
 B("Bornholmer Street. A crossing on a bridge over the railway lines, in the north of the city. Harald Jäger is forty six now, a lieutenant colonel, and the head of passport control.",
   photo("bornholmer", "The Bornholmer Straße crossing, November 1989", gate('night', A('passport_officer', 0.55, 'idle', 1)), move='left'),
   [on("Jäger", card=NAME("Harald Jäger", "lieutenant colonel, aged 46"))]),
 B("That day, a major, Manfred Sens, gave the guards the usual order. Trespassers are to be arrested, or eliminated.",
   doc("letter", "Order of the day, 9 November 1989 (in short)", ["Border violators", "to be arrested", "or eliminated."], hl=2)),
 B("Now people are arriving at the gate. A few hundred. Then thousands.",
   gate('night', A('grenzer', 0.6, 'idle', -1), crowd=40),
   [on("thousands", scene=gate('night', crowd=120))]),
 T([("CROWD1", "Open the gate!"), ("CROWD2", "Schabowski said we can!"), ("GREN2", "Sir, what do we do?", "worried")],
   gate('night', crowd=100)),
 B("Jäger phones his superior. The answer: turn them away. There is no new order. Nobody has told the border anything.",
   room('night', A('passport_officer', 0.45, 'hold', 1, prop='paper'), wall='#4a4e44'),
   [on("phones", sfx="tension")]),
 T([("JAGER", "There are thousands here."), ("BOSS", "Send them home."), ("JAGER", "They won't go home.")],
   room('night', wall='#3e4238')),
 B("Twenty past nine. To let off some pressure, the guards let a few of the loudest people through.",
   card("21:20", "BORNHOLMER STRASSE", "the first few are let out"),
   [on("loudest", scene=gate('night', A('berliner89', 0.5, 'walk', 1, walk=[0.3, 0.7, 0, 4]), open_=0.3, crowd=80))]),
 B("But there is a trick. Jäger has their passports stamped invalid. These people are being thrown out of their own country, and nobody tells them.",
   doc("letter", "The stamp (what it meant)", ["Passport stamped over the photo:", "invalid.", "No way back."], hl=2)),
 T([("GREN2", "Do we tell them they can't come back?"), ("GREN3", "Nobody told us to.")], gate('night', crowd=60)),
 B("The crowd keeps growing. They chant that Schabowski said they could go. The few guards are vastly outnumbered.",
   gate('night', crowd=160), [on("chant", sfx="crowd")]),
 B("Jäger keeps phoning. Nobody up the chain will take responsibility. Nobody will give the order to shoot. And nobody will give the order to open.",
   room('night', A('passport_officer', 0.45, 'think', 1), wall='#3a3e36'),
   [on("shoot", card=BIG("NO ORDER TO SHOOT")), on("open", card=BIG("NO ORDER TO OPEN"))]),
 B("He has a handful of men. Outside, thousands. If the gate stays shut, he believes, people in the crowd could die. And so could his own men.",
   gate('night', A('grenzer', 0.45, 'idle', 1), A('grenzer', 0.58, 'idle', 1), crowd=180)),
 B("The order that day said eliminate. The man in charge decides not to.",
   gate('night', A('passport_officer', 0.5, 'think', 1), crowd=120), pause=1.2),
 B("Eleven thirty at night. Harald Jäger, without orders from anyone, gives his own. Open everything.",
   card("23:30", "BORNHOLMER STRASSE", "Thursday, 9 November 1989"),
   [on("Open", scene=gate('night', raise_=[0, 2.5], crowd=150), sfx="braam")]),
 T([("JAGER", "Open it. Open everything."), ("GREN2", "Everything, sir?"), ("JAGER", "Everything.")], gate('night', open_=1, crowd=140)),
 B("The barrier goes up. In the next hour, about twenty thousand people cross the bridge without being checked. That is about five people every second.",
   gate('night', open_=1, crowd=200, fx=["light"]),
   [on("twenty", scene=card("≈ 20,000", "IN ONE HOUR", "about 5 people every second", 170))]),
 B("To be fair to history: a Stasi colonel, Heinz Schäfer, later said he opened his own crossing in the south of the city a few hours earlier. But Bornholmer Street is the one the world remembers.",
   gate('night', A('passport_officer', 0.5, 'idle', 1, spec={"hair": "#a8a49a"}), open_=1, light=False)),
]})

ch.append({"title": "The Night the Wall Came Down", "years": "9 November 1989 – 3 October 1990", "mood": "hope", "beats": [
 B("At the other crossings, the guards give in too. On the western side, people wait with flowers and champagne.",
   street('night', A('berliner89', 0.35, 'toast', 1, prop='cup'), A('berlinerin', 0.55, 'toast', -1, prop='cup'), crowd=120, col='#2a2a2e'),
   [on("champagne", sfx="crowd")]),
 B("Earlier that night, a West German news anchor, Hanns Joachim Friedrichs, had told the country it was a historic day. The gates in the Wall, he said, stand wide open.",
   TV('night', A('berlinerin', 0.3, 'idle', 1, mood='shock'))),
 B("Soon, West Berliners climb on top of the Wall. Young East Germans climb up and join them.",
   photo("bgate89", "East and West Germans at the Brandenburg Gate, 1989", wall75('night', crowd=100, graffiti=True, gate=True), move='right'),
   [on("join", scene=wall75('night', A('berliner89', 0.4, 'wave', 1, y=0.62, h=0.45), A('berlinerin', 0.55, 'wave', -1, y=0.62, h=0.45), crowd=120, graffiti=True, gate=True))]),
 B("That night, people start chipping pieces off with whatever tools they have. Berliners call them wall woodpeckers.",
   photo("peckers", "A 'wall woodpecker' at the Berlin Wall", wall75('day', A('berliner89', 0.45, 'dig', 1), graffiti=True), move='in'),
   [on("woodpeckers", card=BIG("MAUERSPECHTE"))]),
 T([("PECK1", "Got a piece!"), ("PECK2", "That's my bit. I've been chipping it for an hour.")],
   wall75('day', graffiti=True, gap=0.5)),
 B("On the twenty second of December, the Brandenburg Gate opens. The West German chancellor, Helmut Kohl, walks through it.",
   S('day', [{"type": "bgate", "x": 0.5, "y": 0.78, "s": 0.7, "depth": 0.3}, {"type": "land", "kind": "street", "y": 0.82, "depth": 0.55}, {"type": "crowd", "y": 0.98, "n": 120, "hats": False, "depth": 0.8},
              actors(A('politician', 0.5, 'walk', 1, walk=[0.35, 0.55, 0, 5], spec={"hair": "#5a5650", "glasses": 1}))], weather='rain'),
   [on("Kohl", card=NAME("Helmut Kohl", "West German chancellor"))], date="22 DECEMBER 1989"),
 B("And not everyone in the West is happy. Margaret Thatcher had told Gorbachev in private that she did not want a united Germany. France's president, François Mitterrand, was afraid of it too.",
   room('day', A('politician', 0.4, 'cross', 1, spec={"female": 1, "hairStyle": "flowing", "hair": "#c8a868", "coat": "#2a3a6a"}), A('politician', 0.62, 'think', -1, spec={"hair": "#d8d3cb"}), wall='#4a4a5a', lamp=0),
   [on("Thatcher", card=NAME("Margaret Thatcher", "British prime minister"))]),
 B("In June 1990, the border troops start knocking the Wall down officially. About one point seven million tonnes of rubble.",
   wall75('day', A('worker', 0.4, 'dig', 1), gap=0.55, graffiti=True, fx=["dust"]),
   [on("tonnes", scene=card("1,700,000", "TONNES OF RUBBLE", "the Wall, demolished", 170))]),
 B("On the third of October 1990, three hundred and thirty nine days after that press conference, Germany is one country again.",
   OFF, [on("Germany", hl=["West Germany", "East Germany"], color="#d4a72c"), on("thirty", card=BIG("339 DAYS"))], cam=MAP(10.5, 51.2, 4000), date="3 OCTOBER 1990"),
 B("The Wall stood for twenty eight years. At least a hundred and forty people died at it. About five thousand escaped over it, under it, or through it.",
   card("28 YEARS", "140+ DEAD · ≈ 5,000 ESCAPED", "the Berlin Wall, 1961–1989", 170), pause=1.0),
]})

ch.append({"title": "What the Wall Remembers", "years": "After 1990", "mood": "grief", "beats": [
 B("And the people in this story? Günter Schabowski is thrown out of his own party. Old comrades call him a wryneck, a bird that can turn its head almost all the way round.",
   room('day', A('sed_official', 0.45, 'think', 1, spec={"hair": "#d8d3cb"}), wall='#5a5650', lamp=0),
   [on("wryneck", card=BIG("WENDEHALS: THE WRYNECK"))]),
 B("In 1997, he is convicted for the killings at the border, with Egon Krenz. He accepts his moral guilt. He serves about a year in prison, and is pardoned. He dies in Berlin in 2015, aged eighty six.",
   room('day', A('sed_official', 0.5, 'idle', 1, spec={"hair": "#e8e4dc"}), wall='#4a4a4a', lamp=0),
   [on("1997", card=BIG("1997: CONVICTED"))]),
 B("After the Wall falls, Harald Jäger is out of work. In 1997, he and his wife save up enough to open a newspaper shop in Berlin.",
   S('day', [town('#7a7468', 200), {"type": "shopfront", "x": 0.5, "y": 0.84, "w": 1000, "h": 440, "text": "ZEITUNGEN", "signCol": "#2a4a6a", "depth": 0.5}, actors(A('civilian', 0.45, 'hold', 1, prop='paper', spec={"hair": "#a8a49a"}), A('berlinerin', 0.6, 'idle', -1, spec={"hair": "#a8a49a"}))])),
 B("He writes a book about that night. Its title is The Man Who Opened the Berlin Wall.",
   doc("letter", "Harald Jäger's book", ["The Man Who Opened", "the Berlin Wall"], hl=0)),
 B("Conrad Schumann, the young guard who leapt in 1961, works for years at the Audi factory in Ingolstadt. All that time, he fears the Stasi will come for him.",
   S('day', [{"type": "hills", "y": 0.6, "n": 2, "seed": sd(), "depth": 0.15}, {"type": "land", "kind": "grass", "y": 0.72, "depth": 0.6}, {"type": "city", "y": 0.74, "n": 8, "h": 200, "seed": 9, "depth": 0.35}, actors(A('worker', 0.45, 'idle', 1, spec={"hair": "#6a5a4a"}))])),
 B("After the Wall falls, he says: only since the ninth of November 1989 have I felt truly free. But his family back in the East treat him as a traitor. He dies in 1998.",
   doc("letter", "Conrad Schumann, after 1989", ["\"Only since 9 November 1989", "have I felt truly free.\""], hl=1), pause=1.0),
 B("The guards who shot Peter Fechter are tried in 1997. They apologise. The guard who fired the fatal shot at Chris Gueffroy ends up with a two year suspended sentence. In 2010, a street in Berlin is named after Chris.",
   S('day', [town('#7a7468', 200), {"type": "land", "kind": "street", "y": 0.8, "depth": 0.6}, {"type": "flagpole", "flag": None, "x": 0.7, "y": 0.8, "h": 300, "depth": 0.5}]),
   [on("2010", card=BIG("CHRIS-GUEFFROY-ALLEE"))]),
 B("Some wanted the ninth of November as a national holiday. But it is also the date of Kristallnacht, the Nazi pogrom of 1938. Germany's unity day became the third of October.",
   card("9 NOVEMBER", "1938 · 1989", "two nights, one date", 200)),
 B("A sentence built this Wall. No one has the intention of building a wall. And a sentence opened it. As far as I know, immediately.",
   doc("letter", "Two sentences", ["1961: \"No one has the intention", "of building a wall.\"", "1989: \"As far as I know...", "immediately.\""], hl=1),
   [on("opened", scene=doc("letter", "Two sentences", ["1961: \"No one has the intention", "of building a wall.\"", "1989: \"As far as I know...", "immediately.\""], hl=3))]),
 B("But in the end, it was not opened by a sentence. It was opened by a man at a gate, with thousands in front of him and nobody behind him, who chose not to shoot.",
   gate('night', A('passport_officer', 0.5, 'idle', 1), open_=1, crowd=60),
   [on("thousands", scene=gate('night', crowd=200, open_=0, light=False)), on("chose", scene=room('night', A('passport_officer', 0.5, 'think', 1), wall='#3a3e36'))], pause=1.2),
 T([("GREN2", "Sir, what do we write in the log?"), ("JAGER", "Write that we opened it.")], gate('night', open_=1, crowd=40)),
]})

story = {
 "id": "sb-berlin-wall", "brand": "smoke", "balls": {}, "narrator": "bm_george", "film": True, "era": "1960", "musicEra": "modern",
 "title": "How the Berlin Wall Fell — Minute by Minute",
 "hook": "9 November 1989, 18:53: an East German official reads out a note he never helped write and says the border opens 'immediately'. It wasn't meant to. Five hours later, a Stasi officer at Bornholmer Straße, with no orders from anyone, decides what to do with twenty thousand people.",
 "about": "The Berlin Wall from both sides, 1961-1989: Ulbricht's 'No one has the intention of building a wall', Barbed Wire Sunday, Conrad Schumann's leap, Ida Siekmann and Bernauer Straße, the tank stand-off at Checkpoint Charlie, Peter Fechter's last hour, Tunnel 57, Kennedy and Reagan, Chris Gueffroy, the summer of 1989, Günter Schabowski's note and the man who opened the gate at Bornholmer Straße, Harald Jäger.",
 "talkNote": "Dialogue scenes are dramatized; every fact comes from the sources below. Real quotations are spoken by the people who said them; other lines belong to unnamed roles.",
 "tags": ["berlin wall", "fall of the berlin wall", "berlin wall 1989", "9 november 1989", "gunter schabowski", "harald jager", "bornholmer strasse", "checkpoint charlie", "east germany", "cold war", "conrad schumann", "peter fechter", "tear down this wall", "ich bin ein berliner", "history documentary", "animated history", "both sides", "smoke and borders"],
 "places": {"Berlin": [13.4, 52.52], "Leipzig": [12.37, 51.34], "Prague": [14.42, 50.09], "Budapest": [19.04, 47.5], "Vienna": [16.37, 48.21], "Bonn": [7.1, 50.73]},
 "intro": {"mood": "tension", "beats": intro}, "chapters": ch,
 "outro": {"text": "Every border has two sides. The Berlin Wall was built to keep one of them in, and it fell when the people guarding it would no longer shoot.",
           "question": "If you had been Harald Jäger that night, with thousands at the gate and no orders, what would you have done?", "next": "THE CUBAN MISSILE CRISIS"},
 "cast": {
  "SCHAB": {"preset": "sed_official", "name": "Günter Schabowski"}, "JOUR": {"preset": "reporter", "name": "A journalist"},
  "JOUR2": {"preset": "reporter", "name": "A reporter", "spec": {"female": 0, "hairStyle": "short", "hair": "#3a2a1a"}}, "JOUR3": {"preset": "reporter", "name": "Another reporter", "spec": {"hair": "#2a1d12"}},
  "CLERK": {"preset": "clerk", "name": "A hospital clerk"}, "CLERK2": {"preset": "clerk", "name": "Another clerk", "spec": {"glasses": 0}},
  "ULB": {"preset": "sed_official", "name": "Walter Ulbricht", "spec": {"beard": "goatee", "hair": "#3a3028", "glasses": 1}},
  "JFK": {"preset": "politician", "name": "John F. Kennedy", "spec": {"hair": "#8a5a32"}},
  "SCHU": {"preset": "vopo61", "name": "Conrad Schumann"}, "VOPO2": {"preset": "vopo61", "name": "Another young policeman", "spec": {"hair": "#c8a060"}},
  "WOMAN": {"preset": "berlinerin", "name": "A young woman in East Berlin"},
  "GREN": {"preset": "grenzer", "name": "An East German guard"}, "LIGHT": {"preset": "politician", "name": "Allan Lightner, US diplomat", "spec": {"hair": "#5a4030"}},
  "GI": {"preset": "us_soldier61", "name": "An American tank crewman"}, "GI2": {"preset": "us_soldier61", "name": "Another crewman", "spec": {"hair": "#2a1d12"}},
  "HELM": {"preset": "worker", "name": "Helmut Kulbeik"}, "PETER": {"preset": "worker", "name": "Peter Fechter", "spec": {"hair": "#3a2a1a"}},
  "DIG1": {"preset": "berliner89", "name": "A tunnel digger"}, "DIG2": {"preset": "berliner89", "name": "Another digger", "spec": {"hair": "#c8a060", "hairStyle": "short"}},
  "STASI": {"preset": "passport_officer", "name": "A Stasi officer"}, "STASI2": {"preset": "passport_officer", "name": "Another officer", "spec": {"hair": "#2a1d12"}},
  "REAGAN": {"preset": "politician", "name": "Ronald Reagan", "spec": {"hair": "#3a2a1a"}},
  "CHRIS": {"preset": "berliner89", "name": "Chris Gueffroy", "spec": {"hair": "#3a2a1a"}}, "CHRISF": {"preset": "berliner89", "name": "Christian Gaudian", "spec": {"hair": "#8a6a3a"}},
  "FDJ": {"preset": "berliner89", "name": "A young marcher", "spec": {"coat": "#2a5aa8"}}, "FDJ2": {"preset": "berlinerin", "name": "Another marcher", "spec": {"coat": "#2a5aa8"}},
  "HON": {"preset": "sed_official", "name": "Erich Honecker", "spec": {"glasses": 1, "hair": "#d8d3cb"}}, "GORB": {"preset": "politician", "name": "Mikhail Gorbachev", "spec": {"hair": "#3a2a1a"}},
  "KRENZ": {"preset": "sed_official", "name": "Egon Krenz", "spec": {"hair": "#3a3028"}},
  "CROWD1": {"preset": "berliner89", "name": "An East Berliner"}, "CROWD2": {"preset": "berlinerin", "name": "Another East Berliner"},
  "GREN2": {"preset": "grenzer", "name": "A young guard", "spec": {"hair": "#c8a060"}}, "GREN3": {"preset": "grenzer", "name": "Another guard", "spec": {"hair": "#2a1d12"}},
  "JAGER": {"preset": "passport_officer", "name": "Harald Jäger"}, "BOSS": {"preset": "passport_officer", "name": "His superior, on the phone", "spec": {"hair": "#a8a49a"}},
  "PECK1": {"preset": "berliner89", "name": "A wall woodpecker"}, "PECK2": {"preset": "berlinerin", "name": "Another wall woodpecker"}},
 "voices": {"SCHAB": "bm_george", "JOUR": "af_sarah", "JOUR2": "am_michael", "JOUR3": "bf_emma", "CLERK": "bm_lewis", "CLERK2": "bm_daniel", "ULB": "am_fenrir",
            "JFK": "am_adam", "SCHU": "am_puck", "VOPO2": "bm_lewis", "WOMAN": "bf_emma", "GREN": "am_fenrir", "LIGHT": "am_michael", "GI": "am_adam", "GI2": "am_puck",
            "HELM": "bm_daniel", "PETER": "am_puck", "DIG1": "bm_lewis", "DIG2": "am_michael", "STASI": "am_fenrir", "STASI2": "bm_daniel", "REAGAN": "am_michael",
            "CHRIS": "am_puck", "CHRISF": "bm_lewis", "FDJ": "am_adam", "FDJ2": "af_sarah", "HON": "am_fenrir", "GORB": "bm_daniel", "KRENZ": "am_adam",
            "CROWD1": "am_michael", "CROWD2": "af_sarah", "GREN2": "am_puck", "GREN3": "bm_lewis", "JAGER": "bm_fable", "BOSS": "am_fenrir", "PECK1": "bm_lewis", "PECK2": "bf_emma"},
 "photos": {
  "schabowski": ["File:Bundesarchiv Bild 183-1989-1109-030, Berlin, Schabowski auf Pressekonferenz.jpg", False],
  "zettel": ["File:Schabowski-notizzettel.jpg", True],
  "ulbricht": ["File:Bundesarchiv Bild 183-83911-0002, Berlin, Pressekonferenz Ulbricht.jpg", False],
  "kampfgruppen": ["File:Bundesarchiv Bild 183-85458-0002, Berlin, Mauerbau, Kampfgruppen am Brandenburger Tor.jpg", False],
  "masons": ["File:East German Masons - Flickr - The Central Intelligence Agency.jpg", False],
  "schumann": ["File:CIA, Conrad Schumanns Sprung in die Freiheit, August 1961.jpg", False],
  "bernauer": ["File:Bundesarchiv Bild 183-33809-0001, Berlin, Bernauer Straße, Grenze.jpg", True],
  "ustanks": ["File:U. S. Tanks at Checkpoint Charlie - Flickr - The Central Intelligence Agency.jpg", True],
  "sovtanks": ["File:Soviet Tanks near Checkpoint Charlie - Flickr - The Central Intelligence Agency.jpg", True],
  "sovtanksleave": ["File:Soviet Tanks Leave Checkpoint Charlie - Flickr - The Central Intelligence Agency.jpg", True],
  "fechtercross": ["File:Gedenkstein Zimmerstr 26 (Kreuz) Peter Fechter.jpg", True],
  "tunnel": ["File:Fluchttunnel57.jpg", True],
  "kennedy": ["File:JFK speech Ich bin ein berliner 1.jpg", False],
  "strip84": ["File:East Berlin Death Strip seen from Axel Springer Building 1984.jpg", True],
  "reagan": ["File:Reagan Berlin Tear Wall Down.jpg", False],
  "gueffroy": ["File:Chris Gueffroy Stele Berlin.jpg", True],
  "gorby": ["File:Bundesarchiv Bild 183-1989-1006-410, Berlin, Ankunft Gorbatschows.jpg", False],
  "leipzig": ["File:Bundesarchiv Bild 183-1989-1023-022, Leipzig, Montagsdemonstration.jpg", True],
  "bornholmer": ["File:Bundesarchiv Bild 183-1989-1118-017, Berlin, Grenzübergang Bornholmer Straße.jpg", False],
  "bgate89": ["File:West and East Germans at the Brandenburg Gate in 1989.jpg", False],
  "peckers": ["File:Mauerspecht.jpg", False]},
 "portraits": {"schabowski": "File:Bundesarchiv Bild 183-1989-1109-030, Berlin, Schabowski auf Pressekonferenz.jpg"},
 "sources": [
  "Wikipedia, Fall of the Berlin Wall (Hungary, picnic, Prague embassy and Genscher, Krenz, 6 Nov draft and 'complete trash', Lauter, next-day rules, 18:00 press conference, 18:53 Ehrman, Brinkmann, item 3, Daniel Johnson, 19:00, dpa 19:04, ZDF 19:17, ARD 20:00, Friedrichs, stamps, Waltersdorf, wallpeckers, 22 Dec gate, Kohl, Thatcher and Mitterrand, June 1990 demolition, 1.7 million tonnes, 339 days, 9 November and Kristallnacht): https://en.wikipedia.org/wiki/Fall_of_the_Berlin_Wall",
  "Wikipedia, Berlin Wall (four zones, 1949, Wirtschaftswunder, 3.5 million / 20%, 61% working age, Ulbricht 15 June 1961, Döllnsee 12 Aug, midnight, 156 km and 43 km, inside East Berlin, 17 Aug concrete, Kennedy at noon, 'hell of a lot better than a war', second wall 1962, death strip, 45,000 sections 3.6 m, pipe, Siekmann, Litfin, Engels, escape methods, 70 tunnels / 19 / 400, Fechter, Gueffroy and Freudenberg, about 5,000 escaped, at least 140 dead, Kennedy 450,000, Reagan 12 June 1987, September 13,000): https://en.wikipedia.org/wiki/Berlin_Wall",
  "Wikipedia, Günter Schabowski (aged 60, editor career, note from Krenz, cigarette break, 'speak German and read a text', 'As far as I know... immediately', Brokaw, expelled, Wendehals, 1997 conviction, served a year, pardoned, died 2015 aged 86): https://en.wikipedia.org/wiki/G%C3%BCnter_Schabowski",
  "Wikipedia, Harald Jäger (born 1943, Bautzen, stoves, border police 1961, Stasi, major 1981 and thesis title, sandwich, order of the day from Major Manfred Sens, calls to his superior, 23:30, unemployed, newspaper shop 1997, book): https://en.wikipedia.org/wiki/Harald_J%C3%A4ger",
  "Wikipedia, Bornholmer Straße border crossing (railway lines, Bösebrücke, 21:20 first people out, passports stamped invalid, 23:30, about 20,000 in the following hour): https://en.wikipedia.org/wiki/Bornholmer_Stra%C3%9Fe_border_crossing",
  "Wikipedia, Riccardo Ehrman (ANSA, the question, call to Rome 'The Berlin Wall has fallen!', Brinkmann): https://en.wikipedia.org/wiki/Riccardo_Ehrman",
  "Wikipedia, Conrad Schumann (19, 4:30 a.m., Ruppiner/Bernauer Straße, 'Nobody had told us how that's done', flowers over the wire, 'I'm going to jump', about 4 p.m., Leap into Freedom, Audi Ingolstadt, 'Only since 9 November 1989 have I felt truly free', died 1998): https://en.wikipedia.org/wiki/Conrad_Schumann",
  "Wikipedia, Ida Siekmann (nurse, widow, Bernauer Straße 48, 18 Aug bricking order, 21 Aug, quilt, 22 Aug, day before her 59th birthday): https://en.wikipedia.org/wiki/Ida_Siekmann",
  "Wikipedia, Checkpoint Charlie and Berlin Crisis of 1961 (Lightner and the opera, 22-28 October 1961, ten tanks each 100 yards apart, Solovyev 'We have tanks too', 33 T-54 tanks at the Brandenburg Gate, Vern Pike and the Red Army newspaper, Robert Kennedy and Bolshakov): https://en.wikipedia.org/wiki/Checkpoint_Charlie and https://en.wikipedia.org/wiki/Berlin_Crisis_of_1961",
  "Wikipedia, Peter Fechter (18, bricklayer, sister in the West, Helmut Kulbeik, carpenter's workshop on Zimmerstraße, about an hour, bandages, US officer ordered to stand firm, 'Murderers!', Time and 'Wall of Shame', 1997 trial and apology): https://en.wikipedia.org/wiki/Peter_Fechter",
  "Wikipedia, Tunnel 57 (bakery at Bernauer Straße 97, 145 m long, 12 m deep, 35 diggers, Reinhard Furrer, outhouse at Strelitzer Straße 55, 57 people on 3-4 October 1964, Egon Schultz killed by a fellow guard's shot, Zobel, the plaque): https://en.wikipedia.org/wiki/Tunnel_57",
  "Wikipedia, Ich bin ein Berliner (26 June 1963, off the script, 'Lasst sie nach Berlin kommen', the doughnut legend and 'Pfannkuchen'): https://en.wikipedia.org/wiki/Ich_bin_ein_Berliner",
  "Wikipedia, Tear down this wall! (12 June 1987, 2 p.m., bulletproof glass, the quotation): https://en.wikipedia.org/wiki/Tear_down_this_wall!",
  "Wikipedia, Chris Gueffroy (20, gymnast, waiter, actor or pilot, refused officer training, Gaudian, the two false beliefs, 5-6 February 1989, three years, award and 150 marks, suspended sentence, Chris-Gueffroy-Allee 2010): https://en.wikipedia.org/wiki/Chris_Gueffroy",
  "Wikipedia, Erich Honecker ('We have done our perestroika', 40th anniversary, 'Gorby, help us!', 'He who is too late is punished by life', Leipzig): https://en.wikipedia.org/wiki/Erich_Honecker",
  "Wikipedia, Egon Krenz (Leipzig 9 October 1989, 70,000 marchers; conviction): https://en.wikipedia.org/wiki/Egon_Krenz"],
 "thumb": {"scene": "relief", "dread": 1, "graves": 1, "seed": 61, "topic": "BERLIN · 9 NOV 1989",
           "map": {"era": "1960", "center": [12.0, 51.5], "scale": 4200, "cx": 0.5, "cy": 0.5, "hl": [{"names": ["East Germany"], "color": "#e8141c"}, {"names": ["West Germany"], "color": "#f4f4f4"}]},
           "layout": "spotlight", "hidden": {"portrait": "smoke/portraits/schabowski.png"}, "hook": ["\"IMMEDIATELY\"", "BY MISTAKE"], "hi": "MISTAKE"},
 "abTest": [{"title": "How the Berlin Wall Fell — Minute by Minute", "thumb": {}},
            {"title": "The 28 Years That Made the Berlin Wall", "thumb": {"layout": "circled", "anchor": {"portrait": "smoke/portraits/reagan.png"}, "hidden": {"portrait": "smoke/portraits/schabowski.png"}, "hook": ["ONE WRONG WORD"], "hi": "WRONG"}},
            {"title": "How the Berlin Wall Fell — Minute by Minute", "thumb": {"layout": "dossier", "hidden": {"portrait": "smoke/portraits/schabowski.png"}, "hook": ["HE NEVER", "READ IT"], "hi": "NEVER", "caption": "Günter Schabowski, 1989", "stamp": "UNTOLD STORY"}}],
 "shortsNote": "Shorts are separate 'Do you know' stories: sb-berlin-wall-short1 (Jäger and the sandwich) and -short2 (the tank stand-off over an opera trip).",
}
story["localizations"] = {
 "de": {"title": "Wie die Berliner Mauer fiel — Minute für Minute", "description": "9. November 1989, 18:53 Uhr: Günter Schabowski liest einen Zettel vor und sagt, die neuen Reiseregeln gelten „sofort, unverzüglich“. Das war nicht geplant. Fünf Stunden später steht ein Stasi-Offizier an der Bornholmer Straße vor Tausenden Menschen, ohne Befehl.\n\nDie Berliner Mauer von beiden Seiten, 1961–1989: Ulbrichts „Niemand hat die Absicht“, der Stacheldrahtsonntag, Conrad Schumanns Sprung, Ida Siekmann in der Bernauer Straße, die Panzer am Checkpoint Charlie, Peter Fechter, der Tunnel 57, Kennedy und Reagan, Chris Gueffroy, der Sommer 1989 und Harald Jäger, der Mann, der das Tor öffnete."},
 "es": {"title": "Cómo cayó el Muro de Berlín — Minuto a minuto", "description": "9 de noviembre de 1989, 18:53: un dirigente de Alemania Oriental lee una nota y dice que las nuevas reglas de viaje entran en vigor «inmediatamente». No debía ser así. Cinco horas después, un oficial de la Stasi en Bornholmer Straße, sin órdenes de nadie, tiene que decidir qué hacer con veinte mil personas.\n\nEl Muro de Berlín desde los dos lados, 1961-1989: la construcción, el salto de Conrad Schumann, los tanques en Checkpoint Charlie, Peter Fechter, el Túnel 57, Kennedy y Reagan, Chris Gueffroy, el verano de 1989 y Harald Jäger, el hombre que abrió la puerta."},
 "fr": {"title": "Comment le mur de Berlin est tombé — minute par minute", "description": "9 novembre 1989, 18 h 53 : un dirigeant est-allemand lit une note et annonce que les nouvelles règles de voyage s'appliquent « immédiatement ». Ce n'était pas prévu. Cinq heures plus tard, un officier de la Stasi à Bornholmer Straße, sans aucun ordre, doit décider quoi faire de vingt mille personnes.\n\nLe mur de Berlin des deux côtés, 1961-1989 : sa construction, le saut de Conrad Schumann, les chars à Checkpoint Charlie, Peter Fechter, le tunnel 57, Kennedy et Reagan, Chris Gueffroy, l'été 1989 et Harald Jäger, l'homme qui a ouvert la porte."},
 "pt": {"title": "Como o Muro de Berlim caiu — Minuto a minuto", "description": "9 de novembro de 1989, 18h53: um dirigente da Alemanha Oriental lê um bilhete e diz que as novas regras de viagem valem «imediatamente». Não era para ser assim. Cinco horas depois, um oficial da Stasi em Bornholmer Straße, sem ordens de ninguém, precisa decidir o que fazer com vinte mil pessoas.\n\nO Muro de Berlim dos dois lados, 1961-1989: a construção, o salto de Conrad Schumann, os tanques no Checkpoint Charlie, Peter Fechter, o Túnel 57, Kennedy e Reagan, Chris Gueffroy, o verão de 1989 e Harald Jäger, o homem que abriu o portão."}}
json.dump(story, open(OUT, 'w'), indent=1, ensure_ascii=False)
w = sum(len(b.get('say', '').split()) for c in [story['intro']] + ch for b in c['beats']); t = sum(1 for c in [story['intro']] + ch for b in c['beats'] if 'talk' in b)
tw = sum(len(l['text'].split()) for c in [story['intro']] + ch for b in c['beats'] for l in b.get('talk', []))
print('wrote', OUT, 'words', w, '+ talk', tw, 'talk beats', t, 'beats', sum(len(c['beats']) for c in [story['intro']] + ch), 'chapters', len(ch))

# ---------- the two "Do you know" Shorts (RUNBOOK 3b), each its own story
def short(sid, title, beats, srcs):
    sh = {k: story[k] for k in ("brand", "narrator", "era", "musicEra", "places", "cast", "voices", "photos", "talkNote")}
    sh.update({"balls": {}, "id": sid, "short": True, "film": True, "photosFrom": "sb-berlin-wall", "title": title,
               "intro": {"mood": "tension", "beats": beats}, "chapters": [], "sources": srcs})
    json.dump(sh, open(os.path.join(os.path.dirname(OUT), sid + '.json'), 'w'), indent=1, ensure_ascii=False)
    print('wrote', sid, sum(len(b.get('say', '').split()) for b in beats), 'words')
SRC = story["sources"]
short("sb-berlin-wall-short1", "Do You Know the Man Who Opened the Berlin Wall Nearly CHOKED First? #shorts", [
 B("Do you know the officer who opened the Berlin Wall almost choked on a sandwich first?",
   room('night', A('passport_officer', 0.45, 'idle', 1, mood='shock'), A('grenzer', 0.62, 'hold', -1), wall='#4e5248')),
 B("Ninth of November 1989. Harald Jäger runs passport control at the Bornholmer Street crossing in East Berlin.",
   gate('night', A('passport_officer', 0.5, 'idle', 1))),
 B("He is eating in the break room when a party official says on television that East Germans can cross the border immediately. Nobody had warned him. One of his men has to save him from choking.",
   TV('night', A('passport_officer', 0.35, 'idle', 1, mood='shock'))),
 T([("GREN2", "Sir? Sir! Breathe!"), ("JAGER", "Did he just say immediately?", "shock")], room('night', wall='#3e4238')),
 B("By eleven thirty that night, thousands are at his gate. Nobody will give him an order. So he gives his own.",
   gate('night', crowd=160)),
 B("He opens it. About twenty thousand people cross in the next hour.", gate('night', raise_=[0, 2], crowd=180), [on("twenty", card=BIG("≈ 20,000 IN ONE HOUR"))]),
 B("Later, he ran a newspaper shop in Berlin. And he wrote a book. The Man Who Opened the Berlin Wall.",
   doc("letter", "Harald Jäger's book", ["The Man Who Opened", "the Berlin Wall"], hl=0)),
], [SRC[3], SRC[4], SRC[2]])
short("sb-berlin-wall-short2", "Do You Know an OPERA Trip Nearly Started a War in Berlin? #shorts", [
 B("Do you know American and Soviet tanks once faced each other in Berlin, because a diplomat wanted to see an opera?",
   photo("sovtanks", "Soviet tanks near Checkpoint Charlie, October 1961", tanks('day', '#3e4a34', star="#c8102e", facing=-1))),
 B("October 1961. The Berlin Wall is two months old. An American diplomat, Allan Lightner, goes to Checkpoint Charlie. He has opera tickets in East Berlin.",
   gate('night', A('politician', 0.35, 'hold', 1, prop='paper'), sign="YOU ARE LEAVING|THE AMERICAN SECTOR", light=False)),
 B("East German guards want to see his papers. The Americans say only the Soviets may ask.",
   gate('night', A('politician', 0.38, 'cross', 1), A('grenzer', 0.6, 'hips', -1), light=False)),
 T([("GREN", "Papers, please."), ("LIGHT", "Not to you.")], gate('night', light=False)),
 B("So the Americans bring tanks. Then the Soviets bring tanks. On the twenty seventh of October, ten and ten, about a hundred yards apart.",
   photo("ustanks", "US tanks at Checkpoint Charlie, October 1961", tanks('day', '#4a5236', facing=1)), [on("ten", card=BIG("10 vs 10 TANKS"))]),
 B("A Soviet colonel puts it simply. We have tanks too.", doc("letter", "Colonel Solovyev, October 1961", ["We have tanks too."], hl=0)),
 B("After secret talks, they pulled back the next day. No shot was fired. Nobody remembers if he ever saw the opera.",
   photo("sovtanksleave", "Soviet tanks leave Checkpoint Charlie, 28 October 1961", tanks('day', '#3e4a34', star="#c8102e", facing=1))),
], [SRC[8]])
