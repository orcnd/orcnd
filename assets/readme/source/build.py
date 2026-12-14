#!/usr/bin/env python3
"""Build the profile README SVGs (field-kit theme). Run from the repo root:
python3 assets/readme/source/build.py
"""
import pathlib

OUT = pathlib.Path("assets/readme")
OUT.mkdir(parents=True, exist_ok=True)

BG, BAG, INK, ACC, TAN, MUT, BAG2 = "#efe9dc", "#34402f", "#1f241b", "#e0662a", "#c9b98f", "#6d6a5c", "#45533e"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

POCKETS = [("1", "DEPLOY"), ("2", "APPLIED AI"), ("3", "INTEGRATE"), ("4", "MEASURE")]


def hero():
    px, py = 742, 196  # pocket grid origin
    pockets = []
    for i, (n, lab) in enumerate(POCKETS):
        x = px + (i % 2) * 196
        y = py + (i // 2) * 86
        pockets.append(
            f'<rect x="{x}" y="{y}" width="180" height="72" rx="10" fill="{BAG2}" stroke="{TAN}" stroke-opacity=".35" stroke-dasharray="5 5"/>'
            f'<text x="{x+18}" y="{y+45}" font-family="{MONO}" font-size="22" font-weight="700" fill="{ACC}">{n}</text>'
            f'<text x="{x+44}" y="{y+45}" font-family="{MONO}" font-size="19" font-weight="600" fill="{BG}" letter-spacing="1">{lab}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img" aria-labelledby="t d">
<title id="t">Orçun Candan, forward deployed engineer</title>
<desc id="d">A field bag with four pockets: deploy, applied AI, integrate, measure. Each pocket is a section of this profile.</desc>
<style>
.lk{{animation:lk 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes lk{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.tg{{animation:tg 5s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 0}}
@keyframes tg{{0%,100%{{transform:rotate(-4deg)}}50%{{transform:rotate(4deg)}}}}
@media (prefers-reduced-motion:reduce){{.lk,.tg{{animation:none}}}}
</style>
<rect width="1200" height="420" rx="24" fill="{BG}"/>
<text x="64" y="112" font-family="{MONO}" font-size="20" font-weight="700" fill="{ACC}" letter-spacing="3">FORWARD DEPLOYED ENGINEER</text>
<text x="64" y="186" font-family="{SANS}" font-size="62" font-weight="800" fill="{INK}" letter-spacing="-1">Orçun Candan</text>
<text x="64" y="244" font-family="{SANS}" font-size="27" fill="{INK}">I go into the system a team already runs,</text>
<text x="64" y="280" font-family="{SANS}" font-size="27" fill="{INK}">build the AI part, and prove it works live.</text>
<text x="64" y="344" font-family="{MONO}" font-size="20" fill="{MUT}">15+ years in web engineering · Dubai</text>
<!-- items sticking out of the bag -->
<rect x="770" y="104" width="150" height="70" rx="6" fill="{TAN}"/>
<rect x="782" y="116" width="126" height="46" rx="3" fill="{INK}"/>
<path d="M794 132h40M794 146h70" stroke="{ACC}" stroke-width="5" stroke-linecap="round"/>
<rect x="1010" y="96" width="22" height="84" rx="3" fill="{ACC}" transform="rotate(12 1021 138)"/>
<path d="M1008 112h10M1006 126h7M1004 140h10M1002 154h7" stroke="{INK}" stroke-width="3" transform="rotate(12 1021 138)"/>
<!-- bag -->
<path d="M846 150v-38a14 14 0 0 1 14-14h120a14 14 0 0 1 14 14v38" fill="none" stroke="{BAG}" stroke-width="14" stroke-linecap="round"/>
<rect x="720" y="150" width="440" height="230" rx="26" fill="{BAG}"/>
<rect x="720" y="150" width="440" height="30" rx="14" fill="{BAG2}"/>
<rect x="926" y="166" width="28" height="22" rx="5" fill="{TAN}"/>
<circle class="lk" cx="940" cy="177" r="5" fill="{ACC}"/>
{''.join(pockets)}
<!-- luggage tag -->
<g class="tg"><path d="M1150 166v34" stroke="{TAN}" stroke-width="3"/>
<rect x="1124" y="198" width="52" height="70" rx="8" fill="{BG}" stroke="{TAN}" stroke-width="3"/>
<circle cx="1150" cy="210" r="4" fill="{TAN}"/>
<path d="M1136 240l9 9l17-19" fill="none" stroke="{ACC}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>'''


ICONS = {
    # into a box, with a check: ship into a live system
    "1": f'<rect x="1040" y="44" width="92" height="66" rx="10" fill="none" stroke="{BAG}" stroke-width="6"/><path d="M990 77h58m-16-16l16 16l-16 16" fill="none" stroke="{ACC}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M1068 78l10 10l22-22" fill="none" stroke="{BAG}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
    # small network: applied AI
    "2": f'<g stroke="{BAG}" stroke-width="5"><path d="M1000 50l60 27M1000 104l60-27M1060 77l64-30M1060 77l64 30"/></g><g fill="{BG}" stroke="{BAG}" stroke-width="5"><circle cx="1000" cy="50" r="11"/><circle cx="1000" cy="104" r="11"/><circle cx="1124" cy="47" r="11"/><circle cx="1124" cy="107" r="11"/></g><circle cx="1060" cy="77" r="15" fill="{ACC}"/>',
    # plug into a socket: integrate
    "3": f'<rect x="1066" y="40" width="70" height="74" rx="12" fill="none" stroke="{BAG}" stroke-width="6"/><path d="M1090 66v22M1112 66v22" stroke="{BAG}" stroke-width="6" stroke-linecap="round"/><path d="M984 77h34" stroke="{BAG}" stroke-width="6" stroke-linecap="round"/><rect x="1016" y="58" width="36" height="38" rx="6" fill="{ACC}"/><path d="M1052 68h16M1052 86h16" stroke="{ACC}" stroke-width="6" stroke-linecap="round"/>',
    # bars and a ruler: measure
    "4": f'<path d="M992 116h144" stroke="{BAG}" stroke-width="5" stroke-linecap="round"/><rect x="1004" y="74" width="22" height="38" rx="4" fill="{TAN}"/><rect x="1040" y="52" width="22" height="60" rx="4" fill="{BAG}"/><rect x="1076" y="88" width="22" height="24" rx="4" fill="{TAN}"/><rect x="1112" y="38" width="22" height="74" rx="4" fill="{ACC}"/>',
}


def section(n, title, line):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 150" width="1200" height="150" role="img" aria-labelledby="t">
<title id="t">Pocket {n}: {title}</title>
<rect width="1200" height="150" rx="20" fill="{BG}"/>
<rect x="28" y="28" width="94" height="94" rx="18" fill="{BAG}"/>
<text x="75" y="98" text-anchor="middle" font-family="{MONO}" font-size="54" font-weight="800" fill="{ACC}">{n}</text>
<text x="152" y="72" font-family="{SANS}" font-size="40" font-weight="800" fill="{INK}">{title}</text>
<text x="152" y="110" font-family="{SANS}" font-size="22" fill="{MUT}">{line}</text>
{ICONS[n]}
</svg>'''


SKILLS = [("issue-workspace", 100, 33), ("orc-stack", 100, 42), ("evidence-gate", 100, 45), ("ui-craft-gate", 100, 47),
          ("raster-to-svg", 100, 50), ("page-logic-verifier", 100, 73), ("acceptance-engine", 92, 69),
          ("post-deploy-verify", 100, 77), ("long-run-playbook", 100, 78), ("i18n-completeness", 100, 83),
          ("wporg-plugin-release", 100, 85), ("slop-check", 92, 83), ("manimgx-scenes", 100, 92),
          ("multi-agent-routing", 100, 93)]


def chart():
    top, rh = 150, 40
    h = top + rh * len(SKILLS) + 40
    x0, bw = 330, 700
    rows = []
    for i, (n, w, o) in enumerate(SKILLS):
        y = top + i * rh
        d = 0.1 + i * 0.05
        rows.append(
            f'<text x="56" y="{y+21}" font-family="{MONO}" font-size="19" fill="{INK}">{n}</text>'
            f'<rect x="{x0}" y="{y+4}" width="{bw}" height="22" rx="11" fill="{TAN}" fill-opacity=".25"/>'
            f'<rect class="b" style="animation-delay:{d:.2f}s" x="{x0}" y="{y+4}" width="{bw*w/100:.0f}" height="22" rx="11" fill="{ACC}"/>'
            f'<rect class="b" style="animation-delay:{d+.08:.2f}s" x="{x0}" y="{y+11}" width="{bw*o/100:.0f}" height="8" rx="4" fill="{BAG}"/>'
            f'<text x="{x0+bw+20}" y="{y+21}" font-family="{MONO}" font-size="19" font-weight="700" fill="{INK}">+{w-o}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {h}" width="1200" height="{h}" role="img" aria-labelledby="t d">
<title id="t">Claude skills: Sonnet with the skill and without</title>
<desc id="d">Pass rate of graded checks for 14 skills. Average 99 percent with the skill, 68 percent without.</desc>
<style>.b{{transform-box:fill-box;transform-origin:left center;animation:g 1.1s cubic-bezier(.2,.7,.2,1) both}}@keyframes g{{from{{transform:scaleX(0)}}}}@media (prefers-reduced-motion:reduce){{.b{{animation:none}}}}</style>
<rect width="1200" height="{h}" rx="24" fill="{BG}"/>
<text x="56" y="70" font-family="{SANS}" font-size="32" font-weight="800" fill="{INK}">Same task, same model: with the skill and without</text>
<text x="56" y="106" font-family="{SANS}" font-size="20" fill="{MUT}">Claude Sonnet · pass rate of graded checks · average 99% with, 68% without</text>
<rect x="740" y="124" width="18" height="12" rx="6" fill="{ACC}"/><text x="766" y="135" font-family="{SANS}" font-size="18" fill="{INK}">with skill</text>
<rect x="870" y="126" width="18" height="8" rx="4" fill="{BAG}"/><text x="896" y="135" font-family="{SANS}" font-size="18" fill="{INK}">without</text>
<text x="{x0+bw+20}" y="135" font-family="{SANS}" font-size="18" fill="{MUT}">gain</text>
{''.join(rows)}
</svg>'''


(OUT / "hero.svg").write_text(hero())
(OUT / "skills-results.svg").write_text(chart())
for n, title, line in [
    ("1", "Ship into a live system", "Work in someone else's codebase, deploy, and check it on the real site."),
    ("2", "Applied AI, end to end", "From data and model to a tool someone uses, with checks on the output."),
    ("3", "Inside other people's platforms", "Plugins and apps that run in systems I did not build."),
    ("4", "Measure before claiming", "Benchmarks and test runs, with the raw numbers kept."),
]:
    (OUT / f"pocket-{n}.svg").write_text(section(n, title, line))
print("ok")
