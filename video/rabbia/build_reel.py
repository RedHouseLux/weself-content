"""Build reel.html for the Reel «Sfogarsi o calmarsi?» (Kjærvik & Bushman, 2024).

Voice text = final script saved by the founder in the Claude editor (copione.html).
Run: python3 video/rabbia/build_reel.py  ->  video/rabbia/reel.html
Render: node tools/render-video.cjs video/rabbia/reel.html video/rabbia/weself-rabbia-reel.mp4 <END> 30
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

SCENES = [
    ("hook", "Quando la rabbia sale, c'è chi prende a pugni un cuscino o va a correre per sfogarsi. Ma funziona davvero?"),
    ("ricerca", "Una ricerca del 2024 ha messo insieme 154 lavori, con più di 10.000 persone, e ha confrontato due strade: alzare l'energia per sfogarsi, oppure abbassarla."),
    ("sfogo", "Colpire un sacco, urlare o correre, in media, non ha ridotto la rabbia. La corsa, anzi, l'ha fatta salire."),
    ("calma", "Invece respirare lentamente, rilassare i muscoli, la meditazione e lo yoga hanno ridotto sia la rabbia sia l'aggressività."),
    ("quanto", "In media, chi ha svolto un'attività rilassante è risultato più calmo il doppio delle volte rispetto a chi non l'ha fatto."),
    ("perche", "Secondo gli autori, la rabbia è fatta anche di corpo: battito, muscoli tesi, respiro corto. Sfogarsi non abbassa la fiamma. Calmare il corpo, sì."),
    ("sport", "E lo sport? Fa bene alla salute, ma per la rabbia non è risultato efficace. Con un'eccezione: i giochi con la palla, forse perché si gioca e ci si diverte."),
    ("opinione", "Secondo me il trucco è avere il gesto pronto prima che serva: tre respiri lenti, sempre gli stessi. Quando arriva la rabbia, non c'è tempo per inventarsi qualcosa."),
    ("fine", "Prova adesso: inspira lentamente, poi espira ancora più lentamente. Tre volte. Su WeSelf trovi strumenti che possono aiutarti: piccoli gesti in agenda, persone con il tuo stesso obiettivo e, se serve, uno specialista. Il link è in bio."),
]
WPS = 2.5  # calm conversational pace (words per second)


def dur(text):
    return max(4.0, round(len(text.split()) / WPS + 1.5, 1))


def chunks(text, limit=110):
    """Split the voice text into short subtitle chunks at sentence/clause breaks."""
    parts = re.split(r"(?<=[.?!…:;])\s+", text)
    out, cur = [], ""
    for p in parts:
        if len(p) > limit and "," in p:
            sub = re.split(r"(?<=,)\s+", p)
        else:
            sub = [p]
        for s in sub:
            if cur and len(cur) + 1 + len(s) > limit:
                out.append(cur)
                cur = s
            else:
                cur = (cur + " " + s).strip()
    if cur:
        out.append(cur)
    return out


T, caps, t = {}, [], 0.0
for sid, text in SCENES:
    d = dur(text)
    T[sid] = round(t, 2)
    cs = chunks(text)
    total = sum(len(c) for c in cs)
    a = t + 0.35
    span = d - 0.7
    for c in cs:
        b = a + span * len(c) / total
        caps.append([round(a, 2), round(b, 2), c])
        a = b
    t += d
END = round(t, 1)

html = open(os.path.join(HERE, "reel_template.html")).read()
html = html.replace("/*__T__*/", "const T=" + json.dumps(T) + ", END=" + str(END) + ";")
html = html.replace("/*__CAPS__*/", "const CAPS=" + json.dumps(caps, ensure_ascii=False) + ";")
open(os.path.join(HERE, "reel.html"), "w").write(html)
print("END", END)
for sid, _ in SCENES:
    print(sid, T[sid])
