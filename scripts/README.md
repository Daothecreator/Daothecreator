# Profile artwork

The README uses one continuous sequence of linked images. All 32 repository fields are self-contained SVGs. Their lettering is shaped with HarfBuzz and embedded as outlines, so font substitution cannot change the layout. `data/repos_snapshot.json` holds the public repository records and historical glyph outlines; `data/motion_profiles.json` records the material-specific motion assignments. Source references and font licenses are included in the repository.

To regenerate the fields:

```sh
python -m pip install -r requirements.txt
python scripts/generate_profile.py
python tests/validate_profile.py
```

The header is rendered from an animated Blender 4.3 scene. The mesh changes shape and contracts; the environment reflection is recalculated for every frame. Three wavefront meshes propagate after collapse. The camera, lettering, and illumination coordinates stay fixed.

```sh
blender -b -t 8 --python scripts/render_scene.py -- poster
blender -b -t 8 --python scripts/render_scene.py -- 0 288
python scripts/encode_header.py
python scripts/generate_profile.py
python tests/validate_profile.py
```

`PROFILE_RENDER_DIR` overrides the default `build/frames` output directory for rendering and encoding. The encoder requires FFmpeg with `libwebp_anim`. The animation contains 288 frames at 24 fps at 1920 × 800 pixels. Its WebP delivery uses full color at quality 100; the 3840 × 1600 PNG supplies the reduced-motion image. The SVG fields hide their motion when the reader requests reduced motion. GitHub displays this pre-rendered loop inside the README; it does not execute the Blender scene or track the visitor's camera or pointer.

To rebuild the included derivative font outlines from the original Inter source, install `fonttools[woff]` and `skia-pathops`, then run `python scripts/prepare_fonts.py`. The derivative fonts use the family name Profile; the original Inter license remains included.
