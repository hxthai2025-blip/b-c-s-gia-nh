"""Build the BacSi AI-presenter studio assets (SVG + PNG).

Run:  python3 _tools/presenter/build_assets.py
Outputs go to _tools/presenter/assets/. PNGs are rendered with the
pre-installed Playwright Chromium (Node).
"""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

NAVY_DEEP = "#0B2230"
NAVY = "#183C48"
TEAL = "#087E83"
TEAL_LIGHT = "#20A89B"
MINT = "#7FD6CC"

# Line-art digestive tract, drawn in a 600x760 box, placed on the right third.
DIGESTIVE = f"""
<g fill="none" stroke="{MINT}" stroke-linecap="round" stroke-linejoin="round">
  <!-- esophagus -->
  <path d="M300 0 C300 60 296 120 298 190 C300 230 306 250 318 262" stroke-width="10" opacity=".55"/>
  <!-- liver (soft outline) -->
  <path d="M90 250 C150 200 260 205 300 240 C285 300 230 340 150 345 C105 345 75 300 90 250 Z" stroke-width="4" opacity=".35"/>
  <!-- stomach -->
  <path d="M318 262 C370 240 450 250 470 300 C492 360 450 420 380 430 C330 438 300 420 278 400
           M318 262 C340 290 360 330 340 360 C325 382 300 392 278 400" stroke-width="6" opacity=".6"/>
  <!-- duodenum -->
  <path d="M278 400 C250 410 236 440 250 470 C262 496 300 498 318 480" stroke-width="6" opacity=".5"/>
  <!-- large intestine frame -->
  <path d="M170 690 C150 640 140 560 150 500 C160 470 190 462 240 466
           C330 470 420 462 470 470 C510 478 516 520 512 580 C508 640 500 690 470 715
           C430 745 330 748 300 720" stroke-width="18" opacity=".28"/>
  <!-- small intestine coils -->
  <path d="M318 480 C360 500 420 500 430 530 C440 560 380 560 340 560 C290 560 230 560 230 590
           C230 620 300 615 350 615 C410 615 450 620 440 650 C430 680 360 670 320 670
           C280 670 240 672 250 695 C258 712 290 712 300 720" stroke-width="7" opacity=".45"/>
  <!-- appendix + rectum -->
  <path d="M170 690 C165 710 168 725 178 735" stroke-width="6" opacity=".3"/>
  <path d="M300 720 C300 740 302 755 302 760" stroke-width="10" opacity=".3"/>
</g>
<g fill="{MINT}">
  <circle cx="380" cy="330" r="7" opacity=".9"/>
  <circle cx="380" cy="330" r="18" opacity=".18"/>
</g>
"""

def background(guides: bool) -> str:
    g = []
    g.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{NAVY_DEEP}"/>
    <stop offset=".55" stop-color="{NAVY}"/>
    <stop offset="1" stop-color="{TEAL}"/>
  </linearGradient>
  <radialGradient id="key" cx=".42" cy=".38" r=".55">
    <stop offset="0" stop-color="#ffffff" stop-opacity=".16"/>
    <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="rim" cx=".9" cy=".2" r=".5">
    <stop offset="0" stop-color="{TEAL_LIGHT}" stop-opacity=".35"/>
    <stop offset="1" stop-color="{TEAL_LIGHT}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vig" cx=".5" cy=".5" r=".75">
    <stop offset=".6" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity=".45"/>
  </radialGradient>
  <filter id="blur"><feGaussianBlur stdDeviation="2.2"/></filter>
  <filter id="bokeh"><feGaussianBlur stdDeviation="14"/></filter>
  <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse">
    <path d="M48 0H0V48" fill="none" stroke="#ffffff" stroke-opacity=".035" stroke-width="1"/>
  </pattern>
</defs>
<rect width="1920" height="1080" fill="url(#bg)"/>
<rect width="1920" height="1080" fill="url(#grid)"/>
<rect width="1920" height="1080" fill="url(#rim)"/>
<rect width="1920" height="1080" fill="url(#key)"/>''')
    # soft bokeh lights (studio depth of field)
    import random
    random.seed(115)
    for _ in range(22):
        x, y = random.randint(0, 1920), random.randint(0, 700)
        r = random.randint(18, 60)
        op = random.uniform(.04, .12)
        col = random.choice([MINT, TEAL_LIGHT, "#ffffff"])
        g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity="{op:.2f}" filter="url(#bokeh)"/>')
    # curved studio panel behind the presenter
    g.append(f'<path d="M0 860 C500 800 1400 800 1920 860 V1080 H0 Z" fill="{NAVY_DEEP}" opacity=".55"/>')
    g.append(f'<path d="M0 860 C500 800 1400 800 1920 860" fill="none" stroke="{TEAL_LIGHT}" stroke-opacity=".5" stroke-width="3"/>')
    # display panel with the digestive graphic, right third, slightly defocused
    g.append(f'''<g transform="translate(1330 120)" filter="url(#blur)">
  <rect x="-40" y="-30" width="560" height="760" rx="28" fill="#ffffff" fill-opacity=".035" stroke="{MINT}" stroke-opacity=".18" stroke-width="2"/>
  <g transform="scale(.8) translate(10 10)">{DIGESTIVE}</g>
</g>''')
    # faint cross + ECG line on the left
    g.append(f'''<g opacity=".14" filter="url(#blur)" fill="none" stroke="{MINT}" stroke-width="4">
  <path d="M60 520 H230 L255 460 L285 590 L315 500 L335 520 H520"/>
  <path d="M150 300 h40 v-40 h40 v40 h40 v40 h-40 v40 h-40 v-40 h-40 Z"/>
</g>''')
    g.append('<rect width="1920" height="1080" fill="url(#vig)"/>')
    if guides:
        g.append('''<g font-family="Be Vietnam Pro, Arial, sans-serif" fill="none">
  <rect x="96" y="54" width="1728" height="972" stroke="#ffcc00" stroke-dasharray="12 10" stroke-width="2"/>
  <rect x="192" y="108" width="1536" height="864" stroke="#ff8800" stroke-dasharray="6 8" stroke-width="2"/>
  <path d="M640 0V1080M1280 0V1080M0 360H1920M0 720H1920" stroke="#ffffff" stroke-opacity=".25"/>
  <!-- presenter silhouette: medium close-up, head top ~8% from frame top, eyes on upper third line -->
  <g fill="#ffffff" fill-opacity=".12" stroke="#ffffff" stroke-opacity=".6" stroke-width="2">
    <ellipse cx="860" cy="330" rx="125" ry="160"/>
    <path d="M800 470 h120 v70 h-120 Z"/>
    <path d="M480 1080 C490 760 600 600 860 590 C1120 600 1230 760 1240 1080 Z"/>
  </g>
  <text x="860" y="365" text-anchor="middle" fill="#ffffff" font-size="26" fill-opacity=".9">mắt ≈ đường 1/3 trên</text>
  <text x="1730" y="100" text-anchor="end" fill="#ffcc00" font-size="22">Action safe 90%</text>
  <text x="1700" y="150" text-anchor="end" fill="#ff8800" font-size="22">Title safe 80%</text>
  <text x="1610" y="900" text-anchor="middle" fill="#ffffff" font-size="22" fill-opacity=".8">vùng đồ họa / chữ minh họa</text>
</g>''')
    g.append('</svg>')
    return "\n".join(g)


LOWER_THIRD = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
<defs>
  <linearGradient id="lt" x1="0" x2="1">
    <stop offset="0" stop-color="{NAVY_DEEP}" stop-opacity=".92"/>
    <stop offset="1" stop-color="{NAVY}" stop-opacity=".80"/>
  </linearGradient>
</defs>
<g transform="translate(192 846)" font-family="Be Vietnam Pro, Arial, sans-serif">
  <rect width="760" height="112" rx="14" fill="url(#lt)"/>
  <rect width="10" height="112" rx="5" fill="{TEAL_LIGHT}"/>
  <text x="38" y="50" font-size="38" font-weight="700" fill="#ffffff">BacSi · Kiến thức tiêu hóa</text>
  <text x="38" y="90" font-size="25" fill="{MINT}">Người dẫn chương trình AI – không phải bác sĩ thật</text>
</g>
</svg>'''


def render(svg_name: str, png_name: str, transparent: bool = False):
    """Rasterise with Node Playwright (the pre-installed Chromium)."""
    import json, subprocess
    svg = (OUT / svg_name).resolve()
    png = (OUT / png_name).resolve()
    js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const pg = await b.newPage({{ viewport: {{ width: 1920, height: 1080 }}, deviceScaleFactor: 1 }});
  await pg.goto('file://' + {json.dumps(str(svg))});
  await pg.waitForTimeout(300);
  await pg.screenshot({{ path: {json.dumps(str(png))}, omitBackground: {str(transparent).lower()} }});
  await b.close();
}})();
"""
    subprocess.run(["node", "-e", js], check=True)


if __name__ == "__main__":
    (OUT / "studio-background.svg").write_text(background(False), encoding="utf-8")
    (OUT / "framing-guide.svg").write_text(background(True), encoding="utf-8")
    (OUT / "lower-third.svg").write_text(LOWER_THIRD, encoding="utf-8")
    render("studio-background.svg", "studio-background-1920x1080.png")
    render("framing-guide.svg", "framing-guide-1920x1080.png")
    render("lower-third.svg", "lower-third-1920x1080.png", transparent=True)
    print("ok")
