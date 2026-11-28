"""Desktop SVGs for the profile README: section headings, Experience timeline, Education cards,
hobby pills. Edit the data below and run: python tools/build_svgs.py"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # repo root
FONT = "'Segoe UI', Inter, Roboto, 'Helvetica Neue', Arial, sans-serif"
def esc(s): return s.replace("&", "&amp;").replace("'", "&#39;")
RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;transform:none!important}}"

# ---------- headings ----------
H = [("about", "About", "01", "WHO I AM", "#38BDF8"), ("tech-stack", "Tech Stack", "02", "TOOLS I USE", "#818CF8"),
     ("what-i-build", "What I Build", "03", "AREAS & PROJECTS", "#A78BFA"), ("experience", "Experience", "04", "WHERE I HAVE WORKED", "#34D399"),
     ("education", "Education & Certification", "05", "LEARNING", "#FBBF24"), ("beyond-code", "Beyond Code", "06", "OFF THE KEYBOARD", "#F472B6")]
for slug, title, num, kicker, ac in H:
    # Canvas fits the content (no empty space), so on a phone the title only shrinks when it
    # is genuinely wider than the column. Generous per-char estimates so nothing clips.
    W, HT = int(max(len(title) * 30 * 0.6, 42 + len(kicker) * (11 * 0.68 + 3), 120)) + 12, 76
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HT}" viewBox="0 0 {W} {HT}" preserveAspectRatio="xMinYMid meet" role="img" aria-label="{esc(title)}">
<defs><linearGradient id="t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#38BDF8"/><stop offset=".5" stop-color="#6366F1"/><stop offset="1" stop-color="#A855F7"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ac}"/><stop offset="1" stop-color="{ac}" stop-opacity="0"/></linearGradient>
<linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="cb"><rect x="2" y="64" width="72" height="4" rx="2"/></clipPath></defs>
<style>.a{{opacity:0;animation:up .6s ease-out forwards}}.d1{{animation-delay:.1s}}.d2{{animation-delay:.2s}}
.bar{{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:grow .8s .35s ease-out forwards}}
.sh{{animation:sweep 3.2s 1.2s ease-in-out infinite}}
@keyframes up{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
@keyframes grow{{to{{transform:scaleX(1)}}}}@keyframes sweep{{0%{{transform:translateX(-30px)}}60%,100%{{transform:translateX(90px)}}}}{RM}</style>
<g class="a"><rect x="2" y="4" width="30" height="20" rx="10" fill="{ac}" fill-opacity=".14" stroke="{ac}" stroke-opacity=".6"/>
<text x="17" y="18.5" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="{ac}">{num}</text>
<text x="42" y="18.5" font-family="{FONT}" font-size="11" font-weight="700" letter-spacing="3" fill="#64748B">{esc(kicker)}</text></g>
<text class="a d1" x="0" y="54" font-family="{FONT}" font-size="30" font-weight="800" letter-spacing="-.5" fill="url(#t)">{esc(title)}</text>
<g class="a d2"><rect class="bar" x="2" y="64" width="72" height="4" rx="2" fill="url(#b)"/>
<g clip-path="url(#cb)"><rect class="sh" x="2" y="64" width="24" height="4" fill="url(#sh)" opacity=".7"/></g></g>
</svg>'''
    open(f"assets/h-{slug}.svg", "w", encoding="utf-8", newline="\n").write(svg)

# ---------- experience timeline ----------
ROLES = [("Team Lead / Software Developer", "5D Solutions", "Jan 2025 – Present", "#34D399", True,
          ["Lead and manage the development team: assign tasks, track daily progress, give technical guidance",
           "Provide technical guidance and support to resolve development challenges",
           "Run code reviews to enforce coding standards and best practices",
           "Plan task distribution by team members' skills and project priorities",
           "Coordinate with the team to resolve technical issues and ensure timely project delivery",
           "Oversee development, testing and deployment to keep code quality and project stability high"]),
         ("Software Developer", "Migastone App Development", "Jan 2020 – Dec 2024", "#38BDF8", False,
          ["Designed and built software solutions to solve pain points for various clients",
           "Fixed errors and modified existing code",
           "Built and maintained applications with Laravel, Zend, CodeIgniter, Vue 3, AngularJS and Bootstrap",
           "Worked on the Migasender and Migachat backends, payment integrations and queue jobs"]),
         ("Assistant Network Administrator & Lecturer", "GIMS University", "Oct 2017 – Dec 2019", "#A78BFA", False,
          ["Defined and implemented policies for IT equipment purchasing and usage",
           "Lecturer, Jan 2018 – Feb 2019"])]
W = 1000; CX = 24; X0 = 60; CW = W - X0 - 4; GAP = 22; y = 6; parts = []; nodes = []
for i, (role, co, date, ac, cur, bul) in enumerate(ROLES):
    h = 104 + len(bul) * 27
    dw = int(len(date) * 7.4 + 30)
    p = [f'<g transform="translate({X0},{y})"><g class="c" style="animation-delay:{i*0.15:.2f}s">',
         f'<defs><radialGradient id="g{i}" cx="0" cy="0" r="1"><stop offset="0" stop-color="{ac}" stop-opacity=".16"/><stop offset="1" stop-color="{ac}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{CW}" height="{h}" rx="18" fill="#0B1220" stroke="#1E293B"/><rect width="{CW}" height="{h}" rx="18" fill="url(#g{i})"/>',
         f'<rect x="0" y="28" width="3" height="40" rx="1.5" fill="{ac}"/>',
         f'<text x="28" y="44" font-family="{FONT}" font-size="20" font-weight="700" fill="#F1F5F9">{esc(role)}</text>',
         f'<text x="28" y="70" font-family="{FONT}" font-size="15" font-weight="600" fill="{ac}">{esc(co)}</text>',
         f'<rect x="{CW-28-dw}" y="24" width="{dw}" height="28" rx="14" fill="{ac}" fill-opacity=".12" stroke="{ac}" stroke-opacity=".5"/>',
         f'<text x="{CW-28-dw/2}" y="42.5" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="{ac}">{esc(date)}</text>']
    if cur:
        p.append(f'<circle cx="{CW-28-dw-16}" cy="38" r="5" fill="{ac}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    p.append(f'<line x1="28" y1="88" x2="{CW-28}" y2="88" stroke="#1E293B"/>')
    for j, b in enumerate(bul):
        by = 116 + j * 27
        p.append(f'<circle cx="34" cy="{by-5}" r="3" fill="{ac}"/><text x="48" y="{by}" font-family="{FONT}" font-size="15" fill="#94A3B8">{esc(b)}</text>')
    p.append('</g></g>')
    parts.append("".join(p))
    nodes.append((y + 38, ac, cur))
    y += h + GAP
H_ = y - GAP + 6
tl = [f'<rect x="{CX-1}" y="{nodes[0][0]}" width="2" height="{nodes[-1][0]-nodes[0][0]}" rx="1" fill="url(#tl)"/>']
for ny, ac, cur in nodes:
    tl.append(f'<circle cx="{CX}" cy="{ny}" r="13" fill="{ac}" fill-opacity=".14"/><circle cx="{CX}" cy="{ny}" r="6.5" fill="#0B1220" stroke="{ac}" stroke-width="3"/>')
    if cur:
        tl.append(f'<circle cx="{CX}" cy="{ny}" r="13" fill="none" stroke="{ac}" class="pulse"/>')
alt = "Experience. " + " ".join(f"{r} at {c}, {d}: " + "; ".join(b) + "." for r, c, d, _, _, b in ROLES)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H_}" viewBox="0 0 {W} {H_}" role="img" aria-label="{esc(alt)}">
<defs><linearGradient id="tl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34D399"/><stop offset=".5" stop-color="#38BDF8"/><stop offset="1" stop-color="#A78BFA"/></linearGradient></defs>
<style>.c{{opacity:0;animation:rise .7s ease-out forwards}}@keyframes rise{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pl 2s ease-out infinite}}@keyframes pl{{from{{opacity:.8;transform:scale(.6)}}to{{opacity:0;transform:scale(1.6)}}}}{RM}</style>
{"".join(tl)}
{"".join(parts)}
</svg>'''
open("assets/experience.svg", "w", encoding="utf-8", newline="\n").write(svg)

# ---------- education cards ----------
CAP = "M5 13.18v4L12 21l7-3.82v-4L12 17l-7-3.82zM12 3L1 9l11 6 9-4.91V17h2V9L12 3z"
BADGE = "M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"
ED = [("Master of Computer Science", ["PMAS-Arid Agriculture University,", "Rawalpindi"], "2015 – 2017", "#38BDF8", CAP),
      ("BSc Computer Science", ["University of Gujrat"], "2012 – 2014", "#818CF8", CAP),
      ("Huawei Certified", ["Network Associate (HCNA)"], "CERTIFICATION", "#FBBF24", BADGE)]
cw, ch = 310, 200; out = []
for i, (t, sub, pill, ac, ic) in enumerate(ED):
    x = i * (cw + 30) + 2
    pw = int(len(pill) * 7.6 + 28)
    s = [f'<g transform="translate({x},2)"><g class="c" style="animation-delay:{i*0.12:.2f}s">',
         f'<defs><radialGradient id="e{i}" cx=".5" cy="0" r=".9"><stop offset="0" stop-color="{ac}" stop-opacity=".22"/><stop offset="1" stop-color="{ac}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{cw}" height="{ch}" rx="18" fill="#0B1220" stroke="#1E293B"/><rect width="{cw}" height="{ch}" rx="18" fill="url(#e{i})"/>',
         f'<rect x="{cw/2-60}" y="0" width="120" height="3" rx="1.5" fill="{ac}"/>',
         f'<circle cx="{cw/2}" cy="44" r="22" fill="{ac}" fill-opacity=".14" stroke="{ac}" stroke-opacity=".55"/>',
         f'<g transform="translate({cw/2-12},32)"><path fill="{ac}" d="{ic}"/></g>',
         f'<text x="{cw/2}" y="94" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="700" fill="#F1F5F9">{esc(t)}</text>']
    for k, l in enumerate(sub):
        s.append(f'<text x="{cw/2}" y="{118+k*19}" text-anchor="middle" font-family="{FONT}" font-size="13.5" fill="#94A3B8">{esc(l)}</text>')
    s.append(f'<rect x="{cw/2-pw/2}" y="{ch-42}" width="{pw}" height="24" rx="12" fill="{ac}" fill-opacity=".12" stroke="{ac}" stroke-opacity=".5"/>')
    s.append(f'<text x="{cw/2}" y="{ch-25.5}" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" letter-spacing=".5" fill="{ac}">{esc(pill)}</text></g></g>')
    out.append("".join(s))
EW = 3 * cw + 60 + 4
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{EW}" height="{ch+4}" viewBox="0 0 {EW} {ch+4}" role="img" aria-label="Master of Computer Science, PMAS-Arid Agriculture University, Rawalpindi, 2015 to 2017. BSc Computer Science, University of Gujrat, 2012 to 2014. Huawei Certified Network Associate (HCNA).">
<style>.c{{opacity:0;animation:rise .7s ease-out forwards}}@keyframes rise{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}{RM}</style>
{"".join(out)}
</svg>'''
open("assets/education.svg", "w", encoding="utf-8", newline="\n").write(svg)

# ---------- hobbies ----------
RACKET = "M19.52 2.49c-2.34-2.34-6.62-1.87-9.55 1.06-1.6 1.6-2.52 3.87-2.54 5.46-.02 1.58.26 3.89-1.35 5.5l-4.24 4.24 1.42 1.42 4.24-4.24c1.61-1.61 3.920-1.33 5.5-1.35s3.86-.94 5.46-2.54c2.92-2.93 3.4-7.21 1.06-9.55zm-9.2 9.19c-1.53-1.53-1.05-4.61 1.06-6.72s5.18-2.59 6.72-1.06c1.53 1.530 1.05 4.61-1.06 6.72s-5.18 2.59-6.72 1.06zM18 17c.53 0 1.04.21 1.41.59.78.78.78 2.05 0 2.83-.37.37-.88.58-1.410.58s-1.04-.21-1.41-.59c-.78-.78-.78-2.05 0-2.830.37-.37.88-.58 1.41-.58m0-2c-2.21 0-4 1.79-4 4s1.79 4 4 4 4-1.79 4-4-1.79-4-4-4z"
HB = [("Badminton", "#F472B6"), ("Table Tennis", "#FBBF24")]
x = 2; out = []
for i, (t, ac) in enumerate(HB):
    w = int(len(t) * 8.6 + 74)
    out.append(f'<g transform="translate({x},2)"><g class="c" style="animation-delay:{i*0.12:.2f}s"><rect width="{w}" height="52" rx="26" fill="#0B1220" stroke="{ac}" stroke-opacity=".45"/>'
               f'<circle cx="27" cy="26" r="17" fill="{ac}" fill-opacity=".14"/><g transform="translate(17,16) scale(.833)"><path fill="{ac}" d="{RACKET}"/></g>'
               f'<text x="54" y="32" font-family="{FONT}" font-size="16" font-weight="600" fill="#F1F5F9">{t}</text></g></g>')
    x += w + 14
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{x}" height="56" viewBox="0 0 {x} 56" role="img" aria-label="Badminton and table tennis">
<style>.c{{opacity:0;animation:rise .7s ease-out forwards}}@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}{RM}</style>
{"".join(out)}</svg>'''
open("assets/hobbies.svg", "w", encoding="utf-8", newline="\n").write(svg)
print("ok", H_)
