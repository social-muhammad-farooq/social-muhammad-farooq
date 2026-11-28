"""Mobile (<= 600px) variants of the wide README SVGs. Narrow 400px canvas, one column, larger
type, so text stays readable when GitHub fits the image into a ~330px phone column.
Content is copied from the desktop SVGs / README — keep both in sync.
Run after tools/build_svgs.py: python tools/build_mobile_svgs.py"""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(D, "..", "assets")
FONT = "'Segoe UI', Inter, Roboto, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;transform:none!important}}"
RISE = ".c{opacity:0;animation:rise .7s ease-out forwards}@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
W = 400


def esc(s): return s.replace("&", "&amp;").replace("'", "&#39;")


def wrap(text, size, maxw, k=0.52):
    """Greedy word wrap using an average glyph width of k*size (conservative)."""
    lines, cur = [], ""
    for w in text.split(" "):
        t = (cur + " " + w).strip()
        if len(t) * size * k <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def T(x, y, s, size, fill, weight=400, font=FONT, anchor=None, extra=""):
    a = f' text-anchor="{anchor}"' if anchor else ""
    return f'<text x="{x}" y="{y}"{a} font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}"{extra}>{esc(s)}</text>'


def save(name, h, body, label, style=RISE, defs=""):
    # Intrinsic size 1.2x the 400 canvas: shrinks to fit phones, never grows past 480px on tablets.
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*1.2:g}" height="{h*1.2:g}" viewBox="0 0 {W} {h}" role="img" aria-label="{esc(label)}">\n'
           f'<defs>{defs}</defs>\n<style>{style}{RM}</style>\n{body}\n</svg>')
    open(os.path.join(A, name), "w", encoding="utf-8", newline="\n").write(svg)


def card(w, h, ac, gid):
    return (f'<defs><radialGradient id="{gid}" cx="0" cy="0" r="1"><stop offset="0" stop-color="{ac}" stop-opacity=".18"/>'
            f'<stop offset="1" stop-color="{ac}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="#0B1220" stroke="#1E293B"/>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="url(#{gid})"/>')


def pill(x, y, text, ac, size=12, font=FONT, weight=700, h=24):
    pw = int(len(text) * size * (0.62 if font == MONO else 0.6) + 22)
    return (f'<rect x="{x}" y="{y}" width="{pw}" height="{h}" rx="{h/2}" fill="{ac}" fill-opacity=".12" stroke="{ac}" stroke-opacity=".5"/>'
            + T(x + pw / 2, y + h / 2 + size * 0.36, text, size, ac, weight, font, "middle")), pw


# ================= hero =================
hero = open(os.path.join(A, "hero.svg"), encoding="utf-8").read()
i = hero.find('<g transform="translate(0,276)">')
j = hero.rfind('\n</g>\n<rect x="0.5"')
marquee = hero[i:j].replace('translate(0,276)', 'translate(0,448)').replace('translate(30,0)', 'translate(0,0)')
HH = 500
ROLES = ["Senior Laravel / PHP Engineer", "SaaS & REST API Architecture", "Payments · Billing · Subscriptions", "WhatsApp Cloud API & AI Automation"]
TERM = [("$ php artisan queue:work", "#94a3b8"), ("✓ 5 payment gateways connected", "#86efac"), ("✓ webhooks delivered", "#86efac"), ("✓ release verified", "#86efac")]
defs = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset="0.55" stop-color="#101b3b"/><stop offset="1" stop-color="#0b1220"/></linearGradient>'
        '<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#38bdf8"/><stop offset="0.5" stop-color="#6366f1"/><stop offset="1" stop-color="#a855f7"/></linearGradient>'
        '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>'
        '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#94a3b8" fill-opacity="0.16"/></pattern>'
        '<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000"/><stop offset="0.1" stop-color="#fff"/><stop offset="0.9" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
        f'<mask id="mk"><rect x="0" y="0" width="{W}" height="34" fill="url(#fade)"/></mask>'
        f'<clipPath id="rc"><rect width="{W}" height="{HH}" rx="22"/></clipPath>')
style = (".name{opacity:0;animation:rise 1s ease-out .1s forwards}.sub{opacity:0;animation:rise 1s ease-out .6s forwards}"
         ".pill{opacity:0;animation:rise 1s ease-out 0s forwards}.role{opacity:0;animation:cycle 12s infinite}.ln{opacity:0;animation:line 10s infinite}"
         "@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}"
         "@keyframes cycle{0%{opacity:0;transform:translateY(10px)}4%{opacity:1;transform:translateY(0)}22%{opacity:1;transform:translateY(0)}26%{opacity:0;transform:translateY(-8px)}100%{opacity:0}}"
         "@keyframes line{0%{opacity:0}4%{opacity:1}88%{opacity:1}96%{opacity:0}100%{opacity:0}}")
b = [f'<g clip-path="url(#rc)"><rect width="{W}" height="{HH}" fill="url(#bg)"/><rect width="{W}" height="{HH}" fill="url(#dots)"/>',
     '<circle cx="90" cy="90" r="110" fill="#2563eb" fill-opacity="0.38" filter="url(#blur)"><animate attributeName="cx" values="90;200;90" dur="14s" repeatCount="indefinite"/></circle>',
     '<circle cx="330" cy="380" r="120" fill="#7c3aed" fill-opacity="0.32" filter="url(#blur)"><animate attributeName="cy" values="380;300;380" dur="16s" repeatCount="indefinite"/></circle>',
     '<g class="pill"><rect x="24" y="26" width="250" height="30" rx="15" fill="#22c55e" fill-opacity="0.12" stroke="#22c55e" stroke-opacity="0.45"/>'
     '<circle cx="42" cy="41" r="5" fill="#22c55e"><animate attributeName="r" values="4;6.5;4" dur="2s" repeatCount="indefinite"/></circle>'
     + T(56, 45.5, "OPEN TO REMOTE · FREELANCE", 12, "#86efac", 600, extra=' letter-spacing="1"') + '</g>',
     '<g class="name">' + T(22, 116, "Muhammad", 48, "#f8fafc", 800) + T(22, 170, "Farooq", 48, "url(#ac)", 800) + '</g>',
     '<rect x="24" y="186" height="4" rx="2" fill="url(#ac)" width="0"><animate attributeName="width" from="0" to="120" dur="1.2s" begin="0.5s" fill="freeze"/></rect>']
for k, r in enumerate(ROLES):
    b.append(T(24, 226, r, 18, "#e2e8f0", 500).replace("<text ", f'<text class="role" style="animation-delay:{k*3}s" ', 1))
b.append('<g class="sub">' + T(24, 258, "6+ years · Team Lead at 5D Solutions", 14, "#94a3b8") + T(24, 278, "Rawalpindi, Pakistan", 14, "#94a3b8") + '</g>')
b.append('<rect x="24" y="300" width="352" height="128" rx="14" fill="#0a1020" stroke="#1e293b"/>'
         '<circle cx="44" cy="319" r="5" fill="#ef4444"/><circle cx="61" cy="319" r="5" fill="#f59e0b"/><circle cx="78" cy="319" r="5" fill="#22c55e"/>')
for k, (t, c) in enumerate(TERM):
    b.append(T(44, 349 + k * 22, t, 13.5, c, font=MONO).replace("<text ", f'<text class="ln" style="animation-delay:{k*0.9:.1f}s" ', 1))
b.append(marquee)
b.append(f'</g><rect x="0.5" y="0.5" width="{W-1}" height="{HH-1}" rx="22" fill="none" stroke="#1e293b"/>')
save("hero-m.svg", HH, "".join(b), "Muhammad Farooq, Senior Laravel and PHP Engineer", style, defs)

# ================= status =================
PIN = "M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"
CHECK = "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"
BRIEF = "M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-6 0h-4V4h4v2z"
ST = [("CURRENTLY", "Team Lead at 5D Solutions", "#3B82F6", BRIEF), ("BASED IN", "Rawalpindi, Pakistan", "#3B82F6", PIN),
      ("OPEN TO", "Remote · Freelance · Contract-to-hire", "#22C55E", CHECK)]
b, y = [], 0
for k, (lab, val, ac, ic) in enumerate(ST):
    b.append(f'<g class="c" style="animation-delay:{k*0.15:.2f}s"><g transform="translate(0,{y})">'
             f'<rect x=".5" y=".5" width="{W-1}" height="59" rx="14" fill="#0B1220" stroke="#1E293B"/>'
             f'<rect x="0" y="16" width="3" height="28" rx="1.5" fill="{ac}"/>'
             f'<circle cx="38" cy="30" r="17" fill="{ac}" fill-opacity=".16"/><g transform="translate(28,20) scale(.833)"><path fill="{ac}" d="{ic}"/></g>'
             + T(68, 25, lab, 11, "#94A3B8", 700, extra=' letter-spacing="1.5"') + T(68, 45, val, 16, "#F1F5F9", 600) + '</g></g>')
    y += 70
save("status-m.svg", y - 10, "".join(b), "Currently Team Lead at 5D Solutions. Based in Rawalpindi, Pakistan. Open to remote, freelance and contract-to-hire.")

# ================= cards (focus areas + selected work) =================
FOCUS = [("SaaS & APIs", ["Laravel REST APIs, queues and jobs,", "scheduled tasks, MySQL and Redis"], "#38bdf8", "M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.690 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96z"),
         ("Payments & Billing", ["Stripe, PayPal, Chargebee, NMI, Pagadito", "recurring billing, failure handling"], "#818cf8", "M20 4H4c-1.11 0-1.99.89-1.99 2L2 18c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V6c0-1.11-.89-2-2-2zm0 14H4v-6h16v6zm0-10H4V6h16v2z"),
         ("WhatsApp & AI", ["Meta Cloud API, broadcasts, webhooks,", "OpenAI messaging workflows"], "#a78bfa", "M20 2H4c-1.1 0-1.99.9-1.99 2L2 22l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zM6 9h12v2H6V9zm8 5H6v-2h8v2zm4-6H6V6h12v2z"),
         ("Automation", ["n8n, Make.com, Zapier, GoHighLevel:", "CRM and lead-to-invoice flows"], "#34d399", "M11 21h-1l1-7H7.5c-.58 0-.57-.32-.38-.66.19-.34.05-.08.07-.12C8.48 10.94 10.42 7.54 13 3h1l-1 7h3.5c.49 0 .56.33.47.51l-.07.15C12.96 17.55 11 21 11 21z"),
         ("Auth & Email", ["Authentication, role-based access", "control, custom SMTP email systems"], "#fbbf24", "M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z"),
         ("Leadership", ["Daily progress tracking, task distribution,", "code review, release verification"], "#f472b6", "M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.170-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z")]
WORK = [("01", "Migasender", "Multi-platform WhatsApp messaging SaaS: REST APIs, broadcasts, webhooks", ["Laravel", "Meta Cloud API", "MySQL", "Redis"], "#38bdf8"),
        ("02", "Migachat", "AI customer communication platform with messaging workflows", ["Laravel", "OpenAI", "Webhooks"], "#818cf8"),
        ("03", "Billing Platform", "Subscriptions and invoices across five gateways, recurring billing", ["Stripe", "PayPal", "Chargebee", "NMI", "Pagadito"], "#a78bfa"),
        ("04", "Project Inbox", "Automated email inbox provisioning, queued orders, safe cancellation", ["Laravel", "Queues", "Chargebee"], "#34d399"),
        ("05", "Workflow Automation", "CRM and lead-to-invoice automations", ["n8n", "Make.com", "Zapier", "GoHighLevel"], "#fbbf24")]
b = [T(2, 14, "FOCUS AREAS", 12, "#64748b", 700, extra=' letter-spacing="3"')]
y, n = 30, 0
for k, (t, lines, ac, ic) in enumerate(FOCUS):
    h = 96
    b.append(f'<g class="c" style="animation-delay:{n*0.06:.2f}s"><g transform="translate(0,{y})">' + card(W, h, ac, f"f{k}")
             + f'<rect x="0" y="22" width="3" height="52" rx="1.5" fill="{ac}"/>'
             + f'<circle cx="44" cy="48" r="22" fill="{ac}" fill-opacity=".14" stroke="{ac}" stroke-opacity=".55"/><g transform="translate(32,36)"><path fill="{ac}" d="{ic}"/></g>'
             + T(80, 36, t, 17, "#f1f5f9", 700) + T(80, 60, lines[0], 13.5, "#94a3b8") + T(80, 79, lines[1], 13.5, "#94a3b8") + '</g></g>')
    y += h + 10; n += 1
y += 22
b.append(T(2, y, "SELECTED WORK", 12, "#64748b", 700, extra=' letter-spacing="3"') + T(W - 2, y, "Production codebases are private", 12, "#64748b", anchor="end"))
y += 16
for k, (num, t, desc, tags, ac) in enumerate(WORK):
    dl = wrap(desc, 13.5, W - 64 - 18)
    ty = 56 + (len(dl) - 1) * 19 + 16  # top of first tag row
    rows, cx, cy, parts = 1, 64, ty, []
    for tg in tags:
        pw = int(len(tg) * 12.5 * 0.62 + 22)
        if cx + pw > W - 16:
            cx = 64; cy += 32; rows += 1
        p, _ = pill(cx, cy, tg, ac, 12.5, MONO, 400, 26)
        parts.append(p); cx += pw + 8
    h = cy + 26 + 18
    b.append(f'<g class="c" style="animation-delay:{n*0.06:.2f}s"><g transform="translate(0,{y})">'
             f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="14" fill="#0b1220" stroke="#1e293b"/>'
             + T(18, 40, num, 24, "none", 700, MONO, extra=f' stroke="{ac}" stroke-width="1" stroke-opacity="0.85"')
             + T(64, 34, t, 18, "#f8fafc", 700) + "".join(T(64, 56 + q * 19, l, 13.5, "#94a3b8") for q, l in enumerate(dl))
             + "".join(parts) + '</g></g>')
    y += h + 10; n += 1
h = 104
b.append(f'<g class="c" style="animation-delay:{n*0.06:.2f}s"><g transform="translate(0,{y})">'
         f'<rect x="1" y="1" width="{W-2}" height="{h-2}" rx="14" fill="#0b1220" stroke="#3b82f6" stroke-opacity="0.75" stroke-width="1.5" stroke-dasharray="7 7"><animate attributeName="stroke-dashoffset" from="0" to="-28" dur="2s" repeatCount="indefinite"/></rect>'
         + T(24, 38, "Want to see more?", 18, "#f8fafc", 700) + T(24, 62, "Explore the full portfolio", 18, "#f8fafc", 700)
         + T(24, 86, "muhammad-farooq.vercel.app", 13, "#93c5fd", font=MONO)
         + f'<circle cx="{W-44}" cy="{h/2}" r="21" fill="#2563eb"/><g transform="translate({W-44},{h/2})"><animateTransform attributeName="transform" type="translate" values="{W-44} {h/2};{W-40} {h/2};{W-44} {h/2}" dur="1.4s" repeatCount="indefinite"/><path d="M-7 0h14M2 -6l6 6l-6 6" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></g></g></g>')
y += h + 2
save("cards-m.svg", y, "".join(b), "Focus areas and selected work")

# ================= experience =================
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
X0, CW = 34, W - 34
b, nodes, y = [], [], 4
for k, (role, co, date, ac, cur, bul) in enumerate(ROLES):
    tl = wrap(role, 17, CW - 36, 0.56)
    yy = 34
    inner = [T(18, yy + q * 22, l, 17, "#F1F5F9", 700) for q, l in enumerate(tl)]
    yy += (len(tl) - 1) * 22 + 24
    inner.append(T(18, yy, co, 14, ac, 600))
    yy += 14
    p, pw = pill(18, yy, date, ac, 12, FONT, 700, 24)
    inner.append(p)
    if cur:
        inner.append(f'<circle cx="{18+pw+14}" cy="{yy+12}" r="4.5" fill="{ac}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    yy += 24 + 16
    inner.append(f'<line x1="18" y1="{yy}" x2="{CW-18}" y2="{yy}" stroke="#1E293B"/>')
    yy += 8
    for bt in bul:
        bl = wrap(bt, 14, CW - 36 - 14, 0.49)
        yy += 22
        inner.append(f'<circle cx="24" cy="{yy-5}" r="3" fill="{ac}"/>')
        for q, l in enumerate(bl):
            inner.append(T(36, yy + q * 20, l, 14, "#94A3B8"))
        yy += (len(bl) - 1) * 20 + 4
    h = yy + 18
    b.append(f'<g class="c" style="animation-delay:{k*0.15:.2f}s"><g transform="translate({X0},{y})">' + card(CW, h, ac, f"x{k}")
             + f'<rect x="0" y="20" width="3" height="32" rx="1.5" fill="{ac}"/>' + "".join(inner) + '</g></g>')
    nodes.append((y + 30, ac, cur))
    y += h + 16
HX = y - 16 + 4
tl = [f'<rect x="13" y="{nodes[0][0]}" width="2" height="{nodes[-1][0]-nodes[0][0]}" rx="1" fill="url(#tl)"/>']
for ny, ac, cur in nodes:
    tl.append(f'<circle cx="14" cy="{ny}" r="12" fill="{ac}" fill-opacity=".14"/><circle cx="14" cy="{ny}" r="6" fill="#0B1220" stroke="{ac}" stroke-width="3"/>')
    if cur:
        tl.append(f'<circle cx="14" cy="{ny}" r="12" fill="none" stroke="{ac}" class="pulse"/>')
alt = "Experience. " + " ".join(f"{r} at {c}, {d}: " + "; ".join(bb) + "." for r, c, d, _, _, bb in ROLES)
save("experience-m.svg", HX, "".join(tl) + "".join(b), alt,
     RISE + ".pulse{transform-box:fill-box;transform-origin:center;animation:pl 2s ease-out infinite}@keyframes pl{from{opacity:.8;transform:scale(.6)}to{opacity:0;transform:scale(1.6)}}",
     '<linearGradient id="tl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34D399"/><stop offset=".5" stop-color="#38BDF8"/><stop offset="1" stop-color="#A78BFA"/></linearGradient>')

# ================= education =================
CAP = "M5 13.18v4L12 21l7-3.82v-4L12 17l-7-3.82zM12 3L1 9l11 6 9-4.91V17h2V9L12 3z"
BADGE = "M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.160-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"
ED = [("Master of Computer Science", "PMAS-Arid Agriculture University, Rawalpindi", "2015 – 2017", "#38BDF8", CAP),
      ("BSc Computer Science", "University of Gujrat", "2012 – 2014", "#818CF8", CAP),
      ("Huawei Certified Network Associate", "HCNA", "CERTIFICATION", "#FBBF24", BADGE)]
b, y = [], 0
for k, (t, sub, pl, ac, ic) in enumerate(ED):
    tl = wrap(t, 17.5, W - 80 - 14, 0.54)
    sl = wrap(sub, 14.5, W - 80 - 14, 0.49)
    yy = 34
    inner = [T(80, yy + q * 22, l, 17.5, "#F1F5F9", 700) for q, l in enumerate(tl)]
    yy += (len(tl) - 1) * 22
    for q, l in enumerate(sl):
        yy += 20
        inner.append(T(80, yy, l, 14.5, "#94A3B8"))
    yy += 12
    p, _ = pill(80, yy, pl, ac, 12.5, FONT, 700, 24)
    inner.append(p)
    h = yy + 24 + 18
    b.append(f'<g class="c" style="animation-delay:{k*0.12:.2f}s"><g transform="translate(0,{y})">' + card(W, h, ac, f"e{k}")
             + f'<rect x="0" y="20" width="3" height="{h-40}" rx="1.5" fill="{ac}"/>'
             + f'<circle cx="42" cy="{h/2}" r="22" fill="{ac}" fill-opacity=".14" stroke="{ac}" stroke-opacity=".55"/><g transform="translate(30,{h/2-12})"><path fill="{ac}" d="{ic}"/></g>'
             + "".join(inner) + '</g></g>')
    y += h + 12
save("education-m.svg", y - 12, "".join(b), "Master of Computer Science, PMAS-Arid Agriculture University, Rawalpindi, 2015 to 2017. BSc Computer Science, University of Gujrat, 2012 to 2014. Huawei Certified Network Associate (HCNA).")

# ================= footer =================
f = open(os.path.join(A, "footer.svg"), encoding="utf-8").read()
waves = re.findall(r"<g><animateTransform.*?</g>", f, flags=re.S)
FH = 190
defs = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset="0.5" stop-color="#13214a"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient>'
        '<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#38bdf8"/><stop offset="0.5" stop-color="#6366f1"/><stop offset="1" stop-color="#a855f7"/></linearGradient>'
        f'<clipPath id="rc"><rect width="{W}" height="{FH}" rx="20"/></clipPath>')
style = ".t{opacity:0;animation:rise .9s ease-out .2s forwards}.s{opacity:0;animation:rise .9s ease-out .6s forwards}@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}"
body = (f'<g clip-path="url(#rc)"><rect width="{W}" height="{FH}" fill="url(#bg)"/><g transform="translate(0,{FH-150})">' + "".join(waves) + '</g>'
        + '<g class="t">' + T(W / 2, 52, "Let's build something", 26, "#f8fafc", 800, anchor="middle") + T(W / 2, 84, "reliable together.", 26, "#f8fafc", 800, anchor="middle") + '</g>'
        + '<g class="s">' + T(W / 2, 112, "Open to remote roles · freelance", 13.5, "#93c5fd", anchor="middle", extra=' letter-spacing="1"')
        + T(W / 2, 131, "contract-to-hire", 13.5, "#93c5fd", anchor="middle", extra=' letter-spacing="1"') + '</g></g>'
        + f'<rect x="0.5" y="0.5" width="{W-1}" height="{FH-1}" rx="20" fill="none" stroke="#1e293b"/>')
save("footer-m.svg", FH, body, "Let's build something reliable together", style, defs)
GRAD = '<linearGradient id="t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#38BDF8"/><stop offset=".5" stop-color="#6366F1"/><stop offset="1" stop-color="#A855F7"/></linearGradient><linearGradient id="b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FBBF24"/><stop offset="1" stop-color="#FBBF24" stop-opacity="0"/></linearGradient>'
HW = 260
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{HW}" height="112" viewBox="0 0 {HW} 112" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Education &amp; Certification">'
       f'<defs>{GRAD}</defs><style>.a{{opacity:0;animation:up .6s ease-out forwards}}.d1{{animation-delay:.1s}}.d2{{animation-delay:.2s}}@keyframes up{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}{RM}</style>'
       '<g class="a"><rect x="2" y="4" width="30" height="20" rx="10" fill="#FBBF24" fill-opacity=".14" stroke="#FBBF24" stroke-opacity=".6"/>'
       + T(17, 18.5, "05", 11, "#FBBF24", 700, anchor="middle") + T(42, 18.5, "LEARNING", 11, "#64748B", 700, extra=' letter-spacing="3"') + '</g>'
       + '<g class="a d1">' + T(0, 54, "Education &", 30, "url(#t)", 800, extra=' letter-spacing="-.5"') + T(0, 90, "Certification", 30, "url(#t)", 800, extra=' letter-spacing="-.5"') + '</g>'
       + '<g class="a d2"><rect x="2" y="100" width="72" height="4" rx="2" fill="url(#b)"/></g></svg>')
open(os.path.join(A, "h-education-m.svg"), "w", encoding="utf-8", newline="\n").write(svg)
print("mobile assets ok")
