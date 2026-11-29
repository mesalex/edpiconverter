#!/usr/bin/env python3
"""
Static SEO/AEO Page Generator for edpiconverter.com.
Generates 7 dedicated game & guide pages + sitemap.xml + robots.txt + llms.txt.
"""
import os
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.join(BASE_DIR, "site")
DOMAIN = "https://edpiconverter.com"

PAGES = [
    {
        "path": "/valorant-edpi-calculator/",
        "title": "Valorant eDPI Calculator & Pro Benchmarks (2026)",
        "desc": "Calculate your Valorant eDPI (DPI × Sensitivity), check cm/360° (13,063 / eDPI), and compare against 668+ Valorant pros (median 231 eDPI).",
        "h1": "Valorant eDPI Calculator & Pro Benchmarks",
        "sub": "Formula: eDPI = Mouse DPI × Valorant Sensitivity | cm/360° = 13,063 ÷ eDPI",
        "deep": "/?from=valorant&to=cs2&dpi=800&sens=0.35",
        "cta": "Open Valorant eDPI Converter (800 DPI / 0.35)",
        "body": """
        <article class="card">
          <h2>2026 Valorant Pro eDPI Benchmarks</h2>
          <ul>
            <li><strong>Pro Median eDPI:</strong> ~231 eDPI (~57 cm/360° across 668 tracked pros).</li>
            <li><strong>Most Common DPI:</strong> 90% of Valorant pros use 400 or 800 DPI (almost none above 1600).</li>
            <li><strong>Sweet-Spot Starter Range:</strong> 240 – 320 eDPI (0.30 – 0.40 at 800 DPI).</li>
            <li><strong>Equivalent Examples:</strong> 400 DPI × 0.70 = 800 DPI × 0.35 = 1600 DPI × 0.175 = <strong>280 eDPI</strong>.</li>
          </ul>
        </article>"""
    },
    {
        "path": "/cs2-edpi-calculator/",
        "title": "CS2 eDPI Calculator & Pro Sensitivity Range",
        "desc": "Free CS2 eDPI calculator and cm/360° converter. Compare your Counter-Strike 2 eDPI against the 680–1,100 pro range.",
        "h1": "Counter-Strike 2 (CS2) eDPI Calculator",
        "sub": "Yaw: 0.022°/count | Typical CS2 Pro Range: 680 – 1,100 eDPI",
        "deep": "/?from=cs2&to=valorant&dpi=800&sens=1.1",
        "cta": "Open CS2 eDPI Converter (800 DPI / 1.1)",
        "body": """
        <article class="card">
          <h2>CS2 Sensitivity &amp; eDPI Math</h2>
          <p>Counter-Strike 2 uses a <code>0.022</code> yaw multiplier—3.1818× finer per count than Valorant (<code>0.07</code>). That means <strong>800 eDPI in CS2</strong> feels roughly the same turning speed as <strong>251 eDPI in Valorant</strong>.</p>
          <ul>
            <li><strong>Low Sens Rifler:</strong> 600 – 800 eDPI (~52–69 cm/360°)</li>
            <li><strong>Balanced Pro Range:</strong> 800 – 1,000 eDPI (~41–52 cm/360°)</li>
            <li><strong>High Sens / AWPer:</strong> 1,000 – 1,250 eDPI (~33–41 cm/360°)</li>
          </ul>
        </article>"""
    },
    {
        "path": "/cs2-to-valorant-converter/",
        "title": "CS2 to Valorant Sensitivity & eDPI Converter",
        "desc": "Convert CS2 sensitivity to Valorant (divide by 3.1818) and Valorant to CS2 (multiply by 3.1818) with exact cm/360° matching.",
        "h1": "CS2 to Valorant Sensitivity Converter",
        "sub": "Exact Conversion: Valorant Sens = CS2 Sens ÷ 3.1818 | CS2 Sens = Valorant Sens × 3.1818",
        "deep": "/?from=cs2&to=valorant&dpi=800&sens=1.0",
        "cta": "Convert CS2 ↔ Valorant Now",
        "body": """
        <article class="card">
          <h2>Quick CS2 ↔ Valorant Reference Table</h2>
          <table class="ref-table">
            <thead><tr><th>CS2 Sens</th><th>Valorant Sens</th><th>cm/360° (800 DPI)</th></tr></thead>
            <tbody>
              <tr><td>0.80</td><td>0.251</td><td>64.95 cm</td></tr>
              <tr><td>1.00</td><td>0.314</td><td>51.96 cm</td></tr>
              <tr><td>1.20</td><td>0.377</td><td>43.30 cm</td></tr>
              <tr><td>1.50</td><td>0.471</td><td>34.64 cm</td></tr>
            </tbody>
          </table>
        </article>"""
    },
    {
        "path": "/fortnite-edpi-calculator/",
        "title": "Fortnite eDPI Calculator & Sens Converter",
        "desc": "Calculate Fortnite eDPI (DPI × X/Y %) and convert Fortnite sensitivity to Valorant, CS2, or Apex Legends.",
        "h1": "Fortnite eDPI Calculator &amp; Converter",
        "sub": "Typical Competitive Fortnite Range: 4,000 – 8,000 eDPI (e.g. 800 DPI × 6.5%)",
        "deep": "/?from=fortnite&to=valorant&dpi=800&sens=6.5",
        "cta": "Open Fortnite eDPI Converter",
        "body": """
        <article class="card">
          <h2>Fortnite eDPI Explained</h2>
          <p>Fortnite measures X/Y sensitivity in percentages (e.g., <code>6.5%</code> at <code>800 DPI</code> = <code>5,200 eDPI</code>). Build/edit players often run slightly faster cm/360° (24–40 cm) than pure tactical shooters.</p>
        </article>"""
    },
    {
        "path": "/apex-legends-edpi-calculator/",
        "title": "Apex Legends eDPI Calculator & Sens Converter",
        "desc": "Free Apex Legends eDPI calculator (0.022 yaw) and cross-game converter to Valorant, CS2, and Overwatch 2.",
        "h1": "Apex Legends eDPI Calculator",
        "sub": "Yaw: 0.022°/count (Matches CS2 Hipfire) | Pro Range: 800 – 1,400 eDPI",
        "deep": "/?from=apex&to=valorant&dpi=800&sens=1.4",
        "cta": "Open Apex eDPI Converter",
        "body": """
        <article class="card">
          <h2>Apex Legends Hipfire vs Valorant</h2>
          <p>Apex Legends shares the same <code>0.022</code> Source-engine yaw as CS2. Multiply your Valorant sensitivity by <code>3.1818</code> to match hipfire 360° distance in Apex.</p>
        </article>"""
    },
    {
        "path": "/overwatch-2-edpi-calculator/",
        "title": "Overwatch 2 eDPI Calculator & Sens Converter",
        "desc": "Calculate Overwatch 2 eDPI (3,200–5,600 pro range) and convert sensitivity cleanly to Valorant, CS2, or Apex.",
        "h1": "Overwatch 2 eDPI Calculator",
        "sub": "Yaw: 0.0066°/count | Typical OW2 Pro Range: 3,200 – 5,600 eDPI",
        "deep": "/?from=ow2&to=valorant&dpi=800&sens=4.5",
        "cta": "Open Overwatch 2 eDPI Converter",
        "body": """
        <article class="card">
          <h2>Overwatch 2 eDPI Benchmarks</h2>
          <p>Hitscan players (Cassidy, Widowmaker, Soldier: 76) typically sit around <strong>3,200 – 4,400 eDPI</strong>, while Tracer/Genji flex players often run <strong>4,400 – 6,000+ eDPI</strong>.</p>
        </article>"""
    },
    {
        "path": "/guides/cm-per-360-explained/",
        "title": "cm/360° & How to Find Your FPS Sensitivity",
        "desc": "Learn how cm/360° works, why Windows pointer speed doesn't affect Raw Input games, and the 4-step 180° flick test.",
        "h1": "cm/360° Explained &amp; 4-Step Aim Sensitivity Test",
        "sub": "Physical mousepad distance is the only universal truth across FPS games.",
        "deep": "/",
        "cta": "Calculate Your cm/360° Now",
        "body": """
        <article class="card">
          <h2>4-Step Method to Find Your Ideal Sensitivity</h2>
          <ol>
            <li><strong>Lock Your DPI:</strong> Pick 800 DPI (or 1600) and leave it fixed.</li>
            <li><strong>Start at Pro Median:</strong> ~45–57 cm/360° for tac shooters (240–320 eDPI in Valorant).</li>
            <li><strong>180° Flick Test:</strong> Flick between two targets 180° apart—if you overshoot, lower sens by 10%; if you undershoot, raise by 10%.</li>
            <li><strong>Lock for 7 Days:</strong> Stick with it for at least a week to build muscle memory.</li>
          </ol>
        </article>"""
    },
]


def render_page(p: dict) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{p['title']}</title>
  <meta name="description" content="{p['desc']}" />
  <link rel="canonical" href="{DOMAIN}{p['path']}" />
  <link rel="stylesheet" href="/assets/style.css" />
</head>
<body>
  <header class="site-header">
    <div class="wrap nav-row">
      <a class="brand" href="/"><span>eDPI</span>Converter.com</a>
      <nav class="nav-links" aria-label="Main navigation">
        <a href="/">Converter</a>
        <a href="/valorant-edpi-calculator/">Valorant</a>
        <a href="/cs2-edpi-calculator/">CS2</a>
        <a href="/cs2-to-valorant-converter/">CS2 to Val</a>
        <a href="/fortnite-edpi-calculator/">Fortnite</a>
        <a href="/apex-legends-edpi-calculator/">Apex</a>
        <a href="/guides/cm-per-360-explained/">cm/360° Guide</a>
      </nav>
    </div>
  </header>
  <main class="wrap">
    <section class="hero">
      <h1>{p['h1']}</h1>
      <p>{p['sub']}</p>
    </section>
    {p['body']}
    <article class="card">
      <h3>Why cm/360° &amp; Raw Input Matter</h3>
      <p>Every competitive FPS converts mouse counts into degrees using an engine yaw multiplier. Because <code>eDPI = DPI &times; Sensitivity</code> only works inside a single engine, matching physical <strong>cm/360&deg;</strong> distance preserves muscle memory when switching DPI (400 vs 800 vs 1600) or moving between Valorant, CS2, Apex Legends, Fortnite, and Overwatch 2. Modern titles read raw sensor input directly, bypassing Windows pointer acceleration.</p>
      <p><strong>Sources &amp; Methodology:</strong> Engine yaw constants (Valorant 0.07, CS2/Apex 0.022, Overwatch 2 0.0066, R6 0.0057296) &amp; 2026 pro sensitivity benchmarks. <strong>Last Updated:</strong> November 28, 2026.</p>
    </article>
    <p><a class="btn" href="{p['deep']}">{p['cta']} &rarr;</a></p>
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <p><strong>edpiconverter.com</strong> — Free FPS eDPI &amp; sensitivity converter. | <a href="/">Home</a> | <a href="/about/">About</a> | <a href="/privacy/">Privacy</a> | <a href="/contact/">Contact</a> | <a href="/sitemap.xml">Sitemap</a> | <a href="/llms.txt">llms.txt</a></p>
    </div>
  </footer>
</body>
</html>"""


def _build_pair_pages() -> list[dict]:
    yaws = {
        "valorant": ("Valorant", 0.07, [0.20, 0.25, 0.30, 0.35, 0.40, 0.50]),
        "cs2": ("CS2", 0.022, [0.70, 0.90, 1.00, 1.15, 1.30, 1.60]),
        "apex": ("Apex Legends", 0.022, [0.80, 1.00, 1.20, 1.40, 1.60, 2.00]),
        "fortnite": ("Fortnite (%)", 0.005555, [4.0, 5.5, 6.5, 8.0, 10.0, 12.0]),
        "ow2": ("Overwatch 2", 0.0066, [3.0, 3.8, 4.5, 5.2, 6.0, 7.5]),
        "r6": ("Rainbow Six Siege", 0.005729578, [5.0, 7.0, 8.0, 10.0, 12.0, 15.0]),
    }
    pairs = [
        ("valorant", "cs2"), ("valorant", "apex"), ("apex", "valorant"),
        ("fortnite", "valorant"), ("valorant", "fortnite"),
        ("cs2", "apex"), ("apex", "cs2"),
        ("ow2", "valorant"), ("valorant", "ow2"), ("r6", "valorant"),
    ]
    out = []
    for a, b in pairs:
        na, ya, samples = yaws[a]
        nb, yb, _ = yaws[b]
        ratio = ya / yb
        rows = ""
        for sa in samples:
            sb = sa * ratio
            cm = (360.0 / (800 * sa * ya)) * 2.54
            rows += f"<tr><td>{sa:.3f}</td><td><strong>{sb:.4f}</strong></td><td>{cm:.2f} cm</td></tr>"
        inv_path = f"/{b}-to-{a}-converter/"
        inv_link = f'<p>Need the reverse? <a href="{inv_path}">Convert {nb} to {na} &rarr;</a></p>' if (b, a) in pairs or (b == "cs2" and a == "valorant") else ""
        out.append({
            "path": f"/{a}-to-{b}-converter/",
            "title": f"{na} to {nb} Sensitivity Converter",
            "desc": f"Convert {na} sensitivity to {nb} (×{ratio:.4f}) with exact cm/360° matching at 400, 800, and 1600 DPI.",
            "h1": f"{na} to {nb} Sensitivity Converter",
            "sub": f"Exact Multiplier: {nb} Sens = {na} Sens × {ratio:.4f}",
            "deep": f"/?from={a}&to={b}&dpi=800&sens={samples[2]}",
            "cta": f"Convert {na} to {nb} Now",
            "body": f"""<article class="card"><h2>Pre-Computed {na} &rarr; {nb} Table (800 DPI)</h2>
            <table class="ref-table"><thead><tr><th>{na} Sens</th><th>{nb} Sens</th><th>cm/360°</th></tr></thead><tbody>{rows}</tbody></table>
            {inv_link}</article>"""
        })
    return out


def main():
    urls = [f"{DOMAIN}/"]
    pair_pages = _build_pair_pages()
    sibling_links = " &middot; ".join(f'<a href="{x["path"]}">{x["h1"].replace(" Sensitivity Converter","")}</a>' for x in pair_pages)
    trust = [
        {"path": "/about/", "title": "About Us — edpiconverter.com", "desc": "Yaw methodology and pro eDPI data sources.", "h1": "About edpiconverter.com", "sub": "Accurate cm/360° math for competitive FPS players.", "deep": "/", "cta": "Open Converter", "body": "<article class='card'><h2>Methodology</h2><p>edpiconverter.com calculates exact physical 360-degree turn distance using verified game engine yaw multipliers (Valorant 0.07, CS2/Apex 0.022, Overwatch 2 0.0066, Fortnite 0.005555, R6 0.0057296).</p></article>"},
        {"path": "/privacy/", "title": "Privacy Policy — edpiconverter.com", "desc": "Client-side sensitivity calculation privacy policy.", "h1": "Privacy Policy", "sub": "Zero server-side tracking of your mouse settings.", "deep": "/", "cta": "Open Converter", "body": "<article class='card'><h2>Client-Side Processing</h2><p>All eDPI and cm/360° conversions run locally in your browser. Standard server access logs and third-party analytics/ad networks (such as AdSense, Adsterra, or Google Analytics, if enabled) may use cookies subject to your browser settings.</p></article>"},
        {"path": "/contact/", "title": "Contact Us — edpiconverter.com", "desc": "Report yaw updates or request new FPS games.", "h1": "Contact edpiconverter.com", "sub": "Request a game or report an engine yaw update.", "deep": "/", "cta": "Open Converter", "body": "<article class='card'><h2>Get in Touch</h2><p>Open an issue at <a href='https://github.com/mesalex/edpiconverter'>github.com/mesalex/edpiconverter</a> or email <strong>hello@edpiconverter.com</strong>.</p></article>"},
    ]
    for p in PAGES + pair_pages + trust:
        p["body"] = p["body"] + f'<article class="card"><h3>Related Cross-Game Converters</h3><p>{sibling_links}</p></article>' if p in pair_pages else p["body"]
        out = os.path.join(SITE_DIR, p["path"].lstrip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(render_page(p))
        urls.append(f"{DOMAIN}{p['path']}")

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    sm = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>{'1.0' if u == DOMAIN + '/' else '0.8'}</priority></url>"
        for u in urls
    )
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n')

    llms = [
        "# edpiconverter.com",
        "> Free eDPI calculator and cross-game mouse sensitivity converter (cm/360° accurate) for Valorant, CS2, Fortnite, Apex Legends, Overwatch 2, and R6 Siege.",
        "",
        "## Tools & Guides",
    ]
    for p in PAGES:
        llms.append(f"- [{p['h1']}]({DOMAIN}{p['path']}): {p['desc']}")
    with open(os.path.join(SITE_DIR, "llms.txt"), "w") as f:
        f.write("\n".join(llms) + "\n")

    print(f"BUILT {len(urls)} pages + sitemap.xml + llms.txt in {SITE_DIR}")


if __name__ == "__main__":
    main()
