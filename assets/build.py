"""Writes the animated SVGs for the profile README, in dark and light.

Run:  python3 assets/build.py
GitHub shows SVGs through <img>, so: no web fonts, no scripts, CSS animation only.
"""
from pathlib import Path

OUT = Path(__file__).parent

THEMES = {
    "dark": dict(bg="#0f1011", grid="#1c1d20", ink="#f3f2ee", ink2="#a6a49d", ink3="#5c5b57",
                 red="#e5202f", spec="#7d9bff", track="#2a2b2e", knob="#f3f2ee", card="#17181a"),
    "light": dict(bg="#f3f2ee", grid="#e4e2db", ink="#111111", ink2="#55544f", ink3="#9a988f",
                  red="#e5202f", spec="#3f63e0", track="#d6d4cc", knob="#ffffff", card="#fbfaf7"),
}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
SERIF = "'Iowan Old Style','Palatino Linotype',Georgia,'Times New Roman',serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def grid(t, w, h, step=24):
    return f'''<defs>
  <pattern id="g" width="{step}" height="{step}" patternUnits="userSpaceOnUse">
    <path d="M {step} 0 L 0 0 0 {step}" fill="none" stroke="{t['grid']}" stroke-width="1"/>
  </pattern>
</defs>
<rect width="{w}" height="{h}" fill="{t['bg']}"/>
<rect width="{w}" height="{h}" fill="url(#g)"/>'''


def hero(t):
    w, h = 1200, 440
    steps = ["Hypothesis", "Prototype", "Tune", "Ship", "Watch"]
    strip = []
    for i, s in enumerate(steps):
        x = 64 + i * 150
        strip.append(
            f'<g class="step" style="animation-delay:{i * 1.2}s">'
            f'<text x="{x}" y="392" class="mono s">0{i + 1}</text>'
            f'<text x="{x + 26}" y="392" class="sans st">{s}</text></g>'
        )
        if i < len(steps) - 1:
            strip.append(f'<text x="{x + 128}" y="392" class="mono arrow">→</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Dulaj Prabasha. I experiment on how software feels.">
<style>
  .mono {{ font-family: {MONO}; }}
  .sans {{ font-family: {SANS}; }}
  .serif {{ font-family: {SERIF}; }}
  .kick {{ font-size: 13px; letter-spacing: .14em; fill: {t['ink2']}; }}
  .h1 {{ font-size: 64px; fill: {t['ink']}; letter-spacing: -1.5px; }}
  .sub {{ font-size: 19px; fill: {t['ink2']}; }}
  .spec {{ fill: {t['spec']}; font-size: 12px; }}
  .s {{ font-size: 12px; fill: {t['ink3']}; }}
  .st {{ font-size: 15px; fill: {t['ink2']}; }}
  .arrow {{ font-size: 14px; fill: {t['ink3']}; }}
  .reveal {{ opacity: 0; animation: up .9s cubic-bezier(.2,.8,.2,1) forwards; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
  .ul {{ stroke-dasharray: 230; stroke-dashoffset: 230; animation: draw 1.1s 1.2s cubic-bezier(.6,0,.2,1) forwards; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  .pulse {{ animation: pulse 1.6s ease-in-out infinite; transform-origin: 862px 58px; }}
  @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .25; }} }}
  .knob {{ animation: knob 4s infinite; }}
  @keyframes knob {{
    0%,8%   {{ transform: translateX(0); animation-timing-function: cubic-bezier(.3,1.7,.55,1); }}
    30%,58% {{ transform: translateX(80px); animation-timing-function: cubic-bezier(.3,1.7,.55,1); }}
    80%,100% {{ transform: translateX(0); }}
  }}
  .on {{ animation: on 4s infinite; }}
  @keyframes on {{ 0%,8% {{ opacity: 0; }} 20%,58% {{ opacity: 1; }} 70%,100% {{ opacity: 0; }} }}
  .step text.st {{ animation: lit 6s infinite; animation-delay: inherit; }}
  .step {{ animation: none; }}
  @keyframes lit {{ 0%,4% {{ fill: {t['ink2']}; }} 8%,18% {{ fill: {t['red']}; }} 24%,100% {{ fill: {t['ink2']}; }} }}
  .dash {{ stroke-dasharray: 4 4; animation: march 1s linear infinite; }}
  @keyframes march {{ to {{ stroke-dashoffset: -8; }} }}
</style>
{grid(t, w, h)}
<g class="reveal">
  <text x="64" y="64" class="mono kick">FIG. 0 · DULAJ PRABASHA · OVERMAN LABS · COLOMBO</text>
</g>
<g class="reveal" style="animation-delay:.1s">
  <circle class="pulse" cx="862" cy="58" r="5" fill="{t['red']}"/>
  <text x="876" y="63" class="mono kick">3 EXPERIMENTS RUNNING</text>
</g>
<g class="reveal" style="animation-delay:.25s">
  <text x="60" y="160" class="serif h1">I experiment on</text>
</g>
<g class="reveal" style="animation-delay:.45s">
  <text x="60" y="236" class="serif h1">how software <tspan fill="{t['red']}" font-style="italic">feels.</tspan></text>
  <path class="ul" d="M 452 254 C 520 246, 600 262, 676 250" fill="none" stroke="{t['red']}" stroke-width="3" stroke-linecap="round"/>
</g>
<g class="reveal" style="animation-delay:.7s">
  <text x="64" y="300" class="sans sub">One-person UX lab. I build habit apps for iOS &amp; Android, tune every motion by hand,</text>
  <text x="64" y="328" class="sans sub">and teach how AI agents work under the hood.</text>
</g>

<!-- the switch -->
<g class="reveal" style="animation-delay:.9s">
  <g transform="translate(900,150)">
    <rect x="0" y="0" width="160" height="80" rx="40" fill="{t['track']}"/>
    <rect class="on" x="0" y="0" width="160" height="80" rx="40" fill="{t['red']}"/>
    <g class="knob"><circle cx="40" cy="40" r="32" fill="{t['knob']}"/></g>
    <!-- spec annotations -->
    <line class="dash" x1="0" y1="-22" x2="160" y2="-22" stroke="{t['spec']}" stroke-width="1"/>
    <line x1="0" y1="-28" x2="0" y2="-16" stroke="{t['spec']}"/>
    <line x1="160" y1="-28" x2="160" y2="-16" stroke="{t['spec']}"/>
    <text x="80" y="-30" text-anchor="middle" class="mono spec">160</text>
    <line class="dash" x1="182" y1="0" x2="182" y2="80" stroke="{t['spec']}" stroke-width="1"/>
    <line x1="176" y1="0" x2="188" y2="0" stroke="{t['spec']}"/>
    <line x1="176" y1="80" x2="188" y2="80" stroke="{t['spec']}"/>
    <text x="194" y="44" class="mono spec">80</text>
    <text x="0" y="118" class="mono spec">stiffness 320 · damping 16</text>
    <text x="0" y="138" class="mono spec" opacity=".7">tuned by hand, until it feels right</text>
  </g>
</g>

<line x1="64" y1="360" x2="{w - 64}" y2="360" stroke="{t['grid']}" stroke-width="2"/>
<g class="reveal" style="animation-delay:1.1s">{''.join(strip)}</g>
</svg>'''


def header(t, num, title, note):
    w, h = 1200, 96
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<style>
  .r {{ opacity: 0; animation: up .8s cubic-bezier(.2,.8,.2,1) forwards; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateX(-10px); }} to {{ opacity: 1; transform: none; }} }}
  .ln {{ stroke-dasharray: 1100; stroke-dashoffset: 1100; animation: d 1.4s .2s cubic-bezier(.6,0,.2,1) forwards; }}
  @keyframes d {{ to {{ stroke-dashoffset: 0; }} }}
</style>
<rect width="{w}" height="{h}" fill="{t['bg']}" rx="10"/>
<g class="r">
  <text x="32" y="40" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{t['red']}">§ {num}</text>
  <text x="32" y="72" font-family="{SERIF}" font-size="32" fill="{t['ink']}" letter-spacing="-.5">{title}</text>
</g>
<text x="{w - 32}" y="72" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t['spec']}">{note}</text>
<line class="ln" x1="32" y1="86" x2="{w - 32}" y2="86" stroke="{t['grid']}" stroke-width="2"/>
</svg>'''


def footer(t):
    w, h = 1200, 120
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Lovely. Now go outside.">
<style>
  .knob {{ animation: k 5s infinite; }}
  @keyframes k {{
    0%,40% {{ transform: translateX(0); animation-timing-function: cubic-bezier(.3,1.7,.55,1); }}
    55%,100% {{ transform: translateX(28px); }}
  }}
  .on {{ animation: o 5s infinite; }}
  @keyframes o {{ 0%,42% {{ opacity: 0; }} 52%,100% {{ opacity: 1; }} }}
  .msg {{ animation: m 5s infinite; }}
  @keyframes m {{ 0%,50% {{ opacity: 0; }} 60%,100% {{ opacity: 1; }} }}
</style>
{grid(t, w, h)}
<g transform="translate(64,44)">
  <rect width="60" height="32" rx="16" fill="{t['track']}"/>
  <rect class="on" width="60" height="32" rx="16" fill="{t['red']}"/>
  <g class="knob"><circle cx="16" cy="16" r="12" fill="{t['knob']}"/></g>
</g>
<text x="148" y="67" font-family="{MONO}" font-size="14" fill="{t['ink2']}">Thanks for reading.</text>
<text class="msg" x="330" y="67" font-family="{SERIF}" font-style="italic" font-size="22" fill="{t['ink']}">Lovely. Now go outside.</text>
<text x="{w - 64}" y="67" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{t['ink3']}">© 2026 OVERMAN LABS</text>
</svg>'''


SECTIONS = {
    "experiments": ("01", "Experiments", "three habits · three hypotheses"),
    "research": ("02", "Research &amp; teaching", "agents · tests · transformers"),
    "writing": ("03", "Writing", "dulaj decodes · notes on sustainable systems"),
    "bench": ("04", "The bench", "tools I reach for"),
    "notes": ("05", "Lab notes", "what I've learned so far"),
    "activity": ("06", "Activity", "the snake eats my commits"),
}

for name, t in THEMES.items():
    (OUT / f"hero-{name}.svg").write_text(hero(t))
    (OUT / f"footer-{name}.svg").write_text(footer(t))
    for key, (num, title, note) in SECTIONS.items():
        (OUT / f"h-{key}-{name}.svg").write_text(header(t, num, title, note))
print("ok")
