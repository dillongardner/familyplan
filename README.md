# familyplan

Static GitHub Pages site: https://www.gardner.fyi/familyplan/nrc.html

- `nrc.html`, `style.css` – the page
- `assets/background.jpg` – tiled collage of `assets/IMG_*` photos; rebuild with `python tools/make_background.py` (needs pillow)
- `qr/qr.svg`, `qr/qr.png` – QR code linking to the page
- `tools/make_qr.py` – regenerate the QR (`pip install "qrcode[pil]" && python tools/make_qr.py [URL]`)

Deployed by `.github/workflows/pages.yml` on push to `main`. In repo Settings → Pages, set Source to **GitHub Actions**.
