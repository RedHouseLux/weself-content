# Logo WeSelf 3D

- `weself-logo-3d.png`: 2048×2048, studio background (warm cream)
- `weself-logo-3d-transparent.png`: 2048×2048, transparent background
- `weself-logo-3d.blend`: Blender scene (Blender 5.3+), editable: heart halves, circuit lines, node rings, "We"/"Self" text, lights, camera

Rebuild (needs `pip install bpy==5.3.0 opencv-python-headless numpy`; bpy needs Python 3.13):

```bash
python source/extract.py ../logo/weself-heart-original.png   # traces the 2D logo into source/shapes.json (run from repo root)
python source/build.py -- 2048 128 weself-logo-3d            # resolution, samples, output name
python source/build.py -- 2048 128 weself-logo-3d-transparent alpha
```
