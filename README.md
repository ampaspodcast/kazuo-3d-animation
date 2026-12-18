# Kazuo 3D Animation

Repo animasi anak 3D vertikal untuk Kazuo Studio.
Pipeline: Google Flow (Veo 3.1 Lite, 5 klip x 8 detik / 50 kredit/hari) untuk visual Pixar-ish,
atau Remotion + three.js resmi untuk 3D kode blocky. Narasi Indonesia TTS lokal, caption, musik.

## Struktur
- `scripts/render.py` — rakit klip jadi MP4 vertikal + caption
- `prompts/` — template prompt Flow
- `examples/` — Bara, Eko, Derek
- `output/` — hasil render

## Pakai
```bash
python3 scripts/render.py --example bara --dry-run
python3 scripts/render.py --clips clip1.mp4 clip2.mp4 --title "Judul" --out output/video.mp4
```
