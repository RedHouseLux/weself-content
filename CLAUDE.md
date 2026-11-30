# WeSelf · Content generator

This repository holds WeSelf's social content: carousels, articles, video/Reel kits, the brand assets and the templates to make new ones. The person you work with is the WeSelf founder. Talk to them in the language they write in (often Italian); content is in Italian.

Weekly topic signals come from a separate project (repo `RedHouseLux/weself-listening` and the Notion database **Temi**); this repo is only for making content. Brief, brand book and plan also live in Notion: page **WeSelf · Temi della settimana** → «Brief per nuove sessioni (Claude)», «Brand identity», «Piano editoriale».

**Meme e fumetti:** a separate session handles the «Scienza da ridere» memes and comics, on its own branch (`claude/meme`), inside `meme/` (see `meme/CLAUDE.md`). Do not edit `meme/` from here.

**LinkedIn:** a separate session handles LinkedIn content, on its own branch, inside `linkedin/` (see `linkedin/CLAUDE.md`). Do not edit `linkedin/` from here; shared folders (`templates/`, `brand/`, `fonts/`, `tools/`) change only with the founder's agreement, because both sessions use them.

## What WeSelf is (describe only these 4 features)

1. **Costruire abitudini sane:** a goal becomes a week of small actions already in the agenda.
2. **Trovare chi ha il tuo obiettivo:** nearby or among the friends you already have.
3. **Una comunità dove ci si sostiene:** small groups, anonymous too.
4. **Uno specialista, se serve:** the user asks for the contact and decides what to show.

Website: https://www.weself.app (Italian /it, articles /it/articles, download /it/install).

## Editorial rules (agreed with the founder; all mandatory)

- **One study (or one survey) per post.** Translate the numbers. Explain what was measured. Exception: a long YouTube video is built around one main study and may cite other studies in support (each verified the same way, all listed in the description).
- **Only verified numbers.** Read the source yourself: PubMed via `eutils.ncbi.nlm.nih.gov` (esearch/efetch return abstracts), Europe PMC (`www.ebi.ac.uk/europepmc/webservices/rest/search`). Journal sites are paywalled; if only the abstract is available, use only what the abstract says and say so in the kit. If a source cannot be reached, say so; never fill gaps.
- **Third person for negative information** («molte persone», «chi da bambino era impulsivo», «c'è chi…»). «Tu» only for invitations and positive actions.
- **Percentages** rather than «x su 100» (e.g. «78%»). Effect sizes (d, g) are converted with Cohen's U3 = Φ(d) and the method is explained in the first comment.
- **Words:** «studi» (not «esperimenti») for the studies in a meta-analysis; the meta-analysis itself is «la ricerca»; avoid «negli studi» for academic performance (use «rendimento», «risultati»).
- **Verb tenses:** past for findings («è risultato», «ha mostrato»), conditional for what was planned («chi avrebbe seguito»), future for what is missing («serviranno»), present only for general truths and for the reader.
- **Full, flowing sentences** on slides; more text is fine.
- **Length:** 8 slides is the usual shape, but add slides whenever a concept needs more explanation to be understood (Instagram and Facebook allow up to 20). One idea per slide beats a crowded slide.
- **Every post has:** a «Mito o realtà?» slide, a «limiti» slide, the source on each slide, «Un'onestà necessaria» in the caption (the study is not about WeSelf), and for sensitive topics (anxiety, loneliness, addiction, stress) a support reference to verify before publishing (medico di base, servizi universitari, Telefono Amico Italia, 112; gambling: Telefono Verde ISS 800 558 822).
- **Visuals:** no people in illustrations or photos unless the founder asks for them for that post (agreed Nov 2026).
- **Highlights:** a highlighted word or phrase (`.hl`, also `.t`/`.p`) changes only its text colour, and the colour is **orange** (#D9592A; light orange #FFB48C on the blue CTA; #F5A57E on the dark «Curiosità» theme). Exceptions kept for the yellow bias theme: peri on the bias cover, yellow on the bias CTA. No background band and no underline (agreed Nov 2026; set in `templates/carousel/head.html`, `templates/bias/bias.html`, `templates/curiosita/dark.html`).
- **No clinical promises** (WeSelf never «cura», «tratta», «risolve»). **No political stances.** Never comment on local crime news.

## How to make a carousel

1. Pick the topic (Notion Temi / the founder) and **one** source; verify it (see above).
2. Copy `templates/carousel/head.html` into `carosselli/<name>/` (it holds the brand CSS; fonts are in `/fonts`, referenced relatively) and write `body.html` with `<section class="slide" id="s1">…</section>` per slide (1080×1350). Look at `carosselli/ansia/body.html` and `carosselli/stress/body.html` for the slide types: cover, «La ricerca», numbers, «I numeri, tradotti», «Che cosa ha funzionato», «Mito o realtà?» (`.warmbg` + `.badge.mito`), «I limiti», CTA (`.cta`, peri background).
3. `cat head.html body.html > slides.html`, copy `templates/carousel/weself-mark.png` next to it, then `node tools/render.cjs carosselli/<name> weself-<name>`. It writes the PNGs and flags any OVERFLOW.
4. Look at every slide (make a contact sheet with PIL) before sending.
5. Write `kit-pubblicazione-<name>.md`: when to post, caption IG/FB (+ short TikTok), first comment with the full citation + DOI + how numbers were converted, one alt text per slide, reliability notes.
6. Zip PNGs + kit and send them to the founder.

## Animated Reels (no face)

Build the Reel as a 1080×1920 HTML page that exposes `window.render(t)` (draw the frame at second t; opaque scenes with cross-dissolves), then `node tools/render-video.cjs <page.html> <out.mp4> <seconds> 30` (Playwright screenshots + ffmpeg). On-screen text = voice-over script, so it doubles as subtitles; keep text between 220 and 1480 px from the top. See `video/dunedin/animato/`.

## «Curiosità» format (hypotheses and theory papers)

Agreed with the founder (Nov 2026) for papers with no data of their own to translate (hypotheses, theory, reviews of ideas). It is the exception to «translate the numbers»; every other rule still applies.

- **Look:** brand dark theme. Build with `cat head.html dark.html body.html > slides.html`, copying `templates/curiosita/dark.html` next to `head.html` (night-navy background with a dotted texture, same fonts, colours and node motif; peri CTA with navy text). See `carosselli/coscienza/`.
- **Label it:** cover pill `<span class="tag"><i></i>Curiosità · un'ipotesi, non un risultato</span>`; the caption opens with «Curiosità · un'ipotesi, non un risultato.»; the source line ends with «(ipotesi)».
- **Wording:** the hypothesis in the conditional («nascerebbe», «sceglierebbe»); evidence the authors cite as theirs («gli indizi che gli autori raccolgono»); say plainly when it goes against the mainstream view and what that view is.
- **Slides:** «Ipotesi o certezza?» replaces «Mito o realtà?» (badge `.badge.dip` «DA VERIFICARE»); «Perché è solo un'ipotesi» replaces «I limiti» (no new data, mainstream view, animal studies, what is hard to measure).
- **Numbers:** none unless they are verified like any other number. Our link to WeSelf goes only on the CTA slide and is declared as ours in «Un'onestà necessaria».
- **Frequency:** at most one every 2–3 weeks; never on clinical advice.

## «Il bias della settimana» (weekly column)

Agreed with the founder (Nov 2026): one carousel every week (Saturday), bright yellow theme (`--sun` #FFD23F: full-yellow cover, light-yellow inner slides, yellow pills/highlights, peri CTA with yellow button), built with `cat head.html bias.html body.html > slides.html` (`templates/bias/bias.html`: lens icon, `.rub`, `.occ`, `.ep`, `.trucco`). Cover: «Il bias della settimana · #N», subtitle «Le scorciatoie della mente», an occhiello with the everyday situation, then the bias name. Slides: Succede a molti → lo studio → i numeri, tradotti → perché succede → Mito o realtà? → I limiti → Il trucco + WeSelf. All editorial rules apply; only replicated biases; tone curious, never «you are irrational». Bias bank: `piano/piano-editoriale-weself.md`, section 3quater.

## «Meme» format (Umorismo pillar)

Agreed with the founder (24 Nov 2026). A light, shareable post built on one verified study, like every other post. **Made by the dedicated meme session: the full, up-to-date rules are in `meme/CLAUDE.md`;** the summary below is kept for reference.

- **Shape:** one single image (1080×1350) for Instagram/Facebook, plus an optional short animated loop (1080×1920, 8–15 s, no voice-over) for Reels/TikTok, built like the animated Reels (`window.render(t)` + `tools/render-video.cjs`). Folder `meme/<name>/`.
- **Shareable first:** the joke must be funny for anyone, not only for WeSelf followers: an everyday situation people recognise in themselves or a friend, so they share it with their own audience (tag, send, repost). No inside jokes about WeSelf (followers, our posts, our app): WeSelf is the signature (logo, sticker, science line), not the subject.
- **Voice:** first person «io» is allowed for small, harmless self-irony («io quando…», «io a marzo / io a novembre»). We laugh at the situation, never at people or groups.
- **Look:** teal background with the «SCIENZA DA RIDERE» sticker (column look being finalised). Our own meme structures (chats, calendars, expectation vs reality, «nessuno: / io:», no / sì) drawn in brand style with emoji and icons, or a classic meme image only when it is a licensed stock photo (e.g. from Canva) chosen by the founder; real photo, not AI; check the Pro licence. No screenshots from films, TV, music videos or other creators.
- **Comics and cartoons:** strips and cartoons may use drawn humans and animals (founder's choice, 24 Nov 2026), as well as objects with faces. Characters are stylised, never real people.
- **Our own characters, never someone else's:** we take inspiration from how famous strips work (two inner voices with opposite characters, a recurring distractor, a callback punchline), but we never copy their characters or style (e.g. Heart and Brain by The Awkward Yeti is protected). Recurring WeSelf characters: **Agenda** (teal notebook with glasses, organised), **Voglia** (coral fireball, impulsive), both with soft arms and legs in their own colour, mitten hands, white sneakers, eyebrows and shiny eyes (founder: «less creepy, more human»), **Notifica** (yellow bell, the distractor); drawn in **3D** (clay look, three.js, no AI): scenes and character kit in `meme/agenda-voglia/3d/scene.html` (one panel per `?p=N`, render with `node meme/agenda-voglia/3d/render.cjs` after `npm install three@0.160.0` there), layout and bubbles in `meme/agenda-voglia-3d/build.py`. The old flat drawing code is in `meme/agenda-voglia/build.py`.
- **Funny in every panel:** comics must make people laugh, not just tell a story: each panel needs a gag (exaggeration, a visual joke, an absurd detail, a deadpan line), and the last panel a punchline.
- **Coherent story and setting:** the dialogue builds from panel to panel (later lines call back earlier ones) and every object belongs where it is: one recognisable place (bedroom, living room, office), objects that are used, not floating, and recurring characters or props that react (e.g. the sofa).
- **Column tag:** the «Scienza da ridere» sticker with the laughing flask (`meme/_stile/sticker.html`), top right on the teal background; bold title with a dark offset shadow.
- **Let the drawing tell the joke:** the illustration takes most of the space and must be funny on its own; never explain the joke on the image. Text on the image is only the setup line, short labels inside the drawing and the source line.
- **Science:** the verified fact lives inside the drawing (a label, a count, e.g. 3 faces out of 13 = 23%) plus a short source line («Fonte: Autore, anno»); the explanation of the study goes in the caption. Because there is only one image, «Mito o realtà?», «I limiti» and «Un'onestà necessaria» go in the caption; full citation + DOI in the first comment, as usual.
- **Never** on loneliness, anxiety, grief, addiction or other sensitive topics; never on 25 November or other awareness days; no political or local-news jokes.
- **Frequency:** about one a week.

Brand: colours and type are in the CSS of `templates/carousel/head.html` (teal = Self, peri = We, coral = one warm accent per asset; Nunito + Literata). Logos in `brand/logo/`. Full design system: https://claude.ai/artifact/214XU3j96pZnVaHHELpgBa

## Status (9 November 2026)

| Content | Folder | State |
|---|---|---|
| Dunedin study (self-control) — article IT/EN on weself.app, carousel 7 slides | `articoli/`, `carosselli/dunedin/` | Published |
| Ansia da esame — Huntley et al. 2019 | `carosselli/ansia/` | Published |
| Solitudine — sondaggio SWG per Acri e Assifero (ott. 2026) | `carosselli/solitudine/` | Published |
| Stress / staccare dal lavoro — Karabinski et al. 2021 | `carosselli/stress/` | Published |
| Abitudini / quanto tempo serve — Singh et al. 2024 | `carosselli/abitudini/` | Published |
| Amicizia / quante ore per diventare amici — Hall 2019 (pillar Relazioni) | `carosselli/amicizia/` | Published |
| Gentilezza (13 Nov) — Kumar & Epley 2023 (pillar Relazioni) | `carosselli/gentilezza/` | Published |
| Curiosità · coscienza nel tronco encefalico — Devor & Baron 2026 (first «Curiosità» post) | `carosselli/coscienza/` | Published |
| Coppia / una coppia felice si costruisce — Joel et al. 2020 (pillar Relazioni, first couples post) | `carosselli/coppia/` | Published |
| Ansia da prestazione / il batticuore può diventare un alleato — Yeager et al. 2022 | `carosselli/prestazione/` | Published; Reel on Brooks 2014 in `video/emozionato/` |
| Reel animato «Sono emozionato» — Brooks 2014 (follow-up to the performance-anxiety carousel) | `video/emozionato/` | Published (89 s, founder voice-over) |
| Invidia / pesa sul benessere, cala con l'età — Mujcic & Oswald 2018 (first envy post) | `carosselli/invidia/` | Published |
| Curiosità · invidia, perché la proviamo — Ramachandran & Jalal 2017 | `carosselli/invidia-perche/` | Not published (founder's choice) |
| Il bias della settimana #1 · effetto riflettore — Gilovich, Medvec & Savitsky 2000 | `carosselli/bias-01-riflettore/` | Published |
| Il bias della settimana #2 · liking gap — Boothby et al. 2018 (percentages computed from the authors' public OSF data) | `carosselli/bias-02-liking-gap/` | Published (real Canva photo on the cover) |
| Il bias della settimana #3 · illusione della fine della storia — Quoidbach, Gilbert & Wilson 2013 | `carosselli/bias-03-fine-storia/` | Published (real Canva photo on the cover) |
| Leadership / leader non si nasce: si impara — Lacerenza et al. 2017 (first Leadership post) | `carosselli/leadership/` | Ready, not published (Sun 15 Nov) |
| Abitudini / un buon proposito regge meglio con un «se… allora…» — Gollwitzer & Sheeran 2006 | `carosselli/se-allora/` | Published |
| Schermi / due settimane senza internet sul telefono hanno migliorato umore e attenzione — Castelo et al. 2025 | `carosselli/senza-internet/` | Published |
| Relazioni / molti uomini pensano che agli amici non interessi come stanno, non è così — Kardas, Kumar & Epley 2022 (Giornata internazionale dell'uomo) | `carosselli/come-stai/` | Published (Wed 18 Nov) |
| Reel animato «Dove sentiamo le emozioni» — Volynets et al. 2020 (bodily maps, stylised bodies, founder opinion) | `video/mappe-emozioni/` | Published (Mon 16 Nov, 115 s, founder voice-over) |
| Reel animato «Dal volere al fare, in quattro passi» (WOOP) — Wang, Wang & Gai 2021 (founder opinion on the «why») | `video/woop/` | Ready, voice-over to record (99 s) |
| Reel animato «Sfogarsi o calmarsi?» — Kjærvik & Bushman 2024 (meta-analysis, 154 reports; «il doppio delle volte» = probability of superiority 67% vs 33%) | `video/rabbia/` | Ready, voice-over to record (84 s; founder's saved script, no opinion scene; stylised people in scene 4 at founder's request) |
| Direzione / scrivere del proprio lavoro futuro ha aiutato a rimuginare di meno — Sun & Yang 2026 (three-arm RCT, 486 students) | `carosselli/direzione/` | Published |
| Solitudine / qualche telefonata ha fatto sentire meno sole persone che uscivano poco di casa — Kahlon et al. 2021 (RCT, 240 adults, young volunteer callers) | `carosselli/telefonata/` | Ready, not published (Tue 24 Nov) |
| Etica / molte persone oneste sono rimaste accanto a chi mentiva per loro («ethical free riding») — Gross, Leib, Offerman & Shalvi 2018 | `carosselli/mani-pulite/` | Ready, not published (Wed 25 Nov) |
| Meme «Dobbiamo vederci!» — Hall 2019 (first «Meme» post: single image + 16 s animated Reel) | `meme/dobbiamo-vederci/` | Ready, not published (Thu 26 Nov) |
| Video YouTube + Reel kit on Dunedin | `video/dunedin/` | Ready, not produced yet |
| Reel animato Dunedin (no face, voice-over by the founder) | `video/dunedin/animato/` | Published (53 s, founder voice-over and opinion) |

Open items: a real-life photo for the Dunedin article; the Dunedin article title still uses «te» (founder may want third person); the content plan in `piano/` is v1 and is being redefined around weekly trends (Instagram, Facebook, TikTok; Italy + Caserta/Campania); it now has three recurring pillars (Relazioni incl. couples, Leadership, Umorismo with a lighter tone), see section 3bis.
