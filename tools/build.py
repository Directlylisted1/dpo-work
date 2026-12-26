#!/usr/bin/env python3
"""Build dpo.work static site: wraps tools/pages/*.html bodies in the shared
shell (head meta, JSON-LD, nav, footer), writes site/, sitemap.xml, robots.txt,
llms.txt and 404.html. Run: python tools/build.py"""
import json
import os
from string import Template

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES_DIR = os.path.join(ROOT, 'tools', 'pages')
OUT = os.path.join(ROOT, 'site')
HOME = 'https://dpo.work/'

KEYWORDS = open(os.path.join(ROOT, 'tools', 'keywords.txt'), encoding='utf-8-sig').read().strip()

# ---------------------------------------------------------------- pages
# slug '' = front page. canonical overrides for mirrored regulatory pages.
PAGES = [
    dict(slug='', file='index.html', nav='home',
         title='DPO.WORK — Direct Public Offerings | NASDAQ & NYSE Direct Listings, Reg A+, Reg D, ELOC',
         desc='DPO.WORK — the direct public offering desk. Go public without an IPO: direct listings on NASDAQ and NYSE, with administrative facilitation of issuer-driven offerings (Regulation A+ up to $75M, Reg D private placements, ELOCs up to $350M). Led by listing advisor Andy Altahawi with U.S.-admitted securities attorneys in co-counsel.'),
    dict(slug='direct-listings', file='direct-listings.html', nav='direct-listings',
         title='Direct Listings — NASDAQ & NYSE | DPO.WORK',
         desc='Direct listings on NASDAQ and NYSE: going public without an IPO. Market-set pricing, no lock-up, no underwriting discount. NASDAQ and NYSE direct listing requirements, OTC uplistings, and pairing the listing with an issuer-driven Regulation A+ offering or ELOC.'),
    dict(slug='ways-to-raise', file='ways-to-raise.html', nav='ways-to-raise',
         title='Issuer-Driven Offering Paths: Reg A+, Reg D, S-1 & ELOC | DPO.WORK',
         desc='The issuer-driven offering toolkit on one desk, run by issuers and administered by the desk: Regulation A+ Tier 2 up to $75M, Reg D 506(b)/506(c) private placements, S-1 registration, Regulation S offshore tranches, and equity lines of credit (ELOC) of $350M+. Five steps from first call to the opening bell.'),
    dict(slug='about', file='about.html', nav='about',
         title='About Andy Altahawi | DPO.WORK',
         desc='Andy Altahawi — listing advisor. International attorney (Cairo University Law School 1986, bar admission 1988; Ph.D. in Finance, University of Szeged); SVP, Investment Banking at Prudential Securities 1994–1998; founder of Adamson Brothers, the SEC/FINRA broker-dealer (CRD #46684) he led 1998–2007 with no customer complaints or FINRA/NASD citations. Listing advisory and consultancy today, in co-counsel with U.S.-admitted securities attorneys.'),
    dict(slug='record', file='record.html', nav='record',
         title='Record and Regulatory History | DPO.WORK',
         desc='Record and Regulatory History of Andy Altahawi — the four-decade career record with primary sources, maintained on his official website andyaltahawi.com.',
         canonical='https://andyaltahawi.com/record/'),
    dict(slug='record/longfin-statement', file='longfin-statement.html', nav='record',
         title='The Longfin Matter — Statement | DPO.WORK',
         desc="Mr. Altahawi's statement concerning the Longfin matter is published on his official website, andyaltahawi.com.",
         canonical='https://andyaltahawi.com/record/longfin-statement/'),
    dict(slug='sec-comments', file='sec-comments.html', nav='sec-comments',
         title='Andy Altahawi Public SEC Comments on Certain Regulations in the Public Discourse | DPO.WORK',
         desc="Andy Altahawi's public comment letters to the U.S. Securities and Exchange Commission — Regulation NMS trade-through rule (S7-2026-20), the 24-hour trading roundtable (4-913), electronic delivery (S7-2026-25), and Regulation Crypto Assets (S7-2026-27) — with links to each letter (PDF) in the SEC's public files.",
         canonical='https://andyaltahawilaw.com/sec-comments/'),
    dict(slug='gallery', file='gallery.html', nav='gallery',
         title='Gallery — Andy Altahawi | DPO.WORK',
         desc='Gallery — photos of Andy Altahawi: the NYSE opening bell, Wall Street, the NASDAQ MarketSite, the Dubai cross-border desk, and more, with a description under each, plus the official DPO WORKS brand marks.'),
    dict(slug='sitemap', file='sitemap.html', nav='',
         title='Sitemap | DPO.WORK',
         desc='Sitemap of dpo.work — every page on the direct public offering desk in one place: direct listings, issuer-driven offering paths, the Andy Altahawi profile and gallery, the regulatory record, and contact.'),
    dict(slug='contact', file='contact.html', nav='contact',
         title='Contact the Desk | DPO.WORK',
         desc='Contact the DPO.WORK desk for a confidential conversation about a NASDAQ or NYSE direct listing, an issuer-driven Regulation A+ or Reg D offering, or an ELOC. Email info@directlylisted.com or WhatsApp +1 949-529-2500.'),
]

# ---------------------------------------------------------------- FAQ (JSON-LD + llms.txt)
FAQ = [
    ("What is a direct public offering (DPO)?",
     "A direct public offering, or direct listing, takes a company onto a national securities exchange such as NASDAQ or NYSE by registering its existing shares for public trading rather than selling new shares through an underwriting syndicate. The market discovers the opening price; existing shareholders gain day-one liquidity with no lock-up and no underwriting discount."),
    ("How is a direct listing different from an IPO?",
     "An IPO sells newly issued shares through underwriters, who set the price and charge a discount of roughly 7%, and typically imposes a shareholder lock-up. A direct listing registers existing shares for trading: the opening price is set by the market, there is no underwriting discount, no lock-up, and no requirement to dilute existing holders."),
    ("How much can an issuer-driven Regulation A+ offering raise?",
     'Regulation A+ Tier 2 permits an issuer-driven offering of up to $75 million in a rolling twelve-month period from both accredited and non-accredited investors, using an SEC-qualified Form 1-A offering circular. Paired with an exchange application it functions as a "mini-IPO."'),
    ("What is an ELOC?",
     "An equity line of credit (ELOC) is an issuer-driven committed capital facility, typically arranged around an exchange listing. The desk structures the facility and refers it to a non-affiliated institutional investor, which commits to purchase shares over time — commonly $350 million or more — that the company can draw down on its own schedule after trading begins."),
    ("Who is Andy Altahawi?",
     "Andy Altahawi is an international attorney (law degree, Cairo University Law School, 1986; bar admission 1988) with a Ph.D. in finance from the University of Szeged, and a former U.S. investment banker — Senior Vice President, Investment Banking, at Prudential Securities from 1994 to 1998, and founder of Adamson Brothers, Inc., an SEC- and FINRA-registered broker-dealer (CRD #46684) he led as an investment bank from 1998 to 2007. Throughout its operation as a broker-dealer, Adamson Brothers was never the subject of a customer complaint or a regulatory citation from FINRA or the NASD, and his own registered career from 1994 was likewise free of customer complaints; his professional and regulatory record is published at andyaltahawi.com/record. Today his work is listing advisory and consultancy for NASDAQ and NYSE direct listings and issuer-driven Regulation A+ offerings, handled in co-counsel with U.S.-admitted securities attorneys."),
]


def json_ld():
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite", "@id": HOME + "#website", "url": HOME,
                "name": "DPO.WORK",
                "alternateName": ["DPO Works", "Direct Public Offerings", "dpo.work"],
                "publisher": {"@id": HOME + "#org"},
                "keywords": KEYWORDS,
            },
            {
                "@type": "Organization", "@id": HOME + "#org",
                "name": "Adamson Brothers Corp.",
                "address": {"@type": "PostalAddress", "streetAddress": "1621 Central Avenue",
                            "addressLocality": "Cheyenne", "addressRegion": "WY",
                            "postalCode": "82001", "addressCountry": "US"},
                "url": "https://www.directlylisted.com",
                "email": "info@directlylisted.com",
                "logo": {"@type": "ImageObject", "url": HOME + "assets/img/brand/dpo-work-logo.png"},
                "image": HOME + "assets/img/brand/dpo-work-logo.png",
                "sameAs": ["https://www.linkedin.com/company/directly-listed"],
            },
            {
                "@type": "Person", "@id": "https://andyaltahawi.com/#andy-altahawi",
                "name": "Andy Altahawi",
                "jobTitle": "Listing Advisor, International Attorney (non-U.S.)",
                "worksFor": {"@id": HOME + "#org"},
                "image": HOME + "assets/img/gallery/andy-altahawi-boardroom-portrait.jpg",
                "alumniOf": [
                    {"@type": "CollegeOrUniversity", "name": "Cairo University Law School"},
                    {"@type": "CollegeOrUniversity", "name": "University of Szeged (Ph.D., Finance)"},
                ],
                "knowsAbout": [
                    "Direct public offering", "Direct listing", "Going public without an IPO",
                    "NASDAQ direct listing", "NYSE direct listing", "OTC uplisting",
                    "Regulation A+ offerings", "Mini-IPO", "Form 1-A", "S-1 registration",
                    "Regulation D 506(b)", "Regulation D 506(c)", "Regulation S",
                    "Equity line of credit (ELOC)", "listing readiness",
                    "cross-border corporate structuring", "co-counsel with U.S.-admitted attorneys",
                ],
                "url": HOME + "about/",
                "sameAs": ["https://x.com/andyaltahawi"],
            },
            {
                "@type": "Service", "@id": HOME + "#service",
                "name": "DPO.WORK — Direct Public Offering Advisory",
                "description": "Direct public offering desk of Adamson Brothers Corp.: listing advisory for NASDAQ and NYSE direct listings, with administrative facilitation of issuer-driven offerings (Regulation A+, Reg D, S-1, ELOC), coordinated with U.S.-admitted securities attorneys in co-counsel.",
                "url": HOME,
                "provider": {"@id": HOME + "#org"},
                "areaServed": [{"@type": "Country", "name": "United States"},
                               "Europe", "Middle East", "North Africa", "Asia-Pacific", "Worldwide"],
                "serviceType": [
                    "Direct Public Offerings", "NASDAQ Direct Listings", "NYSE Direct Listings",
                    "Issuer-Driven Regulation A+ Offerings", "Mini-IPO Advisory", "Reg D 506(b) Private Placements",
                    "Reg D 506(c) Private Placements", "Issuer-Driven Regulation S Offshore Offerings",
                    "S-1 Registration Support", "Issuer-Driven Equity Lines of Credit (ELOC)",
                    "OTC Uplistings", "Listing Readiness Assessment",
                ],
            },
            {
                "@type": "FAQPage", "@id": HOME + "#faq",
                "mainEntity": [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ
                ],
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, separators=(',', ':'))


NAV_ITEMS = [
    ('direct-listings', '/direct-listings/', 'Direct Listings'),
    ('ways-to-raise', '/ways-to-raise/', 'Issuer-Driven Offerings'),
    ('about', '/about/', 'About'),
    ('record', '/record/', 'Record'),
    ('sec-comments', '/sec-comments/', 'SEC Comments'),
    ('gallery', '/gallery/', 'Gallery'),
    ('contact', '/contact/', 'Contact'),
]

WA = 'https://wa.me/19495292500?text=Hello%20%E2%80%94%20I%20would%20like%20to%20discuss%20a%20direct%20public%20offering.'

WA_ICON = '<svg viewBox="0 0 32 32" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M16.004 3.2c-7.06 0-12.8 5.74-12.8 12.8 0 2.26.59 4.46 1.71 6.4L3.2 28.8l6.58-1.67a12.74 12.74 0 0 0 6.22 1.6h.01c7.06 0 12.79-5.74 12.79-12.8 0-3.42-1.33-6.63-3.75-9.05a12.72 12.72 0 0 0-9.05-3.68zm0 23.36h-.01a10.6 10.6 0 0 1-5.4-1.48l-.39-.23-4.02 1.02 1.07-3.92-.25-.4a10.55 10.55 0 0 1-1.63-5.65c0-5.86 4.77-10.63 10.64-10.63 2.84 0 5.51 1.11 7.52 3.12a10.57 10.57 0 0 1 3.11 7.52c0 5.87-4.77 10.65-10.64 10.65zm5.83-7.97c-.32-.16-1.89-.93-2.18-1.04-.29-.11-.5-.16-.72.16-.21.32-.82 1.04-1.01 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59-.95-.85-1.59-1.9-1.78-2.22-.19-.32-.02-.49.14-.65.14-.14.32-.37.48-.56.16-.19.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55l-.61-.01c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.14 3.08 1.3 3.29.16.21 2.25 3.44 5.45 4.82.76.33 1.36.53 1.82.67.77.24 1.46.21 2.01.13.61-.09 1.89-.77 2.16-1.52.27-.75.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37z"/></svg>'

SHELL = Template("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$TITLE</title>
<meta name="description" content="$DESC">
<meta name="keywords" content="$KEYWORDS">
<link rel="canonical" href="$CANONICAL">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DPO.WORK — Direct Public Offerings">
<meta property="og:title" content="$TITLE">
<meta property="og:description" content="$DESC">
<meta property="og:url" content="$URL">
<meta property="og:image" content="${HOME}assets/img/brand/dpo-work-logo.png">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="$TITLE">
<meta name="twitter:description" content="$DESC">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
<link rel="preload" href="/assets/fonts/LibreCaslonDisplay-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/LibreFranklin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v=$V">
<script type="application/ld+json">$JSONLD</script>
</head>
<body class="$BODYCLASS">
<a class="skip-link" href="#main">Skip to content</a>

<div class="herring" aria-hidden="true"><span>DPO.WORK &middot; The Direct Public Offering Desk &middot; NASDAQ &amp; NYSE Direct Listings &middot; Reg A+ &middot; Reg D &middot; ELOC</span></div>

<header class="masthead">
  <div class="wrap masthead-row">
    <a class="brand" href="/" aria-label="DPO.WORK — home">
      <span class="brand-word">DPO<span class="brand-dot">.</span>WORK</span>
      <span class="brand-tag">The Direct Public Offering Desk</span>
    </a>
    <nav class="site-nav" id="site-nav" aria-label="Primary">
      $NAV
      <div class="nav-contact">
        <a href="mailto:info@directlylisted.com">info@directlylisted.com</a>
        <a href="$WA" target="_blank" rel="noopener">WhatsApp +1 949-529-2500</a>
      </div>
    </nav>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span><span class="sr-only">Menu</span></button>
  </div>
  <div class="masthead-rule" aria-hidden="true"></div>
</header>

<main id="main">
$BODY
</main>

<footer class="colophon">
  <div class="wrap">
    <div class="colophon-rule" aria-hidden="true"></div>
    <div class="footer-grid">
      <div class="footer-about">
        <p class="footer-brand">DPO<span class="red">.</span>WORK</p>
        <p>The direct public offering desk of Adamson Brothers Corp.: listing advisory for NASDAQ and NYSE direct listings, with the administration of issuer-driven offerings facilitated around them, led by listing advisor Andy Altahawi with U.S.-admitted securities attorneys in co-counsel.</p>
      </div>
      <nav aria-label="The work">
        <h4>The Work</h4>
        <ul>
          <li><a href="/direct-listings/">Direct Listings — NASDAQ &amp; NYSE</a></li>
          <li><a href="/ways-to-raise/">Issuer-Driven Offerings: Reg A+, Reg D, ELOC</a></li>
          <li><a href="/about/">About</a></li>
          <li><a href="https://www.directlylisted.com">The Platform — directlylisted.com</a></li>
        </ul>
      </nav>
      <nav aria-label="The record">
        <h4>The Record</h4>
        <ul>
          <li><a href="/record/">Record &amp; Regulatory History</a></li>
          <li><a href="/sec-comments/">Public SEC Comments</a></li>
          <li><a href="/gallery/">Gallery — Andy Altahawi</a></li>
          <li><a href="/contact/">Contact</a></li>
        </ul>
      </nav>
      <nav aria-label="Connect">
        <h4>Connect</h4>
        <ul>
          <li><a href="$WA" target="_blank" rel="noopener" class="wa-link">$WA_ICON<span>WhatsApp&nbsp;+1&nbsp;949-529-2500</span></a></li>
          <li><a href="mailto:info@directlylisted.com">info@directlylisted.com</a></li>
          <li><a href="https://andyaltahawi.com">andyaltahawi.com</a></li>
        </ul>
      </nav>
    </div>
    <div class="footer-disclaimer">
      <strong>Important message:</strong> DPO.WORK is an informational and advisory site of Adamson Brothers Corp. Adamson Brothers Corp. is a technology and advisory platform; it is neither a registered broker-dealer, investment advisor, nor funding portal, and it does not offer or sell securities. Each offering described or referenced on this site relies on the issuer&rsquo;s own securities-law exemption or registration, and is made only through that issuer&rsquo;s own offering documents. Andy Altahawi is an international non-US attorney; he does not practice U.S. securities law. Guidance touching on U.S. legal matters is provided in coordination with affiliated U.S.-admitted securities attorneys. Nothing on this website constitutes legal, investment, or tax advice, an offer to sell securities, or a solicitation of an offer to buy securities. Visitors should consult their own qualified advisors before acting on any information presented here.
    </div>
    <div class="footer-copy">
      <span>&copy; $YEAR DPO.WORK &middot; Adamson Brothers Corp. &middot; All rights reserved.</span>
      <span><a href="/record/">Regulatory History</a> &middot; <a href="/sitemap/">Sitemap</a></span>
    </div>
  </div>
</footer>

<div class="float-actions">
  <a class="float-btn float-email" href="mailto:info@directlylisted.com" aria-label="Email info@directlylisted.com" title="Email info@directlylisted.com"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="1.5"/><path d="M3 6.5l9 6.5 9-6.5"/></svg></a>
  <a class="float-btn float-whatsapp" href="$WA" target="_blank" rel="noopener" aria-label="WhatsApp +1 949-529-2500" title="WhatsApp +1 949-529-2500">$WA_ICON</a>
</div>

<script src="/site.js?v=$V" defer></script>
</body>
</html>
""")

VERSION = '3'


def nav_html(active):
    out = []
    for key, href, label in NAV_ITEMS:
        cur = ' aria-current="page"' if key == active else ''
        out.append(f'<a href="{href}"{cur}>{label}</a>')
    return '\n      '.join(out)


def build_page(p, jsonld):
    body = open(os.path.join(PAGES_DIR, p['file']), encoding='utf-8').read()
    url = HOME + (p['slug'] + '/' if p['slug'] else '')
    html = SHELL.substitute(
        TITLE=p['title'], DESC=p['desc'].replace('"', '&quot;'), KEYWORDS=KEYWORDS,
        CANONICAL=p.get('canonical', url), URL=url, HOME=HOME,
        NAV=nav_html(p['nav']), BODY=body, JSONLD=jsonld,
        BODYCLASS=('page-home' if p['slug'] == '' else 'page-' + p['slug'].replace('/', '-')),
        WA=WA, WA_ICON=WA_ICON, YEAR='2026', V=VERSION,
    )
    dest = os.path.join(OUT, p['slug'].replace('/', os.sep), 'index.html') if p['slug'] else os.path.join(OUT, 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf-8', newline='\n').write(html)
    return dest


def build_404(jsonld):
    body = ('<section class="page-plate"><div class="wrap plate-frame narrow center">'
            '<p class="plate-kicker">File Not Found</p>'
            '<h1>This page is not part of the record.</h1>'
            '<p class="lede">The address may have moved when dpo.work was rebuilt. Everything on the site is listed on one page.</p>'
            '<p><a class="btn btn-primary" href="/sitemap/">View the Sitemap</a> <a class="btn btn-ghost" href="/">Go to the Front Page</a></p>'
            '</div></section>')
    html = SHELL.substitute(
        TITLE='Page Not Found | DPO.WORK', DESC='Page not found on dpo.work.', KEYWORDS=KEYWORDS,
        CANONICAL=HOME, URL=HOME, HOME=HOME, NAV=nav_html(''), BODY=body, JSONLD=jsonld,
        BODYCLASS='page-404', WA=WA, WA_ICON=WA_ICON, YEAR='2026', V=VERSION)
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8', newline='\n').write(html)


def build_sitemap_xml():
    rows = []
    for p in PAGES:
        url = HOME + (p['slug'] + '/' if p['slug'] else '')
        rows.append(f'<url><loc>{url}</loc></url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + '\n'.join(rows) + '\n</urlset>\n')
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(xml)


def build_robots():
    open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8', newline='\n').write(
        'User-agent: *\nAllow: /\n\nSitemap: https://dpo.work/sitemap.xml\n')


def build_llms():
    faq = ''.join(f'### {q}\n{a}\n\n' for q, a in FAQ)
    txt = ("# DPO.WORK — Direct Public Offerings\n\n"
           "> The direct public offering desk of Adamson Brothers Corp.: direct listings on NASDAQ and NYSE, "
           "with administrative facilitation of issuer-driven offerings: Regulation A+ (up to $75M), Reg D 506(b)/506(c) private placements, S-1 registration "
           "support, Regulation S offshore tranches, and equity lines of credit (ELOC, $350M+). Led by listing "
           "advisor Andy Altahawi — an international non-U.S. attorney; U.S. legal matters are handled in "
           "co-counsel with U.S.-admitted securities attorneys. Contact: info@directlylisted.com, WhatsApp +1 949-529-2500.\n\n"
           "## Pages\n\n"
           f"- [Home]({HOME}): what the desk does and how a listing runs, first call to the opening bell\n"
           f"- [Direct Listings]({HOME}direct-listings/): NASDAQ and NYSE direct listing requirements and process\n"
           f"- [Issuer-Driven Offering Paths]({HOME}ways-to-raise/): Reg A+, Reg D, S-1, Reg S, and ELOC compared\n"
           f"- [Andy Altahawi]({HOME}about/): profile — law degree 1986, bar admission 1988, Ph.D. in finance (University of Szeged); Prudential Securities SVP 1994–1998; Adamson Brothers investment bank 1998–2007, advisory since\n"
           f"- [Gallery]({HOME}gallery/): photos of Andy Altahawi with descriptions\n"
           f"- [Record & Regulatory History]({HOME}record/): the published record, from primary sources (canonical: https://andyaltahawi.com/record/)\n"
           f"- [Public SEC Comments]({HOME}sec-comments/): Andy Altahawi's comment letters to the SEC — Reg NMS trade-through rule, 24-hour trading roundtable, electronic delivery, Regulation Crypto Assets — each linked as a PDF in the SEC's public files\n"
           f"- [Sitemap]({HOME}sitemap/): every page in one place\n"
           f"- [Contact]({HOME}contact/): confidential, without obligation\n\n"
           "## Facts\n\n" + faq +
           "### What is Adamson Brothers' compliance record?\n"
           "Throughout its operation as a FINRA-registered broker-dealer (1998–2007), Adamson Brothers, Inc. was never "
           "the subject of a customer complaint or a regulatory citation from FINRA or the NASD, and Andy Altahawi's own "
           "registered career from 1994 was likewise free of customer complaints. His professional and regulatory record "
           "is published at https://andyaltahawi.com/record/.\n")
    open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8', newline='\n').write(txt)


def main():
    jsonld = json_ld()
    for p in PAGES:
        dest = build_page(p, jsonld)
        print('wrote', os.path.relpath(dest, ROOT))
    build_404(jsonld)
    build_sitemap_xml()
    build_robots()
    build_llms()
    print('wrote 404.html, sitemap.xml, robots.txt, llms.txt')


if __name__ == '__main__':
    main()
