# Fumetto animato 2D · test (15 s, Reel 9:16)

Test di stile: motion comic in 2D fatto in Blender con Grease Pencil, tutto generato da script.

- `weself-comic-test.mp4`: video 1080×1920, 24 fps, 15 s, senza audio (la musica si aggiunge in Instagram/TikTok)
- `weself-comic-test.blend`: scena Blender (5.3+) modificabile; ogni elemento è un oggetto separato (personaggi con braccia/gambe/viso, sfondi, didascalie)
- `source/`: script che costruiscono la scena (`scene.py`) e piccola libreria di disegno (`gp.py`), font Nunito convertiti in TTF

## Storia

| Tempo | Vignetta | Didascalia |
|---|---|---|
| 0–5 s | Scrivania di sera: chiude il portatile, ma pensieri e notifiche continuano | «C'è chi chiude il computer…» / «…ma la testa resta al lavoro.» |
| 5–10 s | Passeggiata al tramonto, badge «10'» | «Un piccolo passo: 10 minuti a piedi, ogni sera.» |
| 10–13 s | Arrivano due amici, salutano, cuori | «Un'abitudine alla volta. Meglio se insieme.» |
| 13–15 s | Chiusura con logo | «Piccole abitudini, insieme.» · weself.app |

Nessun dato o studio citato, quindi nessuna fonte da verificare. Se diventa un post vero, servono caption e «Un'onestà necessaria» secondo le regole editoriali.

## Rigenerare

Richiede `pip install bpy==5.3.0 fonttools brotli` (Python 3.13) e, su Linux senza GPU, Mesa (`libegl1 libgl1-mesa-dri`).

```bash
python source/scene.py -- preview 20,100,180,290,355   # anteprime a bassa risoluzione in preview/
python source/scene.py -- frames 1 360                  # fotogrammi in frames/
ffmpeg -framerate 24 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 weself-comic-test.mp4
```

Note tecniche (Blender 5.x): i riempimenti Grease Pencil creati da script compaiono solo se ogni tratto ha un `fill_id` diverso da 0; il testo è convertito in Grease Pencil perché i disegni 2D vengono sempre resi sopra gli oggetti 3D.
