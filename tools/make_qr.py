"""Generate QR codes (SVG + PNG) pointing at the published page.

Usage: pip install "qrcode[pil]" && python tools/make_qr.py [URL]
"""
import sys
from pathlib import Path

import qrcode
import qrcode.image.svg

URL = sys.argv[1] if len(sys.argv) > 1 else "https://dillongardner.github.io/familyplan/nrc.html"
out = Path(__file__).resolve().parent.parent / "qr"
out.mkdir(exist_ok=True)

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, box_size=20, border=4)
qr.add_data(URL)
qr.make(fit=True)
qr.make_image(fill_color="black", back_color="white").save(out / "qr.png")
qr.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(out / "qr.svg")
print(f"Wrote {out}/qr.png and qr.svg for {URL}")
