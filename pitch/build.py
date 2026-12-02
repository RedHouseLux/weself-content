"""WeSelf pitch deck (adapted from the founder's «Cleo» pitch), in English and Italian.

Run:    python3 pitch/build.py            -> pitch/weself-pitch-en.html, pitch/weself-pitch-it.html
Render: node pitch/render.cjs             -> pitch/weself-pitch-en.pdf, pitch/weself-pitch-it.pdf (+ PNG previews)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """
@font-face{font-family:Nunito;font-weight:600;src:url(../fonts/nunito-latin-600-normal.woff2)}
@font-face{font-family:Nunito;font-weight:800;src:url(../fonts/nunito-latin-800-normal.woff2)}
@font-face{font-family:Nunito;font-weight:900;src:url(../fonts/nunito-latin-900-normal.woff2)}
@font-face{font-family:Literata;font-weight:400;src:url(../fonts/literata-latin-400-normal.woff2)}
@font-face{font-family:Literata;font-style:italic;font-weight:400;src:url(../fonts/literata-latin-400-italic.woff2)}
:root{--surface:#FBF8F5;--ink:#1E2B5C;--muted:#5A6488;--teal:#1E9E9E;--teal-text:#0F6F6F;--teal-soft:#A8E6DD;--peri:#4A5BE8;--peri-soft:#DDE0FB;--coral:#F09B7C;--coral-text:#A64A30;--coral-soft:#FBE3D8;--sunk:#F3EEE8;--hl:#D9592A}
@page{size:1920px 1080px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:var(--surface)}
body{font-family:Nunito,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.s{width:1920px;height:1080px;position:relative;overflow:hidden;background:var(--surface);page-break-after:always;break-after:page}
.s.dark{background:var(--peri);color:#fff}
.top{position:absolute;left:110px;top:70px;display:flex;align-items:center;gap:14px;font-weight:900;font-size:30px}
.top img{width:44px;height:44px}.we{color:var(--peri)}.self{color:var(--teal)}
.dark .we{color:#fff}.dark .self{color:var(--teal-soft)}
.foot{position:absolute;left:110px;right:110px;bottom:56px;display:flex;justify-content:space-between;font-weight:800;font-size:22px;color:var(--muted);letter-spacing:.06em}
.dark .foot{color:rgba(255,255,255,.75)}
.kick{font-weight:800;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:var(--peri)}
.dark .kick{color:var(--teal-soft)}
h1{font-weight:900;font-size:76px;letter-spacing:-.02em;line-height:1.05}
h2{font-weight:900;font-size:64px;letter-spacing:-.02em;line-height:1.08}
.hl{color:var(--hl)}.dark .hl{color:#FFB48C}
.body{position:absolute;left:110px;right:110px;top:170px;bottom:130px}
p,li{font-weight:600;font-size:30px;line-height:1.45}
ul{list-style:none}
li{position:relative;padding-left:34px;margin-bottom:10px}
li::before{content:"";position:absolute;left:4px;top:17px;width:14px;height:14px;border-radius:50%;background:var(--teal)}
b{font-weight:900}
.card{background:#fff;border-radius:36px;box-shadow:0 14px 40px rgba(30,43,92,.08);padding:40px 44px}
.pill{display:inline-block;font-weight:900;font-size:20px;letter-spacing:.1em;text-transform:uppercase;padding:8px 18px;border-radius:999px}
"""


def head(title):
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>'


def top(dark=False):
    return '<div class="top"><img src="weself-mark.png"><span><span class="we">We</span><span class="self">Self</span></span></div>'


def foot(L, n):
    return f'<div class="foot"><span>{L["foot"]}</span><span>{n} / 7</span></div>'


# ---------------------------------------------------------------- icons
ICON = {
    "journal": '<rect x="14" y="8" width="44" height="56" rx="8"/><path d="M24 24h22M24 34h22M24 44h14"/><path d="M50 58l12-26 6 3-12 26-7 3z"/>',
    "goals": '<circle cx="36" cy="36" r="26"/><circle cx="36" cy="36" r="15"/><circle cx="36" cy="36" r="4"/><path d="M36 36l22-22M50 10l8 4 4 8"/>',
    "stats": '<path d="M10 62h54"/><rect x="16" y="38" width="10" height="20" rx="3"/><rect x="32" y="26" width="10" height="32" rx="3"/><rect x="48" y="14" width="10" height="44" rx="3"/>',
    "test": '<rect x="14" y="8" width="44" height="56" rx="8"/><path d="M22 24l4 4 8-8M22 44l4 4 8-8M40 24h10M40 44h10"/>',
    "learn": '<path d="M8 18c10-4 20-4 28 4 8-8 18-8 28-4v42c-10-4-20-4-28 4-8-8-18-8-28-4z"/><path d="M36 22v42"/>',
    "community": '<circle cx="36" cy="22" r="9"/><circle cx="16" cy="32" r="7"/><circle cx="56" cy="32" r="7"/><path d="M22 60c0-10 6-18 14-18s14 8 14 18M4 58c0-8 5-13 12-13M68 58c0-8-5-13-12-13"/>',
}


def icon(name, col="#1E2B5C"):
    return f'<svg width="72" height="72" viewBox="0 0 72 72" fill="none" stroke="{col}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>'


# ---------------------------------------------------------------- slides
def s1(L):
    v = L["s1"]
    venn = f'''<svg width="760" height="720" viewBox="0 0 760 720" style="position:absolute;left:0;top:60px">
      <g style="mix-blend-mode:multiply">
      <circle cx="270" cy="270" r="215" fill="#DDE0FB"/><circle cx="490" cy="270" r="215" fill="#A8E6DD" opacity=".85"/><circle cx="380" cy="460" r="215" fill="#FBE3D8" opacity=".9"/></g>
      <circle cx="270" cy="270" r="215" fill="none" stroke="#4A5BE8" stroke-width="5"/><circle cx="490" cy="270" r="215" fill="none" stroke="#1E9E9E" stroke-width="5"/><circle cx="380" cy="460" r="215" fill="none" stroke="#F09B7C" stroke-width="5"/>
      <foreignObject x="100" y="160" width="170" height="150"><div style="font:800 23px Nunito;color:#4A5BE8;line-height:1.25">{v["c1"]}</div></foreignObject>
      <foreignObject x="500" y="150" width="180" height="150"><div style="font:800 23px Nunito;color:#0F6F6F;line-height:1.25;text-align:right">{v["c2"]}</div></foreignObject>
      <foreignObject x="250" y="560" width="260" height="110"><div style="font:800 25px Nunito;color:#A64A30;line-height:1.25;text-align:center">{v["c3"]}</div></foreignObject>
      <rect x="300" y="310" width="160" height="64" rx="32" fill="#1E2B5C"/>
      <text x="380" y="353" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="32"><tspan fill="#fff">We</tspan><tspan fill="#A8E6DD">Self</tspan></text>
    </svg>'''
    forces = "".join(f"<li>{x}</li>" for x in v["forces"])
    built = "".join(f"<li><b class='hl'>{a}</b> {b}</li>" for a, b in v["built"])
    return f'''<section class="s">{top()}
      <div class="body">
        <div style="position:absolute;left:0;top:0"><p class="kick">{v["kick"]}</p><h1 style="margin-top:14px"><span class="we">We</span><span class="self">Self</span> <span style="font-family:Literata;font-style:italic;font-weight:400;color:var(--muted);font-size:60px">{v["sub"]}</span></h1></div>
        <div style="position:absolute;left:0;top:110px;width:780px;height:720px">{venn}</div>
        <div style="position:absolute;left:880px;right:0;top:150px">
          <p style="font-weight:900;font-size:34px;margin-bottom:14px">{v["h1"]}</p><ul>{forces}</ul>
          <p style="font-weight:900;font-size:34px;margin:34px 0 14px">{v["h2"]}</p><ul>{built}</ul>
        </div>
      </div>{foot(L, 1)}</section>'''


def s2(L):
    v = L["s2"]
    return f'''<section class="s dark">{top(True)}
      <div class="body" style="display:flex;flex-direction:column;justify-content:center">
        <p class="kick">{v["kick"]}</p>
        <p style="font-family:Literata;font-size:64px;line-height:1.32;margin-top:34px;font-weight:400">{v["text"]}</p>
      </div>
      <svg width="420" height="420" style="position:absolute;right:-90px;top:-90px;opacity:.18"><circle cx="210" cy="210" r="200" fill="none" stroke="#fff" stroke-width="4"/><circle cx="210" cy="210" r="140" fill="none" stroke="#fff" stroke-width="4"/><circle cx="210" cy="210" r="80" fill="#fff"/></svg>
      {foot(L, 2)}</section>'''


def s3(L):
    v = L["s3"]
    cols = [("var(--teal-soft)", "var(--teal-text)"), ("var(--peri-soft)", "var(--peri)"), ("var(--coral-soft)", "var(--coral-text)")]
    cards = ""
    for (bg, fg), c in zip(cols, v["cards"]):
        rows = "".join(f'<p style="font-size:23px;line-height:1.42;margin-top:14px"><b style="color:{fg}">{k}</b> {t}</p>' for k, t in c["rows"])
        cards += f'''<div class="card" style="flex:1;padding:0;overflow:hidden;display:flex;flex-direction:column">
          <div style="background:{bg};padding:28px 36px"><p style="font-weight:900;font-size:36px;color:{fg}">{c["t"]}</p><p style="font-size:21px;color:var(--ink);opacity:.75;margin-top:4px">{c["who"]}</p></div>
          <div style="padding:10px 36px 28px">{rows}</div></div>'''
    return f'''<section class="s">{top()}
      <div class="body"><p class="kick">{v["kick"]}</p><h2 style="margin-top:10px">{v["title"]}</h2>
        <div style="display:flex;gap:36px;margin-top:34px;height:640px">{cards}</div></div>{foot(L, 3)}</section>'''


def s4(L):
    v = L["s4"]
    cols = [("S", "#1E9E9E", "#fff"), ("W", "#F09B7C", "#fff"), ("O", "#4A5BE8", "#fff"), ("T", "#1E2B5C", "#fff")]
    out = ""
    for (letter, bg, fg), (name, items) in zip(cols, v["cols"]):
        li = "".join(f'<li style="font-size:24px;margin-bottom:14px">{x}</li>' for x in items)
        out += f'''<div class="card" style="flex:1;padding:36px 34px">
          <div style="display:flex;align-items:center;gap:20px;margin-bottom:26px"><div style="width:92px;height:92px;border-radius:50%;background:{bg};color:{fg};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:52px">{letter}</div>
          <p style="font-weight:900;font-size:30px;line-height:1.1">{name}</p></div>
          <ul>{li}</ul></div>'''
    return f'''<section class="s">{top()}
      <div class="body"><p class="kick">{v["kick"]}</p><h2 style="margin-top:10px">{v["title"]}</h2>
        <div style="display:flex;gap:30px;margin-top:34px;height:640px">{out}</div></div>{foot(L, 4)}</section>'''


def s5(L):
    v = L["s5"]
    # positions taken from the original chart (axis centre = 651, 622 in a 1276x1238 crop)
    pts = [("TellSelf", 721, 99, 36), ("Stoic", 789, 204, 23), ("Yana", 690, 250, 23), ("Serene", 802, 276, 36),
           ("Meditopia", 720, 345, 23), ("Happify", 920, 700, 36), ("Insight Timer", 83, 782, 23),
           ("Reflectly", 676, 1027, 8), ("Daylio", 691, 1069, 13), ("Day One", 686, 1116, 13)]
    W, H, cx, cy = 980, 860, 651, 622
    sx, sy = 0.72, 0.66
    X = lambda x: 490 + (x - cx) * sx
    Y = lambda y: 430 + (y - cy) * sy
    g = ""
    for name, x, y, r in pts:
        lx, ly, anc = X(x) + r * sx + 12, Y(y) + 7, "start"
        if name == "Yana":  # label under the dot, so Serene does not cover it
            lx, ly, anc = X(x), Y(y) + r * sx + 24, "middle"
        g += f'<circle cx="{X(x):.0f}" cy="{Y(y):.0f}" r="{max(6, r*sx):.0f}" fill="#C9C3D9" opacity=".9"/><text x="{lx:.0f}" y="{ly:.0f}" text-anchor="{anc}" font-family="Nunito" font-weight="800" font-size="21" fill="#5A6488">{name}</text>'
    # Serenis and Unobravo (Italian online therapy)
    g += f'<circle cx="{X(1056):.0f}" cy="{Y(997):.0f}" r="{93*sx:.0f}" fill="#DDE0FB"/><circle cx="{X(1170):.0f}" cy="{Y(997):.0f}" r="{93*sx:.0f}" fill="#FBE3D8" opacity=".9"/>'
    g += f'<text x="{X(1056):.0f}" y="{Y(997)+8:.0f}" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="20" fill="#4A5BE8">IT</text><text x="{X(1170):.0f}" y="{Y(997)+8:.0f}" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="20" fill="#A64A30">IT</text>'
    g += f'<text x="{X(1056):.0f}" y="{Y(997)+90:.0f}" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="21" fill="#5A6488">Serenis</text><text x="{X(1170):.0f}" y="{Y(997)-76:.0f}" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="21" fill="#5A6488">Unobravo</text>'
    # WeSelf: today and where it is going
    g += f'<path d="M{X(640):.0f} {Y(180):.0f} L{X(215):.0f} {Y(112):.0f}" stroke="#4A5BE8" stroke-width="5" stroke-dasharray="14 12" fill="none"/>'
    g += f'<path d="M{X(215)+4:.0f} {Y(112)-16:.0f} L{X(205):.0f} {Y(112):.0f} L{X(215)+8:.0f} {Y(112)+14:.0f}" stroke="#4A5BE8" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<circle cx="{X(651):.0f}" cy="{Y(183):.0f}" r="17" fill="#1E9E9E"/><text x="{X(651)-30:.0f}" y="{Y(183)+8:.0f}" text-anchor="end" font-family="Nunito" font-weight="900" font-size="22" fill="#0F6F6F">{v["today"]}</text>'
    g += f'<circle cx="{X(155):.0f}" cy="{Y(107):.0f}" r="50" fill="#1E9E9E"/><text x="{X(155):.0f}" y="{Y(107)+9:.0f}" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="24"><tspan fill="#fff">We</tspan><tspan fill="#DFF7F3">Self</tspan></text>'
    axes = f'''<path d="M490 30 L490 830 M40 430 L940 430" stroke="#1E2B5C" stroke-width="3"/>
      <path d="M480 44 L490 28 L500 44 M480 816 L490 832 L500 816 M54 420 L38 430 L54 440 M926 420 L942 430 L926 440" stroke="#1E2B5C" stroke-width="3" fill="none"/>
      <text x="508" y="40" font-family="Nunito" font-weight="900" font-size="22" fill="#1E2B5C">{v["ax_up"]}</text>
      <text x="508" y="830" font-family="Nunito" font-weight="900" font-size="22" fill="#1E2B5C">{v["ax_down"]}</text>'''
    labl = f'''<foreignObject x="0" y="446" width="230" height="80"><div style="font:900 21px Nunito;color:#1E2B5C;line-height:1.2">{v["ax_left"]}</div></foreignObject>
      <foreignObject x="770" y="446" width="200" height="80"><div style="font:900 21px Nunito;color:#1E2B5C;line-height:1.2;text-align:right">{v["ax_right"]}</div></foreignObject>'''
    paras = "".join(f'<p style="font-size:29px;margin-bottom:26px">{x}</p>' for x in v["paras"])
    return f'''<section class="s">{top()}
      <div class="body"><p class="kick">{v["kick"]}</p><h2 style="margin-top:10px;width:640px">{v["title"]}</h2>
        <div style="position:absolute;left:0;top:200px;width:640px">{paras}</div>
        <div class="card" style="position:absolute;left:720px;top:-40px;width:980px;height:860px;padding:0">
          <svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{axes}{labl}{g}</svg></div>
      </div>{foot(L, 5)}</section>'''


def s6(L):
    v = L["s6"]
    rows = ""
    for ic, name, stage, chips in v["rows"]:
        mvp = stage == "MVP"
        badge = f'<span class="pill" style="background:{"var(--teal)" if mvp else "var(--peri)"};color:#fff">{stage}</span>'
        ch = ""
        for c in chips:
            key = c.startswith("!")
            c = c.lstrip("!")
            bg, fg = (("var(--coral-soft)", "var(--coral-text)") if key else (("var(--teal-soft)", "var(--teal-text)") if mvp else ("var(--peri-soft)", "var(--peri)")))
            ch += f'<span style="background:{bg};color:{fg};font-weight:800;font-size:18px;line-height:1.2;padding:7px 14px;border-radius:12px">{c}</span>'
        rows += f'''<div style="display:grid;grid-template-columns:86px 230px 90px 1fr;align-items:center;gap:18px;padding:8px 0;border-bottom:2px solid var(--sunk)">
          <div style="transform:scale(.8);transform-origin:left center">{icon(ic)}</div><p style="font-weight:900;font-size:25px;line-height:1.15">{name}</p>{badge}
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px 10px">{ch}</div></div>'''
    leg = f'<p style="font-size:21px;color:var(--muted);margin-top:16px"><span style="display:inline-block;width:18px;height:18px;border-radius:5px;background:var(--coral-soft);vertical-align:-2px"></span> {v["legend"]}</p>'
    return f'''<section class="s">{top()}
      <div class="body" style="top:140px"><p class="kick">{v["kick"]}</p><h2 style="margin-top:4px;font-size:52px">{v["title"]}</h2>
        <div style="margin-top:8px">{rows}</div>{leg}</div>{foot(L, 6)}</section>'''


def s7(L):
    v = L["s7"]
    paras = "".join(f'<p style="font-family:Literata;font-weight:400;font-size:36px;line-height:1.5;margin-bottom:30px">{x}</p>' for x in v["paras"])
    return f'''<section class="s">{top()}
      <div class="body"><p class="kick">{v["kick"]}</p>
        <div style="margin-top:34px;width:1480px">{paras}</div></div>
      <div style="position:absolute;right:110px;bottom:130px;display:flex;gap:14px"><span style="width:34px;height:34px;border-radius:50%;background:var(--peri)"></span><span style="width:34px;height:34px;border-radius:50%;background:var(--teal)"></span><span style="width:34px;height:34px;border-radius:50%;background:var(--coral)"></span></div>
      {foot(L, 7)}</section>'''


# ---------------------------------------------------------------- texts
EN = {
    "lang": "en", "foot": "WESELF · PITCH",
    "s1": {"kick": "The idea", "sub": "human support",
           "c1": "Huge need for mental-health solutions", "c2": "Tech's ability to predict mental risks", "c3": "Support from local communities",
           "h1": "WeSelf connects three forces:",
           "forces": ["a huge global need for mental health;", "tech's ability to predict mental risks;", "the power of local communities to support vulnerable people."],
           "h2": "The app is built to:",
           "built": [("understand", "the user through journaling, tests and stats;"), ("anticipate", "when their system is starting to wobble;"),
                     ("guide", "them towards specific habits, goals, real-world places and people that can stabilise and support them.")]},
    "s2": {"kick": "For investors",
           "text": "WeSelf is a bet that the next generation of mental-health products won't be just meditation apps or tele-therapy marketplaces, but adaptive systems that combine AI, early-warning signals and community belonging <span class='hl'>to keep people well before they become clinical cases.</span>"},
    "s3": {"kick": "Who we talk to", "title": "Audiences", "cards": [
        {"t": "Everyday users", "who": "Students, workers, founders, caregivers", "rows": [
            ("Goal:", "validate the need and WeSelf's concept."),
            ("Emotional promise:", "«You don't have to wait for burnout to understand what's going on.»"),
            ("Key message:", "«WeSelf helps you catch wobble early: subtle changes in mood, energy and habits that often go unnoticed until you crash.»"),
            ("Channels:", "Instagram, Facebook, TikTok, YouTube.")]},
        {"t": "Professionals", "who": "Psychologists, coaches, researchers", "rows": [
            ("Goal:", "professional reputation and co-design for validation."),
            ("Key message:", "«WeSelf turns everyday micro-check-ins into structured signals you can use to open better conversations with clients, catch risk earlier and track client progress.»"),
            ("Channels:", "LinkedIn, forums, meetings.")]},
        {"t": "Partners &amp; investors", "who": "Institutions, universities, public bodies, funds, local communities", "rows": [
            ("Goal:", "validate WeSelf's vision, prove business potential and build credibility for scale."),
            ("Key message:", "«WeSelf is an early-warning and guidance layer for mental health that scales: one engine delivers personal support at the edge and strategic insight to universities, employers and communities. Investors back both impact and a repeatable B2B model.»"),
            ("Channels:", "events, direct messages, calls, meetings.")]}]},
    "s4": {"kick": "Where we stand", "title": "SWOT analysis", "cols": [
        ("Strengths", ["Founders' skills, knowledge and network", "A new approach to mental-health solutions in Italy", "Working product prototype already available", "Data detection", "Start-up structure: low costs, high flexibility"]),
        ("Weaknesses", ["New player in the mental-health market", "Lack of financial resources", "Lack of commitment if there are no quick results", "Low motivation if stakeholders do not believe in the vision"]),
        ("Opportunities", ["AI training and development", "High demand for mental-health solutions", "Good chance to reach a global audience and network", "Support for data analysis and studies", "Partnerships with institutions, associations and indirect competitors"]),
        ("Threats", ["Privacy breaches and misuse of data", "A technology-centric rather than human-centric approach", "Competitors' aggressiveness and innovation", "Low clarity about the app's usefulness for users", "Complaints about AI"])]},
    "s5": {"kick": "Market", "title": "Positioning",
           "paras": ["Most mental-health apps are meditation libraries or chat feeds, and they tend to keep people online.",
                     "<b>WeSelf is early warning + belonging:</b> it predicts wobble and routes users into offline support (habits, groups, buddies).",
                     "That's a different category: <b class='hl'>a community-based advisor that builds agency.</b>"],
           "ax_up": "AI powered", "ax_down": "Not AI powered", "ax_left": "Experience &amp; community validation", "ax_right": "Professional validation", "today": "today"},
    "s6": {"kick": "Product", "title": "Features", "legend": "early-warning and intervention signals", "rows": [
        ("journal", "Journaling", "MVP", ["1. Captures your daily micro-signals", "2. Turns raw entries into an «emotion model»", "3. Gives tailored reflections, no generic advice", "4. Links emotions, goals and values"]),
        ("goals", "Smart goals helper", "MVP", ["1. Starts from a vague intention", "2. Turns it into a SMART, psychologically realistic goal", "3. Breaks it into micro-actions connected to your day", "4. Links the goal to your journal data"]),
        ("stats", "Stats", "MVP", ["Shows your emotional timeline", "Reveals patterns and triggers", "Tracks the impact of your smart goals", "!Detects early-warning signs"]),
        ("test", "Psych test", "MVP", ["Maps key psychological dimensions", "Helps the rest of the app adapt to you", "!Spots possible areas of intervention"]),
        ("learn", "Learning", "V2", ["Organises content by real-life themes", "Each piece connects to an action", "Personalised by your data (tests, journal, goals, stats)", "Tracks what helps"]),
        ("community", "Community", "V2", ["Onboarding", "Belonging map: from data to real options", "Weekly belonging plan", "Buddy engine: don't go alone", "Feedback loop: from events back into WeSelf"])]},
    "s7": {"kick": "Conclusions", "paras": [
        "We live in a time when people can be connected to everything, and still feel deeply alone. Behind normal faces, normal routines and normal conversations, there are <span class='hl'>silent struggles, invisible weights and emotions that too often remain unheard.</span>",
        "<b style='font-family:Nunito;font-weight:900'><span class='we'>We</span><span class='self'>Self</span></b> was born from this space. <span class='hl'>Not to replace human connection, but to help make it possible again.</span> To turn hidden signals into understanding, and understanding into real support: presence, listening, circles of trust, people meeting people.",
        "Because technology matters only when it brings us back to what we need most: <span class='hl'>to be seen, to be understood, and to feel that we do not have to carry life alone.</span>"]},
}

IT = {
    "lang": "it", "foot": "WESELF · PITCH",
    "s1": {"kick": "L'idea", "sub": "supporto umano",
           "c1": "Un enorme bisogno di salute mentale", "c2": "La tecnologia sa prevedere i rischi", "c3": "Il sostegno delle comunità locali",
           "h1": "WeSelf unisce tre forze:",
           "forces": ["un enorme bisogno di salute mentale, in tutto il mondo;", "la capacità della tecnologia di prevedere i rischi per la salute mentale;", "la forza delle comunità locali nel sostenere le persone più fragili."],
           "h2": "L'app nasce per:",
           "built": [("capire", "la persona attraverso diario, test e statistiche;"), ("anticipare", "il momento in cui il suo equilibrio comincia a vacillare;"),
                     ("guidarla", "verso abitudini, obiettivi, luoghi reali e persone che possono darle stabilità e sostegno.")]},
    "s2": {"kick": "Per chi investe",
           "text": "WeSelf è una scommessa: la prossima generazione di prodotti per la salute mentale non sarà fatta solo di app di meditazione o di piattaforme di terapia online, ma di sistemi che si adattano alla persona e uniscono intelligenza artificiale, segnali precoci e appartenenza a una comunità, <span class='hl'>per far stare bene le persone prima che diventino casi clinici.</span>"},
    "s3": {"kick": "A chi parliamo", "title": "Pubblici", "cards": [
        {"t": "Utenti", "who": "Studenti, lavoratori, imprenditori, caregiver", "rows": [
            ("Obiettivo:", "validare il bisogno e l'idea di WeSelf."),
            ("Promessa emotiva:", "«Non devi aspettare di crollare per capire che cosa sta succedendo.»"),
            ("Messaggio chiave:", "«WeSelf ti aiuta ad accorgerti presto quando qualcosa vacilla: piccoli cambiamenti di umore, energia e abitudini che spesso passano inosservati finché non si crolla.»"),
            ("Canali:", "Instagram, Facebook, TikTok, YouTube.")]},
        {"t": "Professionisti", "who": "Psicologi, coach, ricercatori", "rows": [
            ("Obiettivo:", "reputazione professionale e co-progettazione per la validazione."),
            ("Messaggio chiave:", "«WeSelf trasforma i piccoli check-in quotidiani in segnali strutturati, utili per aprire conversazioni migliori con i clienti, cogliere prima i rischi e seguirne i progressi.»"),
            ("Canali:", "LinkedIn, forum, incontri.")]},
        {"t": "Partner e investitori", "who": "Istituzioni, università, enti pubblici, fondi, comunità locali", "rows": [
            ("Obiettivo:", "validare la visione di WeSelf, dimostrarne il potenziale di business e costruire credibilità per crescere."),
            ("Messaggio chiave:", "«WeSelf è uno strato di allerta precoce e di orientamento per la salute mentale che può crescere: un unico motore offre sostegno personale alle persone e dati strategici a università, aziende e comunità. Chi investe sostiene sia l'impatto sia un modello B2B replicabile.»"),
            ("Canali:", "eventi, messaggi diretti, chiamate, incontri.")]}]},
    "s4": {"kick": "Dove siamo", "title": "Analisi SWOT", "cols": [
        ("Punti di forza", ["Competenze, conoscenze e rete dei fondatori", "Un approccio nuovo alla salute mentale in Italia", "Prototipo del prodotto già disponibile e funzionante", "Rilevazione dei dati", "Struttura da start-up: costi bassi, grande flessibilità"]),
        ("Debolezze", ["Nuovo attore nel mercato della salute mentale", "Risorse finanziarie limitate", "Poco impegno se i risultati non arrivano presto", "Poca motivazione se gli stakeholder non credono nella visione"]),
        ("Opportunità", ["Addestramento e sviluppo dell'intelligenza artificiale", "Forte domanda di soluzioni per la salute mentale", "Buone possibilità di raggiungere un pubblico e una rete globali", "Supporto all'analisi dei dati e alla ricerca", "Partnership con istituzioni, associazioni e concorrenti indiretti"]),
        ("Minacce", ["Violazioni della privacy e uso improprio dei dati", "Un approccio centrato sulla tecnologia anziché sulla persona", "Aggressività e innovazione dei concorrenti", "Poca chiarezza sull'utilità dell'app per chi la usa", "Critiche verso l'intelligenza artificiale"])]},
    "s5": {"kick": "Mercato", "title": "Posizionamento",
           "paras": ["La maggior parte delle app per la salute mentale sono librerie di meditazioni o chat, e tendono a tenere le persone online.",
                     "<b>WeSelf è allerta precoce + appartenenza:</b> coglie i primi segnali di squilibrio e accompagna le persone verso un sostegno offline (abitudini, gruppi, compagni di percorso).",
                     "È una categoria diversa: <b class='hl'>una guida basata sulla comunità, che rende le persone protagoniste.</b>"],
           "ax_up": "Con intelligenza artificiale", "ax_down": "Senza intelligenza artificiale", "ax_left": "Validazione da esperienza e comunità", "ax_right": "Validazione professionale", "today": "oggi"},
    "s6": {"kick": "Prodotto", "title": "Funzionalità", "legend": "segnali di allerta precoce e possibili aree di intervento", "rows": [
        ("journal", "Diario", "MVP", ["1. Raccoglie i tuoi piccoli segnali quotidiani", "2. Trasforma le note in un «modello emotivo»", "3. Offre riflessioni su misura, niente consigli generici", "4. Collega emozioni, obiettivi e valori"]),
        ("goals", "Aiuto per gli obiettivi", "MVP", ["1. Parte da un'intenzione vaga", "2. La trasforma in un obiettivo SMART, realistico dal punto di vista psicologico", "3. Lo divide in micro-azioni legate alla tua giornata", "4. Collega l'obiettivo ai dati del diario"]),
        ("stats", "Statistiche", "MVP", ["Mostra il tuo andamento emotivo nel tempo", "Fa emergere schemi e fattori scatenanti", "Misura l'effetto dei tuoi obiettivi", "!Rileva i segnali di allerta precoce"]),
        ("test", "Test psicologici", "MVP", ["Mappano le dimensioni psicologiche principali", "Aiutano il resto dell'app ad adattarsi a te", "!Individuano possibili aree di intervento"]),
        ("learn", "Contenuti", "V2", ["Organizzati per temi di vita reale", "Ogni contenuto porta a un'azione", "Personalizzati con i tuoi dati (test, diario, obiettivi, statistiche)", "Misura che cosa aiuta davvero"]),
        ("community", "Comunità", "V2", ["Accoglienza dei nuovi utenti", "Mappa dell'appartenenza: dai dati a opzioni reali", "Piano settimanale di appartenenza", "Compagni di percorso: non andare da solo", "Ritorno dei dati: dagli eventi di nuovo in WeSelf"])]},
    "s7": {"kick": "Conclusioni", "paras": [
        "Viviamo in un tempo in cui si può essere connessi a tutto e, allo stesso tempo, sentirsi profondamente soli. Dietro volti normali, routine normali e conversazioni normali ci sono <span class='hl'>fatiche silenziose, pesi invisibili ed emozioni che troppo spesso restano inascoltate.</span>",
        "<b style='font-family:Nunito;font-weight:900'><span class='we'>We</span><span class='self'>Self</span></b> nasce da qui. <span class='hl'>Non per sostituire i legami umani, ma per aiutarli a tornare possibili.</span> Per trasformare i segnali nascosti in comprensione, e la comprensione in sostegno reale: presenza, ascolto, cerchie di fiducia, persone che incontrano persone.",
        "Perché la tecnologia conta solo quando ci riporta a ciò di cui abbiamo più bisogno: <span class='hl'>essere visti, essere capiti e sentire che non dobbiamo portare il peso della vita da soli.</span>"]},
}

for L in (EN, IT):
    html = head("WeSelf pitch") + s1(L) + s2(L) + s3(L) + s4(L) + s5(L) + s6(L) + s7(L) + "</body></html>"
    html = html.replace('<html>', f'<html lang="{L["lang"]}">', 1)
    open(os.path.join(HERE, f"weself-pitch-{L['lang']}.html"), "w").write(html)
print("ok")
