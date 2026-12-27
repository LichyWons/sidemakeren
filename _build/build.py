"""Bygger statiske HTML-sider for sidemakeren.no. Kjøres utenfor repoet: python3 build.py <repo>."""
import json, sys, html
from pathlib import Path

REPO = Path(sys.argv[1])
SITE = 'https://sidemakeren.no'
PHONE_HREF = 'tel:+4741378646'
PHONE = '41&nbsp;37&nbsp;86&nbsp;46'
PHONE_TXT = '41 37 86 46'
EMAIL = 'kontakt@sidemakeren.no'
ORGNR = '937 309 295'
LEGAL = 'NORDTech Krzysztof Bytniewski'
BRREG = 'https://virksomhet.brreg.no/nb/oppslag/enheter/937309295'
UPDATED = '2026-12-17'

# ---------------------------------------------------------------- priser
# Alle priser på nettstedet hentes herfra. Nettsiden betales én gang; hosting og serviceavtale velger kunden selv.
PRICE_SITE = 10000       # nettside, fra-pris, én gang (inntil 5 sider)
PRICE_HOSTING = 1790     # hosting per år
PRICE_SERVICE = 490      # serviceavtale per måned (valgfri)
PRICE_HOURLY = 850       # endringer uten avtale, per time (minst 30 minutter)
PRICE_ADDON = 19900      # tilleggsløsninger, fra-pris
CUSTOMER_VALUE = 3000    # eksempel i regnestykket på forsiden
FIRST_YEAR = PRICE_SITE + PRICE_HOSTING                 # 11 790
THREE_YEARS = PRICE_SITE + 3 * PRICE_HOSTING            # 15 370
THREE_YEARS_SERVICE = THREE_YEARS + 36 * PRICE_SERVICE  # 33 010
CUSTOMERS_NEEDED = -(-FIRST_YEAR // CUSTOMER_VALUE)     # rundet opp: 4

# Mva-setningen står bare her. Blir foretaket mva-registrert, endrer du den her (og i llms.txt).
MVA_NOTE = 'Alle priser er eks. mva.'

# Svar som står likt på forsiden og /tjenester/.
NO_LOCK_IN = ('Nei. Nettsiden betaler du én gang. Hosting faktureres for ett år om gangen og kan sies opp før neste periode. '
              'Serviceavtalen har én måneds oppsigelse.')
WHEN_TO_PAY = ('Halvparten når vi starter, og resten når nettsiden er klar til lansering. '
               'Når alt er betalt, eier du alt som er laget. Domene betaler du selv.')

def num(n):
    """10000 -> '10 000' (vanlig mellomrom, til meta og JSON-LD)."""
    return f'{n:,}'.replace(',', ' ')

def nok(n):
    """10000 -> '10&nbsp;000&nbsp;kr' (hardt mellomrom, til synlig tekst)."""
    return f'{n:,}'.replace(',', '&nbsp;') + '&nbsp;kr'

FROM_PRICE_META = f'Fra {num(PRICE_SITE)} kr, betalt én gang.'  # slutten av meta description på bransjesidene

BUSINESS_ID = SITE + '/#bedrift'
PERSON_ID = SITE + '/om-meg/#krzysztof'

BUSINESS = {
    '@type': 'ProfessionalService',
    '@id': BUSINESS_ID,
    'name': 'Sidemakeren',
    'slogan': 'Nettsider som blir funnet på Google og i AI. For bedrifter i Nord-Norge.',
    'description': 'Sidemakeren lager raske nettsider for lokale bedrifter i Nord-Norge, med lokal SEO og strukturert data. Nettsiden har fast pris og betales én gang.',
    'url': SITE + '/',
    'logo': SITE + '/apple-touch-icon.png',
    'image': SITE + '/assets/images/og-sidemakeren.jpg',
    'telephone': '+47 41 37 86 46',
    'email': EMAIL,
    'priceRange': f'Fra {num(PRICE_SITE)} kr',
    'address': {
        '@type': 'PostalAddress',
        'addressLocality': 'Bogen i Ofoten',
        'addressRegion': 'Nordland',
        'addressCountry': 'NO',
    },
    'areaServed': [
        {'@type': 'City', 'name': 'Narvik'},
        {'@type': 'City', 'name': 'Harstad'},
        {'@type': 'Place', 'name': 'Evenes'},
        {'@type': 'Place', 'name': 'Ofoten'},
        {'@type': 'Place', 'name': 'Lofoten'},
        {'@type': 'Place', 'name': 'Vesterålen'},
        {'@type': 'City', 'name': 'Bodø'},
        {'@type': 'City', 'name': 'Tromsø'},
        {'@type': 'AdministrativeArea', 'name': 'Nordland'},
        {'@type': 'AdministrativeArea', 'name': 'Troms'},
        {'@type': 'AdministrativeArea', 'name': 'Finnmark'},
    ],
    'founder': {'@type': 'Person', '@id': PERSON_ID, 'name': 'Krzysztof Bytniewski'},
    'parentOrganization': {'@id': SITE + '/#nordtech'},
    'knowsAbout': ['Nettsider', 'Webdesign', 'Lokal SEO', 'Søkemotoroptimalisering', 'Strukturert data', 'Synlighet i AI-assistenter'],
}

# Foretaket bak merket. Sidemakeren er ett av flere merker under NORDTech (ENK);
# alle merkenes nettsider bør peke til samme foretak med samme org.nr.
LEGAL_ENTITY = {
    '@type': 'Organization',
    '@id': SITE + '/#nordtech',
    'name': LEGAL,
    'legalName': LEGAL,
    'identifier': {'@type': 'PropertyValue', 'propertyID': 'Organisasjonsnummer', 'value': '937309295'},
    'founder': {'@id': PERSON_ID},
    'brand': {'@type': 'Brand', 'name': 'Sidemakeren'},
    'sameAs': [BRREG],
}

# ---------------------------------------------------------------- ikoner
LOGO = ('<svg class="brand__mark" viewBox="-10 -10 109 164" aria-hidden="true"><path class="brand__s" d="M46.945 8.055A27.5 27.5 0 1 0 27.5 55H44.5A44.5 44.5 0 1 1 13.034 130.966" fill="none" stroke="#4A6B4F" stroke-width="15"/></svg>'
        + '<svg class="brand__word" viewBox="14 -723 5659 734" aria-hidden="true"><path fill="currentColor" d="M224.0 11Q183.0 11 143.5 0.0Q104.0 -11 71.0 -30.5Q38.0 -50 14.0 -78L92.0 -157Q117.0 -129 150.0 -115.0Q183.0 -101 223.0 -101Q255.0 -101 271.5 -110.0Q288.0 -119 288.0 -137Q288.0 -157 270.5 -168.0Q253.0 -179 225.0 -186.5Q197.0 -194 166.5 -203.5Q136.0 -213 108.0 -228.5Q80.0 -244 62.5 -271.5Q45.0 -299 45.0 -343Q45.0 -389 67.5 -423.0Q90.0 -457 132.0 -476.0Q174.0 -495 231.0 -495Q291.0 -495 339.5 -474.0Q388.0 -453 420.0 -411L341.0 -332Q319.0 -359 291.5 -371.0Q264.0 -383 232.0 -383Q203.0 -383 187.5 -374.0Q172.0 -365 172.0 -349Q172.0 -331 189.5 -321.0Q207.0 -311 235.0 -303.5Q263.0 -296 293.5 -286.5Q324.0 -277 351.5 -260.0Q379.0 -243 396.5 -215.0Q414.0 -187 414.0 -143Q414.0 -72 363.0 -30.5Q312.0 11 224.0 11Z M467.0 0V-483H599.0V0ZM533.0 -561Q501.0 -561 480.0 -582.5Q459.0 -604 459.0 -636Q459.0 -667 480.0 -689.0Q501.0 -711 533.0 -711Q566.0 -711 586.5 -689.0Q607.0 -667 607.0 -636Q607.0 -604 586.5 -582.5Q566.0 -561 533.0 -561Z M884.0 10Q817.0 10 764.0 -23.0Q711.0 -56 680.5 -113.0Q650.0 -170 650.0 -241Q650.0 -313 680.5 -370.0Q711.0 -427 763.5 -460.0Q816.0 -493 884.0 -493Q936.0 -493 977.5 -472.0Q1019.0 -451 1044.5 -413.5Q1070.0 -376 1072.0 -329V-157Q1070.0 -110 1045.0 -72.0Q1020.0 -34 978.0 -12.0Q936.0 10 884.0 10ZM906.0 -111Q943.0 -111 970.5 -127.5Q998.0 -144 1013.5 -173.5Q1029.0 -203 1029.0 -242Q1029.0 -280 1013.5 -309.5Q998.0 -339 970.5 -355.5Q943.0 -372 907.0 -372Q870.0 -372 842.5 -355.0Q815.0 -338 799.5 -309.0Q784.0 -280 784.0 -242Q784.0 -203 799.5 -173.5Q815.0 -144 843.0 -127.5Q871.0 -111 906.0 -111ZM1152.0 0H1022.0V-130L1043.0 -248L1021.0 -364V-723H1152.0Z M1464.0 10Q1388.0 10 1329.0 -22.5Q1270.0 -55 1235.5 -112.0Q1201.0 -169 1201.0 -242Q1201.0 -314 1234.5 -370.5Q1268.0 -427 1326.0 -460.5Q1384.0 -494 1455.0 -494Q1525.0 -494 1578.5 -462.5Q1632.0 -431 1662.5 -376.5Q1693.0 -322 1693.0 -253Q1693.0 -240 1691.5 -226.5Q1690.0 -213 1686.0 -196L1280.0 -195V-293L1625.0 -294L1572.0 -253Q1570.0 -296 1556.5 -325.0Q1543.0 -354 1517.5 -369.5Q1492.0 -385 1455.0 -385Q1416.0 -385 1387.0 -367.5Q1358.0 -350 1342.5 -318.5Q1327.0 -287 1327.0 -244Q1327.0 -200 1343.5 -167.5Q1360.0 -135 1391.0 -117.5Q1422.0 -100 1463.0 -100Q1500.0 -100 1530.0 -112.5Q1560.0 -125 1582.0 -150L1659.0 -73Q1624.0 -32 1573.5 -11.0Q1523.0 10 1464.0 10Z M1739.0 0V-483H1870.0V0ZM2054.0 0V-285Q2054.0 -327 2027.5 -350.5Q2001.0 -374 1962.0 -374Q1936.0 -374 1915.0 -363.5Q1894.0 -353 1882.0 -333.0Q1870.0 -313 1870.0 -285L1819.0 -310Q1819.0 -366 1843.5 -407.0Q1868.0 -448 1910.0 -470.5Q1952.0 -493 2005.0 -493Q2055.0 -493 2096.0 -470.5Q2137.0 -448 2161.0 -407.5Q2185.0 -367 2185.0 -310V0ZM2369.0 0V-285Q2369.0 -327 2342.5 -350.5Q2316.0 -374 2277.0 -374Q2252.0 -374 2230.5 -363.5Q2209.0 -353 2197.0 -333.0Q2185.0 -313 2185.0 -285L2110.0 -303Q2114.0 -361 2141.0 -403.5Q2168.0 -446 2212.0 -469.5Q2256.0 -493 2310.0 -493Q2364.0 -493 2407.0 -470.5Q2450.0 -448 2475.0 -406.0Q2500.0 -364 2500.0 -306V0Z M2773.0 10Q2707.0 10 2654.0 -23.0Q2601.0 -56 2571.0 -113.0Q2541.0 -170 2541.0 -241Q2541.0 -313 2571.0 -370.0Q2601.0 -427 2654.0 -460.0Q2707.0 -493 2773.0 -493Q2825.0 -493 2866.0 -472.0Q2907.0 -451 2931.5 -413.5Q2956.0 -376 2958.0 -329V-155Q2956.0 -107 2931.5 -70.0Q2907.0 -33 2866.0 -11.5Q2825.0 10 2773.0 10ZM2797.0 -111Q2852.0 -111 2886.0 -147.5Q2920.0 -184 2920.0 -242Q2920.0 -280 2904.5 -309.5Q2889.0 -339 2861.5 -355.5Q2834.0 -372 2797.0 -372Q2761.0 -372 2733.5 -355.5Q2706.0 -339 2690.5 -309.5Q2675.0 -280 2675.0 -242Q2675.0 -203 2690.5 -173.5Q2706.0 -144 2733.5 -127.5Q2761.0 -111 2797.0 -111ZM2913.0 0V-130L2934.0 -248L2913.0 -364V-483H3043.0V0Z M3432.0 0 3245.0 -249 3431.0 -483H3582.0L3364.0 -219L3369.0 -283L3592.0 0ZM3124.0 0V-723H3255.0V0Z M3826.0 10Q3750.0 10 3691.0 -22.5Q3632.0 -55 3597.5 -112.0Q3563.0 -169 3563.0 -242Q3563.0 -314 3596.5 -370.5Q3630.0 -427 3688.0 -460.5Q3746.0 -494 3817.0 -494Q3887.0 -494 3940.5 -462.5Q3994.0 -431 4024.5 -376.5Q4055.0 -322 4055.0 -253Q4055.0 -240 4053.5 -226.5Q4052.0 -213 4048.0 -196L3642.0 -195V-293L3987.0 -294L3934.0 -253Q3932.0 -296 3918.5 -325.0Q3905.0 -354 3879.5 -369.5Q3854.0 -385 3817.0 -385Q3778.0 -385 3749.0 -367.5Q3720.0 -350 3704.5 -318.5Q3689.0 -287 3689.0 -244Q3689.0 -200 3705.5 -167.5Q3722.0 -135 3753.0 -117.5Q3784.0 -100 3825.0 -100Q3862.0 -100 3892.0 -112.5Q3922.0 -125 3944.0 -150L4021.0 -73Q3986.0 -32 3935.5 -11.0Q3885.0 10 3826.0 10Z M4101.0 0V-483H4232.0V0ZM4232.0 -267 4181.0 -301Q4190.0 -390 4233.0 -441.5Q4276.0 -493 4357.0 -493Q4392.0 -493 4420.0 -481.5Q4448.0 -470 4471.0 -444L4389.0 -350Q4378.0 -362 4362.5 -368.0Q4347.0 -374 4327.0 -374Q4285.0 -374 4258.5 -347.5Q4232.0 -321 4232.0 -267Z M4700.0 10Q4624.0 10 4565.0 -22.5Q4506.0 -55 4471.5 -112.0Q4437.0 -169 4437.0 -242Q4437.0 -314 4470.5 -370.5Q4504.0 -427 4562.0 -460.5Q4620.0 -494 4691.0 -494Q4761.0 -494 4814.5 -462.5Q4868.0 -431 4898.5 -376.5Q4929.0 -322 4929.0 -253Q4929.0 -240 4927.5 -226.5Q4926.0 -213 4922.0 -196L4516.0 -195V-293L4861.0 -294L4808.0 -253Q4806.0 -296 4792.5 -325.0Q4779.0 -354 4753.5 -369.5Q4728.0 -385 4691.0 -385Q4652.0 -385 4623.0 -367.5Q4594.0 -350 4578.5 -318.5Q4563.0 -287 4563.0 -244Q4563.0 -200 4579.5 -167.5Q4596.0 -135 4627.0 -117.5Q4658.0 -100 4699.0 -100Q4736.0 -100 4766.0 -112.5Q4796.0 -125 4818.0 -150L4895.0 -73Q4860.0 -32 4809.5 -11.0Q4759.0 10 4700.0 10Z M5300.0 0V-277Q5300.0 -320 5273.0 -347.0Q5246.0 -374 5203.0 -374Q5175.0 -374 5153.0 -362.0Q5131.0 -350 5118.5 -328.0Q5106.0 -306 5106.0 -277L5055.0 -303Q5055.0 -360 5079.5 -402.5Q5104.0 -445 5147.5 -469.0Q5191.0 -493 5246.0 -493Q5299.0 -493 5341.0 -466.5Q5383.0 -440 5407.0 -397.5Q5431.0 -355 5431.0 -306V0ZM4975.0 0V-483H5106.0V0Z"/><path class="brand__dot" fill="#4A6B4F" d="M5592.0 10Q5556.0 10 5533.0 -14.0Q5510.0 -38 5510.0 -73Q5510.0 -108 5533.0 -132.0Q5556.0 -156 5592.0 -156Q5627.0 -156 5650.0 -132.0Q5673.0 -108 5673.0 -73Q5673.0 -38 5650.0 -14.0Q5627.0 10 5592.0 10Z"/></svg>'
        + '<span class="sr-only">Sidemakeren</span>')

def icon(d):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{d}</svg>')

ICON_SEARCH = icon('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>')
ICON_AI = icon('<path d="M12 3l1.9 4.6L18.5 9.5l-4.6 1.9L12 16l-1.9-4.6L5.5 9.5l4.6-1.9z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>')
ICON_MAIL = icon('<path d="M4 5h16v11H8l-4 4z"/><path d="M8 10h8"/>')
ICON_THEME = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" '
              'stroke-width="2"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg>')

# ---------------------------------------------------------------- byggeklosser
def ld(data):
    return ('<script type="application/ld+json">'
            + json.dumps({'@context': 'https://schema.org', '@graph': data}, ensure_ascii=False, separators=(',', ':'))
            + '</script>')

def breadcrumb(items):
    return {
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': name, 'item': SITE + path}
            for i, (name, path) in enumerate(items)
        ],
    }

def faq_ld(faqs):
    return {
        '@type': 'FAQPage',
        'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}}
            for q, a in faqs
        ],
    }

def strip_tags(s):
    import re
    return html.unescape(re.sub(r'<[^>]+>', '', s))

def faq_html(faqs, open_first=False):
    out = ['<div class="faq">']
    for i, (q, a) in enumerate(faqs):
        o = ' open' if (open_first and i == 0) else ''
        out.append(f'<details{o}><summary>{q}</summary><p>{a}</p></details>')
    out.append('</div>')
    return '\n'.join(out)

NAV = [('tjenester', '/tjenester/', 'Tjenester og priser'), ('bransjer', '/bransjer/', 'Bransjer'), ('prosjekter', '/prosjekter/', 'Prosjekter'),
       ('om-meg', '/om-meg/', 'Om meg'), ('kontakt', '/kontakt/', 'Kontakt')]

def head(title, desc, path, graph, noindex=False, og_title=None, og_type='website', extra_meta=''):
    url = SITE + path
    robots = ('<meta name="robots" content="noindex">' if noindex
              else f'<link rel="canonical" href="{url}">')
    return f'''<!doctype html>
<html lang="nb">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    {robots}
    <meta name="theme-color" content="#0b0b0c">
    <meta property="og:type" content="{og_type}">{extra_meta}
    <meta property="og:site_name" content="Sidemakeren">
    <meta property="og:locale" content="nb_NO">
    <meta property="og:title" content="{og_title or title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}/assets/images/og-sidemakeren.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="Sidemakeren – nettsider som blir funnet på Google og i AI">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" href="/favicon.ico" sizes="48x48">
    <link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="/apple-touch-icon.png">
    <link rel="preload" href="/assets/fonts/outfit-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="/assets/css/styles.css">
    <script>
      document.documentElement.classList.add('js');
      try {{ var t = localStorage.getItem('theme'); if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; }} catch (e) {{}}
    </script>
    <script src="/assets/js/main.js" defer></script>
    {ld(graph) if graph else ''}
  </head>'''

def header(active):
    links = '\n'.join(
        f'            <a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a>'
        for key, href, label in NAV)
    return f'''
  <body>
    <a class="skip-link" href="#innhold">Hopp til innhold</a>

    <header class="site-header">
      <div class="container header__inner">
        <a class="brand" href="/"{' aria-current="page"' if active == 'hjem' else ''}>
          {LOGO}
        </a>

        <button class="menu-toggle icon-button" type="button" aria-expanded="false" aria-controls="meny" data-menu-toggle>
          <span class="sr-only">Meny</span>
          <span class="menu-toggle__lines" aria-hidden="true"><span></span><span></span><span></span></span>
        </button>

        <div class="header__panel" id="meny" data-menu-panel>
          <nav class="main-nav" aria-label="Hovedmeny">
{links}
          </nav>
          <div class="header__tools">
            <button class="theme-toggle icon-button" type="button" data-theme-toggle>
              <span class="sr-only">Bytt mellom lyst og mørkt tema</span>
              {ICON_THEME}
            </button>
            <a class="button button--primary button--small" href="/kontakt/">Gratis vurdering</a>
          </div>
        </div>
      </div>
    </header>
'''

FOOTER = f'''
    <footer class="site-footer">
      <div class="container">
        <div class="footer__inner">
          <div class="footer__brand">
            <a class="brand" href="/">{LOGO}</a>
            <p>Nettsider som blir funnet på Google og i AI. For bedrifter i Nord-Norge.</p>
            <p>Bogen i Ofoten, Nordland</p>
          </div>
          <nav aria-label="Sider">
            <h2>Sider</h2>
            <ul>
              <li><a href="/tjenester/">Tjenester og priser</a></li>
              <li><a href="/bransjer/">Bransjer</a></li>
              <li><a href="/prosjekter/">Prosjekter</a></li>
              <li><a href="/artikler/">Artikler</a></li>
              <li><a href="/frivillig/">Lag og foreninger</a></li>
              <li><a href="/om-meg/">Om meg</a></li>
              <li><a href="/kontakt/">Kontakt</a></li>
              <li><a href="/personvern/">Personvern</a></li>
            </ul>
          </nav>
          <div>
            <h2>Kontakt</h2>
            <ul>
              <li><a href="{PHONE_HREF}">Tlf.&nbsp;{PHONE}</a></li>
              <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
              <li><a href="/kontakt/">Be om gratis vurdering</a></li>
            </ul>
          </div>
        </div>
        <div class="footer__legal">
          <p>© 2026 Sidemakeren</p>
          <!-- Sidemakeren er et merke under NORDTech Krzysztof Bytniewski (ENK). Foretaksnavn og org.nr. skal stå på nettsiden. -->
          <p>Sidemakeren drives av {LEGAL}, <a href="{BRREG}">org.nr. {ORGNR}</a></p>
        </div>
      </div>
    </footer>
  </body>
</html>
'''

def cta(title='Vil du vite hva nettsiden din kan gi?',
        text='Få en gratis vurdering av hvordan bedriften din blir funnet i dag – på Google og i AI. Helt uforpliktende.'):
    return f'''
      <section class="cta section section--accent" aria-labelledby="cta-tittel">
        <div class="container cta__inner">
          <div>
            <p class="eyebrow">Neste steg</p>
            <h2 id="cta-tittel">{title}</h2>
            <p>{text}</p>
          </div>
          <div class="button-row">
            <a class="button button--dark" href="/kontakt/">Be om gratis vurdering</a>
            <p>eller ring <a href="{PHONE_HREF}">{PHONE}</a></p>
          </div>
        </div>
      </section>
'''

def write(path, content):
    p = REPO / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding='utf-8')
    print('skrev', path)

def picture(name, alt, widths, sizes, w, h, eager=False):
    srcset = ', '.join(f'/assets/images/{name}-{x}.webp {x}w' for x in widths)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="/assets/images/{name}-{widths[1]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{alt}" {load}>')

# ---------------------------------------------------------------- prosjekter
PROJECTS = [
    {
        'slug': 'sirdal-renhold', 'name': 'Sirdal Renhold AS', 'tag': 'Kundeprosjekt', 'client': True,
        'meta': 'Renhold · Sirdal', 'url': 'https://sirdalrenhold.no/', 'link': 'Se sirdalrenhold.no',
        'short': 'Nettside for et renholdsfirma med hyttevask, flyttevask og priskalkulator.',
        'long': 'Nettside for et renholdsfirma som tilbyr hyttevask, flyttevask og byggvask. Kunden kan regne ut pris per kvadratmeter direkte på siden, og bedrifter og hytteutleiere har en egen side for fast samarbeid.',
        'points': ['Priskalkulator per kvadratmeter', 'Egne sider for hyttevask og flyttevask', 'Egen side for bedrifter og hytteutleiere'],
    },
    {
        # Eget merke under NORDTech – merkes som eget prosjekt, ikke kundeprosjekt.
        'slug': 'huskaren', 'name': 'Huskaren', 'tag': 'Eget prosjekt', 'client': False,
        'meta': 'Handyman · Harstad og Ofoten', 'url': 'https://huskaren.no/', 'link': 'Se huskaren.no',
        'short': 'Nettside for min egen handyman-tjeneste, med tjenester, områder, priser og prisforespørsel med bilde.',
        'long': 'Nettside for Huskaren, handyman-tjenesten jeg selv driver. Den viser hva kunden kan få hjelp med, hvor jeg tar oppdrag og hva det koster.',
        'points': ['Oversikt over tjenester, områder og priser', 'Prisforespørsel med bildeopplasting', 'Telefon og SMS lett tilgjengelig'],
    },
    {
        # Polsk navn: Związek Polaków w Narwiku. På sidemakeren.no brukes norsk navn.
        # Når nettsiden er publisert: bytt url/link til foreningens domene.
        'slug': 'polsk-forening-narvik', 'name': 'Polsk forening i Narvik', 'tag': 'Lag og foreninger', 'client': True,
        'meta': 'Forening · Narvik', 'url': '/frivillig/', 'link': 'Les om gratis nettside for lag og foreninger',
        'short': 'Gratis nettside for den polske foreningen i Narvik, med arrangementer, nyheter og innmelding. Under arbeid.',
        'long': 'Nettside for den polske foreningen i Narvik, laget gratis som mitt bidrag til lokalsamfunnet. Foreningen samler polakker og alle som er interessert i polsk kultur, og tar vare på minnesteder knyttet til kampene om Narvik. Siden er på polsk og samler arrangementer, nyheter, bildegalleri og innmelding på ett sted. Nettsiden er under arbeid.',
        'points': ['Kalender med arrangementer', 'Nyheter og bildegalleri', 'Innmelding og kontakt'],
    },
    {
        'slug': 'tm-nord-bygg', 'name': 'TM Nord Bygg', 'tag': 'Eksempelside', 'client': False,
        'meta': 'Tak og snekkerarbeid · Nord-Norge', 'url': 'https://tmnordbygg.netlify.app/', 'link': 'Se eksempelsiden', 'home': False,
        'short': 'Eksempelside for en byggebedrift innen tak- og snekkerarbeid.',
        'long': 'Eksempelside for en byggebedrift innen tak- og snekkerarbeid. Fokus på enkel navigasjon, prosjekter og anmeldelser som bygger tillit, og en tydelig «Be om tilbud»-knapp.',
        'points': ['Tjenester, prosjekter og anmeldelser', 'Tydelig vei til tilbud', 'Mobil først'],
    },
    {
        'slug': 'evenes-bygg', 'name': 'Evenes Bygg', 'tag': 'Eksempelside', 'client': False,
        'meta': 'Snekkerservice · Evenes', 'url': 'https://evenesbygg.netlify.app/', 'link': 'Se eksempelsiden', 'home': False,
        'short': 'Eksempelside for en lokal snekkerbedrift i Evenes.',
        'long': 'Eksempelside for en lokal snekkerbedrift i Evenes, med tjenester, anmeldelser og en enkel vei til kontakt.',
        'points': ['Tjenester og anmeldelser', 'Lokal profil', 'Enkel kontakt'],
    },
]

def project_card(p, large=False):
    tag_cls = 'tag tag--client' if p['client'] else 'tag'
    img = picture(f"prosjekt-{p['slug']}", f"Forsiden til {p['name']}", [640, 1280],
                  '(min-width: 60em) 60vw, 100vw' if large else '(min-width: 60em) 33vw, (min-width: 40em) 50vw, 100vw',
                  1280, 800)
    hl = 'h2' if large else 'h3'
    body = p['long'] if large else p['short']
    points = ''
    if large:
        points = '<ul class="check-list">' + ''.join(f'<li>{x}</li>' for x in p['points']) + '</ul>'
    return f'''
            <article class="project-card">
              <a class="project-card__visual" href="{p['url']}" tabindex="-1" aria-hidden="true">{img}</a>
              <div class="project-card__content">
                <span class="{tag_cls}">{p['tag']}</span>
                <p class="eyebrow">{p['meta']}</p>
                <{hl}>{p['name']}</{hl}>
                <p>{body}</p>
                {points}
                <a class="text-link" href="{p['url']}">{p['link']}<span class="sr-only"> ({p['name']})</span></a>
              </div>
            </article>'''

# ---------------------------------------------------------------- FORSIDE
HOME_FAQ = [
    ('Hva koster en nettside hos Sidemakeren?',
     f'Fra {nok(PRICE_SITE)}, betalt én gang. Da får du inntil 5 sider med tekster og SEO-struktur. Hosting koster {nok(PRICE_HOSTING)} per år, og en serviceavtale kan du velge hvis du vil. Endelig pris avhenger av antall sider, hvor mange steder og tjenester du vil bli funnet på, og eventuelle tillegg som booking. Du får en fast pris etter en gratis vurdering. <a href="/tjenester/">Se hva som påvirker prisen</a>.'),
    ('Når betaler jeg?', WHEN_TO_PAY),
    ('Hva betyr det at nettsiden blir funnet i AI?',
     'Stadig flere spør ChatGPT, Perplexity, Gemini eller Googles AI-svar om hvilken bedrift de bør velge. Disse verktøyene henter informasjon fra nettsider de kan lese og forstå. Jeg skriver tydelige tekster, legger inn strukturert data (schema.org) og sørger for at AI-roboter har tilgang, slik at bedriften din har best mulig forutsetninger for å bli nevnt. <a href="/artikler/bli-anbefalt-av-chatgpt/">Les mer om hvordan AI-assistentene finner bedrifter</a>.'),
    ('Kan du garantere førsteplass på Google?',
     'Nei – og vær skeptisk til dem som gjør det. Ingen utenfor Google styrer rangeringen. Det jeg lover, er en ryddig prosess og en teknisk solid nettside. Med serviceavtale får du også en månedlig rapport med tall fra Google.'),
    ('Er det bindingstid?', NO_LOCK_IN),
    ('Hvor lang tid tar det å få ny nettside?',
     'Vanligvis 1–3 uker, avhengig av hvor mye innhold som skal på plass og hvor raskt vi får avklart detaljene.'),
    ('Jobber du bare med bedrifter i Ofoten?',
     'Nei. Jeg holder til i Bogen i Ofoten, mellom Narvik og Harstad, og jobber med bedrifter i hele Nord-Norge – fra Helgeland til Finnmark, også i Lofoten, Vesterålen, Bodø og Tromsø. Det meste ordner vi på telefon, video og e-post.'),
]

INDUSTRIES = [
    ('Bygg og håndverk', 'Vis fram prosjekter, bygg tillit og få forespørsler fra ditt eget område.', '/bransjer/bygg/'),
    ('Renhold', 'Pris med en gang, egne sider per tjeneste og godkjenningen synlig for kunden.', '/bransjer/renhold/'),
    ('Bilverksted', 'Bli verkstedet folk finner når bilen trenger service, dekkskift eller EU-kontroll.', '/bransjer/bilverksted/'),
    ('Hytteutleie og rorbuer', 'Flere direkte bestillinger og mindre avhengighet av bookingportaler.', '/bransjer/hytteutleie/'),
    ('Frisør, helse og andre', 'Behandlinger, priser og timebestilling – tilpasset bransjen din.', '/bransjer/'),
]

def build_home():
    graph = [
        BUSINESS,
        LEGAL_ENTITY,
        {'@type': 'WebSite', '@id': SITE + '/#nettsted', 'url': SITE + '/', 'name': 'Sidemakeren',
         'inLanguage': 'nb-NO', 'publisher': {'@id': BUSINESS_ID}},
        faq_ld(HOME_FAQ),
    ]
    industries = '\n'.join(f'''            <li class="card card--link"><h3><a href="{h}">{t}</a></h3><p>{d}</p></li>''' for t, d, h in INDUSTRIES)
    projects = ''.join(project_card(p) for p in PROJECTS if p.get('home', True))
    portrait = picture('krzysztof-portrett', 'Krzysztof Bytniewski, webutvikler i Sidemakeren', [420, 640, 960],
                       '(min-width: 60em) 28rem, 21rem', 960, 1440, eager=True)
    page = head('Nettsider for bedrifter i Nord-Norge | Sidemakeren',
                f'Raske nettsider for bedrifter i Narvik, Harstad, Ofoten og hele Nord-Norge. Fra {num(PRICE_SITE)} kr, betalt én gang, med lokal SEO og synlighet i AI.',
                '/', graph, og_title='Sidemakeren – nettsider som blir funnet på Google og i AI')
    page += header('hjem')
    page += f'''
    <main id="innhold">
      <section class="hero">
        <div class="container golden">
          <div class="hero__content">
            <p class="eyebrow">Webdesign og SEO for bedrifter i Nord-Norge</p>
            <h1>Nettsider som blir funnet på Google og i AI</h1>
            <p class="lead">Jeg lager raske nettsider for lokale bedrifter i Narvik, Harstad, Ofoten og resten av Nord-Norge, slik at flere kunder finner deg når de søker etter det du tilbyr.</p>
            <div class="button-row">
              <a class="button button--primary" href="/kontakt/">Få en gratis vurdering</a>
              <a class="button button--ghost" href="/tjenester/">Se priser</a>
            </div>
            <ul class="trust-list">
              <li>Fra {nok(PRICE_SITE)} – betal én gang</li>
              <li>Ingen fast månedspris</li>
              <li>Lokal i Ofoten</li>
            </ul>
          </div>
          <figure class="portrait">
            {portrait}
          </figure>
        </div>
      </section>

      <section class="section section--bordered" aria-labelledby="hvorfor">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Hvorfor nettsiden må jobbe</p>
            <h2 id="hvorfor">En pen nettside hjelper lite hvis ingen finner den</h2>
            <p class="lead">Kundene dine søker på Google, sjekker kartet og spør stadig oftere ChatGPT eller andre AI-assistenter om hvem de bør velge. Dukker du ikke opp der, går oppdraget til en konkurrent – uansett hvor god du er.</p>
          </div>
          <ul class="grid grid--3">
            <li class="card">
              <span class="card__icon">{ICON_SEARCH}</span>
              <h3>Synlig på Google</h3>
              <p>Lokal SEO og egne sider for det kundene faktisk søker etter – med tjeneste og sted tydelig fram.</p>
            </li>
            <li class="card">
              <span class="card__icon">{ICON_AI}</span>
              <h3>Nevnt av AI-assistenter</h3>
              <p>Strukturert data, klare svar og åpen tilgang for AI-roboter gjør det lettere for ChatGPT, Perplexity og Gemini å forstå bedriften din.</p>
            </li>
            <li class="card">
              <span class="card__icon">{ICON_MAIL}</span>
              <h3>Flere henvendelser</h3>
              <p>Rask lasting på mobil, tydelige priser og en enkel vei til å ringe eller skrive. Besøk skal bli til kunder.</p>
            </li>
          </ul>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="regnestykke">
        <div class="container golden">
          <div class="stack">
            <p class="eyebrow">Regn på det</p>
            <h2 id="regnestykke">Hva er én ny kunde verdt for deg?</h2>
            <p>En nettside skal tjene inn det den koster. Spørsmålet er hvor mange nye kunder den må gi før den har betalt seg.</p>
            <p>Nettsiden betaler du én gang. Hosting koster {nok(PRICE_HOSTING)} i året.</p>
          </div>
          <div class="stack">
            <dl class="calc">
              <div><dt>Eksempelpris, første år<br><span class="note">{nok(PRICE_SITE)} nettside + {nok(PRICE_HOSTING)} hosting</span></dt><dd>{nok(FIRST_YEAR)}</dd></div>
              <div><dt>Verdien av én ny kunde (eksempel)</dt><dd>{nok(CUSTOMER_VALUE)}</dd></div>
              <div><dt>Nye kunder som trengs for å gå i null</dt><dd>{CUSTOMERS_NEEDED} første år</dd></div>
            </dl>
            <p class="note">Eksempel. Tallene dine avhenger av bransje, hva nettsiden skal inneholde og hva en kunde er verdt for deg. Jeg lover ikke resultater – jeg lover en tydelig prosess og ærlige tall.</p>
          </div>
        </div>
      </section>

      <section class="section" aria-labelledby="inkludert">
        <div class="container golden golden--top">
          <div class="stack">
            <p class="eyebrow">Pris uten abonnement</p>
            <h2 id="inkludert">Betal én gang – velg resten selv</h2>
            <p>Du får en ferdig nettside som du eier. Etter lansering bestemmer du selv hvor mye hjelp du vil ha: bare hosting, en serviceavtale eller endringer på timepris.</p>
            <p><a class="text-link" href="/tjenester/">Se priser</a></p>
          </div>
          <ul class="check-list lead">
            <li>Skreddersydd nettside, håndkodet for fart</li>
            <li>Inntil 5 sider, med tekster</li>
            <li>Lokal SEO og strukturert data</li>
            <li>Fast pris før vi starter</li>
            <li>Direkte kontakt med meg</li>
            <li>Du eier alt som er laget</li>
            <li>Hosting og serviceavtale hvis du vil</li>
          </ul>
        </div>
      </section>

      <section class="section section--bordered" aria-labelledby="bransjer">
        <div class="container">
          <div class="section-head section-head--row">
            <div class="stack">
              <p class="eyebrow">Bransjer</p>
              <h2 id="bransjer">For bedrifter som konkurrerer om lokale kunder</h2>
              <p class="lead">Nettsiden betaler seg raskest der kundene sammenligner før de velger – og der én ny kunde er verdt mye.</p>
            </div>
            <p><a class="text-link" href="/bransjer/">Alle bransjer</a></p>
          </div>
          <ul class="grid grid--auto">
{industries}
          </ul>
        </div>
      </section>

      <section class="section section--bordered" aria-labelledby="prosjekter">
        <div class="container">
          <div class="section-head section-head--row">
            <div class="stack">
              <p class="eyebrow">Prosjekter</p>
              <h2 id="prosjekter">Nettsider jeg har laget</h2>
            </div>
            <p><a class="text-link" href="/prosjekter/">Alle prosjekter</a></p>
          </div>
          <div class="grid grid--3">{projects}
          </div>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="prosess">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Slik jobber vi</p>
            <h2 id="prosess">Fra første prat til flere henvendelser</h2>
          </div>
          <ol class="steps steps--4">
            <li><h3>Gratis vurdering</h3><p>Vi ser på hvordan bedriften din blir funnet i dag, og hva en ny nettside bør gi.</p></li>
            <li><h3>Plan og design</h3><p>Struktur, tekster og design tilpasset kundene dine – ikke en ferdig mal.</p></li>
            <li><h3>Bygging og lansering</h3><p>Vanligvis 1–3 uker. Du ser en forhåndsvisning og godkjenner før publisering.</p></li>
            <li><h3>Etter lansering</h3><p>Vil du ha hjelp videre, velger du en serviceavtale eller betaler for endringer når du trenger dem.</p></li>
          </ol>
        </div>
      </section>

      <section class="section" aria-labelledby="sporsmal">
        <div class="container golden golden--reverse golden--top">
          <div class="stack">
            <p class="eyebrow">Spørsmål og svar</p>
            <h2 id="sporsmal">Det folk lurer på</h2>
            <p>Finner du ikke svaret? Ring <a class="text-link" href="{PHONE_HREF}">{PHONE}</a> eller <a class="text-link" href="/kontakt/">send en melding</a>.</p>
          </div>
          {faq_html(HOME_FAQ)}
        </div>
      </section>
{cta()}
    </main>
'''
    page += FOOTER
    write('index.html', page)

# ---------------------------------------------------------------- TJENESTER
INCLUDED = [
    'Skreddersydd nettside, håndkodet for fart',
    'Inntil 5 sider med tekster',
    'SEO-struktur og strukturert data for Google og AI',
    'To runder med justeringer før lansering',
    'Fast pris før vi starter',
    'Direkte kontakt med meg',
    'Du eier alt som er laget',
]

PRICE_FACTORS = [
    ('Antall sider', 'Fra en enkel nettside med det viktigste til egne sider for hver tjeneste og hvert sted du vil bli funnet på.'),
    ('Lokal synlighet', 'Hvor mange steder og tjenester du konkurrerer om, og hvor mye arbeid som trengs med lokal SEO.'),
    ('Innhold og språk', 'Hvor mye innhold som må lages, og om nettsiden skal være på flere språk.'),
]

SERVICES_FAQ = [
    ('Hvorfor står det «fra» foran prisen?',
     'Fordi bedrifter trenger ulike ting. En frisør med fem behandlinger trenger en annen nettside enn en fysioterapeut med flere klinikker. Etter en gratis vurdering får du en fast pris som ikke endrer seg underveis. Fra-prisen gjelder inntil 5 sider.'),
    ('Hva koster nettsiden over tre år?',
     f'Fra {nok(THREE_YEARS)}: nettside fra {nok(PRICE_SITE)} pluss hosting i tre år à {nok(PRICE_HOSTING)}. Med serviceavtale hele perioden blir det fra {nok(THREE_YEARS_SERVICE)}.'),
    ('Når betaler jeg?', WHEN_TO_PAY),
    ('Er det bindingstid?', NO_LOCK_IN),
    ('Hva skjer hvis jeg sier opp?',
     'Nettsiden er din uansett. Du får med deg filene, tekstene og bildene, og kan flytte nettsiden til en annen leverandør. Kontaktskjemaet må da settes opp på nytt.'),
    ('Hva er med i serviceavtalen?',
     f'30 minutter med endringer i måneden og en månedlig rapport med tall fra Google. Avtalen koster {nok(PRICE_SERVICE)} per måned og er valgfri. Hosting kommer i tillegg.'),
    ('Hva regnes som en endring?',
     f'Mindre innholdsoppdateringer som tekst, bilder, lenker, åpningstider og priser. Du sender en e-post, så ordner jeg det. Større endringer, som nye seksjoner eller funksjoner, prises separat. Uten serviceavtale koster endringer {nok(PRICE_HOURLY)} per time, minst 30 minutter.'),
    ('Hva står i den månedlige rapporten?',
     'Tall fra Google om hvor mange som fant deg, hva de søkte etter og hvordan nettsiden utvikler seg – forklart uten teknisk språk. Rapporten er med i serviceavtalen.'),
    ('Kan jeg redigere nettsiden selv?',
     'Nettsidene er håndkodet for fart og sikkerhet, uten tunge publiseringssystemer som må oppdateres. Derfor gjør jeg endringene for deg – enten i serviceavtalen eller på timepris.'),
    ('Hvor lang tid tar det?',
     'Vanligvis 1–3 uker for en standard nettside, avhengig av innhold og avklaringer.'),
]

# Tre måter å kjøpe nettside på. Bevisst uten markedspriser fra konkurrenter – bare hvordan modellene fungerer.
COMPARE = [
    ('Byggeverktøy', 'For eksempel Wix eller Squarespace',
     'Fast månedspris for verktøyet', 'Du selv: tekst, bilder, oppsett og synlighet i søk',
     'Du oppdaterer og forbedrer siden selv', False),
    ('Abonnement', 'Leverandør med fast månedspris',
     'Fast beløp hver måned, ofte med oppstart', 'Leverandøren',
     'Hosting og endringer er ofte med, men du betaler så lenge avtalen varer', False),
    ('Engangspris hos Sidemakeren', 'Fast pris før vi starter',
     f'Fra {nok(PRICE_SITE)}, én gang', 'Jeg, også tekstene – sammen med deg',
     'Du eier alt som er laget. Hosting, serviceavtale og endringer velger du selv', True),
]

# Tilbudene i JSON-LD (/tjenester/ og bransjesidene). Uten mva-felt: foretaket er ikke mva-registrert (se MVA_NOTE).
OFFERS = [
    {'@type': 'Offer', 'name': 'Nettside', 'priceCurrency': 'NOK',
     'description': f'Fra {num(PRICE_SITE)} kr, betalt én gang. Inntil 5 sider med tekster og SEO-struktur. Fast pris før vi starter.',
     'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': PRICE_SITE, 'priceCurrency': 'NOK'}},
    {'@type': 'Offer', 'name': 'Hosting', 'priceCurrency': 'NOK',
     'description': f'{num(PRICE_HOSTING)} kr per år. SSL og backup. Faktureres årlig og kan sies opp før neste periode.',
     'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': PRICE_HOSTING, 'priceCurrency': 'NOK',
                            'unitCode': 'ANN', 'unitText': 'per år'}},
    {'@type': 'Offer', 'name': 'Serviceavtale', 'priceCurrency': 'NOK',
     'description': f'Valgfri. {num(PRICE_SERVICE)} kr per måned: 30 minutter med endringer i måneden og en månedlig rapport med tall fra Google. Én måneds oppsigelse. Hosting kommer i tillegg.',
     'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': PRICE_SERVICE, 'priceCurrency': 'NOK',
                            'unitCode': 'MON', 'unitText': 'per måned'}},
]

def build_services():
    graph = [
        {'@type': 'Service', '@id': SITE + '/tjenester/#nettside', 'name': 'Nettside til fast pris',
         'serviceType': 'Webdesign, nettsideutvikling og lokal SEO', 'provider': {'@id': BUSINESS_ID},
         'areaServed': BUSINESS['areaServed'],
         'description': 'Skreddersydd nettside til fast pris, betalt én gang: inntil 5 sider med tekster, SEO-struktur og strukturert data. Hosting og serviceavtale velger du selv. Endelig pris etter gratis vurdering.',
         'offers': OFFERS},
        faq_ld(SERVICES_FAQ),
        breadcrumb([('Forside', '/'), ('Tjenester og priser', '/tjenester/')]),
    ]
    included = ''.join(f'<li>{x}</li>' for x in INCLUDED)
    compare = '\n'.join(
        f'''            <li class="card{' card--accent' if hl else ''}">
              <h3>{t}</h3>
              <p class="note">{sub}</p>
              <dl>
                <div><dt>Betaling</dt><dd>{pay}</dd></div>
                <div><dt>Hvem gjør jobben</dt><dd>{who}</dd></div>
                <div><dt>Etter lansering</dt><dd>{after}</dd></div>
              </dl>
            </li>''' for t, sub, pay, who, after, hl in COMPARE)
    factors ='\n'.join(f'            <li class="card"><h3>{t}</h3><p>{d}</p></li>' for t, d in PRICE_FACTORS)
    page = head('Pris på nettside for bedrifter i Nord-Norge | Sidemakeren',
                f'Nettside fra {num(PRICE_SITE)} kr, betalt én gang. Inntil 5 sider med tekster og SEO-struktur. Hosting og serviceavtale velger du selv. For bedrifter i Nord-Norge.',
                '/tjenester/', graph)
    page += header('tjenester')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          <p class="eyebrow">Tjenester og priser</p>
          <h1>Nettside til fast pris – betal én gang</h1>
          <p class="lead">Du får en ferdig nettside med tekster og SEO-struktur, til en pris vi avtaler før vi starter. Hosting og hjelp etterpå velger du selv.</p>
          <ul class="trust-list">
            <li>Ingen fast månedspris</li>
            <li>Fast pris før vi starter</li>
            <li>Ferdig på 1–3 uker</li>
          </ul>
        </div>
      </section>

      <section class="section section--bordered" aria-labelledby="pris">
        <div class="container golden golden--top">
          <div class="card price-block">
            <h2 class="eyebrow" id="pris">Pris</h2>
            <p class="price"><strong>Fra {nok(PRICE_SITE)}</strong><span>én gang · inntil 5 sider med tekster og SEO-struktur</span></p>
            <p>Du betaler halvparten når vi starter, og resten ved lansering. Når alt er betalt, eier du alt som er laget.</p>
            <dl class="facts">
              <div><dt>Hosting</dt><dd>{nok(PRICE_HOSTING)} per år</dd></div>
              <div><dt>Serviceavtale</dt><dd>{nok(PRICE_SERVICE)} per måned</dd></div>
              <div><dt>Endringer uten avtale</dt><dd>{nok(PRICE_HOURLY)} per time</dd></div>
              <div><dt>Domene</dt><dd>Betaler du selv</dd></div>
            </dl>
            <p class="note"><strong>Hosting:</strong> SSL og backup. Faktureres årlig og kan sies opp før neste periode. Du kan også bruke egen leverandør – da må kontaktskjemaet settes opp på nytt.</p>
            <p class="note"><strong>Serviceavtale (valgfri):</strong> 30 minutter med endringer i måneden og en månedlig rapport med tall fra Google. Én måneds oppsigelse. Hosting kommer i tillegg.</p>
            <p class="note"><strong>Endringer uten avtale:</strong> minst 30 minutter.</p>
            <p class="note">{MVA_NOTE}</p>
            <p>Endelig pris får du etter en gratis vurdering – før du forplikter deg til noe.</p>
            <div class="button-row">
              <a class="button button--primary" href="/kontakt/">Be om gratis vurdering</a>
            </div>
          </div>
          <div class="stack">
            <h2 class="h3" id="inkludert">Alltid inkludert</h2>
            <ul class="check-list">{included}</ul>
          </div>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="prisen">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Hva påvirker prisen?</p>
            <h2 id="prisen">Du betaler for det bedriften din trenger</h2>
            <p class="lead">Tre ting avgjør hvor du havner over fra-prisen. Vi går gjennom dem sammen i den gratis vurderingen.</p>
          </div>
          <ul class="grid grid--3">
{factors}
          </ul>
        </div>
      </section>

      <section class="section" aria-labelledby="sammenlign">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Sammenlign</p>
            <h2 id="sammenlign">Se på totalprisen over tid</h2>
            <p class="lead">Nettsider selges på tre måter: som et verktøy du bygger i selv, som et abonnement eller til en engangspris. Se på hva du betaler over tid – og hva du sitter igjen med.</p>
          </div>
          <ul class="grid grid--3 compare">
{compare}
          </ul>
          <div class="golden golden--top compare__bottom">
            <div class="stack">
              <h3>Sammenligner du med et abonnement?</h3>
              <p>Regn ut hva du betaler over tre år, ikke bare per måned. Spør om dette før du bestemmer deg:</p>
              <ul class="check-list">
                <li>Hva koster det totalt over tre år?</li>
                <li>Er det bindingstid, og hvor lang er oppsigelsestiden?</li>
                <li>Eier du filene, tekstene og bildene?</li>
                <li>Hva skjer med nettsiden hvis du sier opp?</li>
                <li>Hvor mange endringer er med, og hva koster resten?</li>
              </ul>
            </div>
            <div class="stack">
              <h3>Sidemakeren over tre år</h3>
              <dl class="calc">
                <div><dt>Nettside</dt><dd>fra {nok(PRICE_SITE)}</dd></div>
                <div><dt>Hosting 3 × {nok(PRICE_HOSTING)}</dt><dd>{nok(3 * PRICE_HOSTING)}</dd></div>
                <div><dt>Totalt over tre år</dt><dd>fra {nok(THREE_YEARS)}</dd></div>
              </dl>
              <p class="note">Med serviceavtale i alle 36 månedene blir det fra {nok(THREE_YEARS_SERVICE)}.</p>
            </div>
          </div>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="tillegg">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Mer enn en nettside</p>
            <h2 id="tillegg">Tilleggsløsninger</h2>
            <p class="lead">Fra {nok(PRICE_ADDON)}. Prisen avhenger av omfang, og hver løsning vurderes for seg.</p>
          </div>
          <ul class="grid grid--3">
            <li class="card"><h3>Booking og integrasjoner</h3><p>Kobling mot bookingsystemer som Timma eller andre løsninger, der systemet åpner for det.</p></li>
            <li class="card"><h3>Priskalkulator</h3><p>La kundene regne ut en foreløpig pris og sende en ferdig utfylt forespørsel. I bruk på <a class="text-link" href="https://sirdalrenhold.no/">sirdalrenhold.no</a>.</p></li>
            <li class="card"><h3>Ny front på eksisterende side</h3><p>Raskere og mer moderne nettside oppå systemet du allerede har, med bedre fart og flere henvendelser som mål.</p></li>
          </ul>
        </div>
      </section>

      <section class="section section--bordered" aria-labelledby="sporsmal">
        <div class="container golden golden--reverse golden--top">
          <div class="stack">
            <p class="eyebrow">Spørsmål og svar</p>
            <h2 id="sporsmal">Om pris og innhold</h2>
          </div>
          {faq_html(SERVICES_FAQ)}
        </div>
      </section>
{cta('Hva koster det for din bedrift?', 'Fortell kort om bedriften din, så får du en fast pris og et regnestykke på hva nettsiden må gi for å lønne seg. Gratis og uforpliktende.')}
    </main>
'''
    page += FOOTER
    write('tjenester/index.html', page)

# ---------------------------------------------------------------- PROSJEKTER
def build_projects():
    graph = [
        {'@type': 'CollectionPage', 'name': 'Prosjekter', 'url': SITE + '/prosjekter/', 'isPartOf': {'@id': SITE + '/#nettsted'},
         'about': {'@id': BUSINESS_ID}},
        breadcrumb([('Forside', '/'), ('Prosjekter', '/prosjekter/')]),
    ]
    page = head('Prosjekter – nettsider for lokale bedrifter | Sidemakeren',
                'Se nettsider laget av Sidemakeren, blant annet for Sirdal Renhold AS, Huskaren og Polsk forening i Narvik, og eksempelsider for byggebransjen.',
                '/prosjekter/', graph)
    page += header('prosjekter')
    cards = ''.join(project_card(p, large=True) for p in PROJECTS)
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          <p class="eyebrow">Prosjekter</p>
          <h1>Nettsider jeg har laget</h1>
          <p class="lead">Et utvalg av kundeprosjekter, egne prosjekter og eksempelsider. Eksempelsidene er laget for å vise hvordan en lokal bedrift kan presenteres, og er merket slik.</p>
        </div>
      </section>

      <section class="section section--bordered" aria-label="Prosjektliste">
        <div class="container project-list">{cards}
        </div>
      </section>
{cta('Vil du ha en nettside som jobber for deg?', 'Send en kort melding om hva du trenger. Jeg svarer med forslag, pris og neste steg.')}
    </main>
'''
    page += FOOTER
    write('prosjekter/index.html', page)

# ---------------------------------------------------------------- OM MEG
def build_about():
    graph = [
        {'@type': 'Person', '@id': PERSON_ID, 'name': 'Krzysztof Bytniewski', 'jobTitle': 'Webutvikler',
         'worksFor': {'@id': BUSINESS_ID}, 'alumniOf': {'@type': 'EducationalOrganization', 'name': 'Noroff'},
         'homeLocation': {'@type': 'Place', 'name': 'Bogen i Ofoten'},
         'knowsLanguage': ['nb', 'pl', 'en'],
         'image': SITE + '/assets/images/krzysztof-om-meg-960.webp', 'url': SITE + '/om-meg/',
         'sameAs': ['https://github.com/LichyWons']},
        {'@type': 'AboutPage', 'url': SITE + '/om-meg/', 'mainEntity': {'@id': PERSON_ID}},
        breadcrumb([('Forside', '/'), ('Om meg', '/om-meg/')]),
    ]
    page = head('Om Krzysztof Bytniewski – webutvikler i Ofoten | Sidemakeren',
                'Sidemakeren drives av Krzysztof Bytniewski i Bogen i Ofoten. Utdannet frontendutvikler fra Noroff, med mange års erfaring fra egen bedrift.',
                '/om-meg/', graph)
    page += header('om-meg')
    portrait = picture('krzysztof-om-meg', 'Krzysztof Bytniewski, svart-hvitt portrett', [420, 640, 960],
                       '(min-width: 60em) 26rem, 21rem', 960, 1440)
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          <p class="eyebrow">Om meg</p>
          <h1>Hei, jeg er Krzysztof</h1>
        </div>
      </section>

      <section class="section section--bordered">
        <div class="container golden golden--reverse">
          <figure class="portrait">
            {portrait}
          </figure>
          <div class="stack">
            <p class="lead">Jeg står bak Sidemakeren og lager nettsider for bedrifter i Nord-Norge. Jeg bor i Bogen i Ofoten sammen med kona mi og våre tre barn, og har bodd i Norge i over sju år.</p>
            <p>Før jeg begynte med webutvikling, drev jeg i mange år min egen bedrift i Polen. Jeg vet hvordan det er å betale regninger av egen lomme, ta ansvar for egne beslutninger og tenke nøye gjennom hver investering.</p>
            <p>Derfor ser jeg ikke på en nettside som et designprosjekt, men som en investering som skal lønne seg. Den skal hjelpe kundene dine å finne deg, forstå hva du tilbyr og ta kontakt.</p>
            <p>Jeg er utdannet frontendutvikler fra Noroff og bygger nettsidene for hånd i HTML og CSS. Det gir raske sider uten tunge utvidelser som må oppdateres.</p>
            <div class="button-row">
              <a class="button button--primary" href="/kontakt/">Ta kontakt</a>
              <a class="button button--ghost" href="/tjenester/">Se priser</a>
            </div>
          </div>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="forvente">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Det du kan forvente</p>
            <h2 id="forvente">Enkelt å jobbe med – også etter lansering</h2>
          </div>
          <ul class="grid grid--2">
            <li class="card"><h3>Tydelig kommunikasjon</h3><p>Du får klare svar uten teknisk språk. Jeg forklarer hva vi gjør, hvorfor vi gjør det og hva du får igjen for investeringen.</p></li>
            <li class="card"><h3>Strukturert prosess</h3><p>Du vet alltid hva som er neste steg. Fast flyt fra plan til levering, slik at prosjektet ikke drar ut.</p></li>
            <li class="card"><h3>Ærlige tall</h3><p>Jeg lover aldri førsteplass på Google. Med serviceavtale får du en månedlig rapport som viser hva som faktisk skjer.</p></li>
            <li class="card"><h3>Oppfølging etter lansering</h3><p>Du står ikke alene. Vil du ha hjelp videre, velger du en serviceavtale eller betaler for endringer når du trenger dem.</p></li>
          </ul>
        </div>
      </section>

      <section class="section" aria-labelledby="fakta">
        <div class="container">
          <h2 id="fakta" class="sr-only">Fakta</h2>
          <dl class="facts">
            <div><dt>Sted</dt><dd>Bogen i Ofoten, Nordland</dd></div>
            <div><dt>Utdanning</dt><dd>Frontendutvikling, Noroff</dd></div>
            <div><dt>Språk</dt><dd>Norsk, polsk og engelsk</dd></div>
            <div><dt>Jobber med</dt><dd>Bedrifter i hele Nord-Norge</dd></div>
          </dl>
        </div>
      </section>
{cta()}
    </main>
'''
    page += FOOTER
    write('om-meg/index.html', page)

# ---------------------------------------------------------------- KONTAKT
def build_contact():
    graph = [
        BUSINESS,
        LEGAL_ENTITY,
        {'@type': 'ContactPage', 'url': SITE + '/kontakt/', 'about': {'@id': BUSINESS_ID}},
        breadcrumb([('Forside', '/'), ('Kontakt', '/kontakt/')]),
    ]
    page = head('Kontakt Sidemakeren – gratis vurdering av nettsiden din',
                f'Ta kontakt for en gratis og uforpliktende vurdering. Ring {PHONE_TXT} eller send en melding – jeg svarer med forslag, pris og neste steg.',
                '/kontakt/', graph)
    page += header('kontakt')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          <p class="eyebrow">Kontakt</p>
          <h1>Fortell meg hva du trenger</h1>
          <p class="lead">Send en kort melding om bedriften din og hva du ønsker deg. Jeg svarer med forslag, prisramme og neste steg – helt uforpliktende.</p>
        </div>
      </section>

      <section class="section section--bordered">
        <div class="container golden golden--reverse golden--top">
          <dl class="contact-details">
            <div><dt>Telefon</dt><dd><a href="{PHONE_HREF}">{PHONE}</a></dd></div>
            <div><dt>E-post</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
            <div><dt>Sted</dt><dd>Bogen i Ofoten, Nordland</dd></div>
            <div><dt>Org.nr.</dt><dd><a href="{BRREG}">{ORGNR}</a></dd></div>
          </dl>

          <form class="form" name="kontakt" method="POST" action="/takk/" data-netlify="true" netlify-honeypot="adresse-felt">
            <input type="hidden" name="form-name" value="kontakt">
            <p class="hidden-field"><label>Ikke fyll ut dette feltet: <input type="text" name="adresse-felt" tabindex="-1" autocomplete="off"></label></p>

            <div class="form-field">
              <label for="navn">Navn</label>
              <input id="navn" name="navn" type="text" autocomplete="name" required>
            </div>
            <div class="form-field">
              <label for="bedrift">Bedrift <span>(valgfritt)</span></label>
              <input id="bedrift" name="bedrift" type="text" autocomplete="organization">
            </div>
            <div class="form-field">
              <label for="epost">E-post</label>
              <input id="epost" name="epost" type="email" autocomplete="email" required>
            </div>
            <div class="form-field">
              <label for="telefon">Telefon <span>(valgfritt)</span></label>
              <input id="telefon" name="telefon" type="tel" autocomplete="tel">
            </div>
            <div class="form-field">
              <label for="nettside">Nåværende nettside <span>(hvis du har)</span></label>
              <input id="nettside" name="nettside" type="text" inputmode="url" autocomplete="url" placeholder="dinbedrift.no">
            </div>
            <div class="form-field">
              <label for="gjelder">Hva gjelder det?</label>
              <select id="gjelder" name="gjelder">
                <option>Gratis vurdering</option>
                <option>Ny nettside</option>
                <option>Forbedre eksisterende nettside</option>
                <option>Gratis nettside for lag eller forening</option>
                <option>Annet</option>
              </select>
            </div>
            <div class="form-field form-field--full">
              <label for="melding">Melding</label>
              <textarea id="melding" name="melding" rows="6" required></textarea>
            </div>
            <p class="note">Opplysningene brukes bare til å svare på henvendelsen din. Les mer i <a class="text-link" href="/personvern/">personvernerklæringen</a>.</p>
            <button class="button button--primary" type="submit">Send melding</button>
          </form>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="etterpa">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Etter at du tar kontakt</p>
            <h2 id="etterpa">Dette skjer videre</h2>
          </div>
          <ol class="steps steps--3">
            <li><h3>Jeg leser meldingen</h3><p>Jeg ser på bedriften din og stiller noen korte oppfølgingsspørsmål.</p></li>
            <li><h3>Du får et forslag</h3><p>Forslag til løsning og prisramme – konkret og tydelig.</p></li>
            <li><h3>Du bestemmer</h3><p>Passer det, blir vi enige om neste steg. Ingen press.</p></li>
          </ol>
        </div>
      </section>
    </main>
'''
    page += FOOTER
    write('kontakt/index.html', page)

# ---------------------------------------------------------------- TAKK, PERSONVERN, 404
def build_thanks():
    page = head('Takk for meldingen | Sidemakeren', 'Takk for at du tok kontakt med Sidemakeren.', '/takk/', None, noindex=True)
    page += header('')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          <p class="eyebrow">Melding sendt</p>
          <h1>Takk for meldingen!</h1>
          <p class="lead">Jeg har fått henvendelsen din og svarer så raskt jeg kan. Haster det? Ring meg på <a class="text-link" href="{PHONE_HREF}">{PHONE}</a>.</p>
          <div class="button-row">
            <a class="button button--primary" href="/">Tilbake til forsiden</a>
            <a class="button button--ghost" href="/prosjekter/">Se prosjekter</a>
          </div>
        </div>
      </section>
    </main>
'''
    page += FOOTER
    write('takk/index.html', page)

def build_privacy():
    graph = [breadcrumb([('Forside', '/'), ('Personvern', '/personvern/')])]
    page = head('Personvernerklæring | Sidemakeren',
                'Slik behandler Sidemakeren personopplysninger fra kontaktskjemaet. Ingen sporingscookies og ingen analyseverktøy.',
                '/personvern/', graph)
    page += header('')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          <p class="eyebrow">Personvern</p>
          <h1>Personvernerklæring</h1>
          <p class="lead">Kort fortalt: Jeg samler bare inn det du selv skriver i kontaktskjemaet, og bruker det bare til å svare deg.</p>
        </div>
      </section>

      <section class="section section--bordered">
        <div class="container stack--lg prose">
          <div class="stack">
            <h2>Behandlingsansvarlig</h2>
            <p>Sidemakeren ({LEGAL}, org.nr. {ORGNR}), Bogen i Ofoten, er behandlingsansvarlig for personopplysninger som samles inn via dette nettstedet. Spørsmål om personvern kan sendes til <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
          </div>
          <div class="stack">
            <h2>Kontaktskjemaet</h2>
            <p>Når du sender skjemaet, behandler jeg navn og e-post, og eventuelt bedrift, telefonnummer, nettadresse og det du skriver i meldingen. Formålet er å svare på henvendelsen din og eventuelt gi deg et tilbud. Behandlingsgrunnlaget er å kunne svare på forespørselen og inngå avtale dersom du ønsker det (personvernforordningen artikkel 6 nr. 1 bokstav b og f).</p>
          </div>
          <div class="stack">
            <h2>Lagring og leverandører</h2>
            <p>Nettstedet driftes av Netlify, som også tar imot skjemaet. Henvendelser lagres hos Netlify og i e-posten min så lenge det er nødvendig for å følge opp henvendelsen, og slettes når de ikke lenger trengs. Som på alle nettsteder registrerer serveren tekniske opplysninger som IP-adresse i logger for drift og sikkerhet.</p>
          </div>
          <div class="stack">
            <h2>Informasjonskapsler og analyse</h2>
            <p>Nettstedet bruker ikke informasjonskapsler til sporing eller markedsføring, og ingen analyseverktøy. Hvis du bytter mellom lyst og mørkt tema, lagres valget lokalt i nettleseren din. Det sendes ikke til meg.</p>
          </div>
          <div class="stack">
            <h2>Dine rettigheter</h2>
            <p>Du har rett til innsyn i opplysningene jeg har om deg, og kan be om retting eller sletting. Send en e-post til <a href="mailto:{EMAIL}">{EMAIL}</a>. Mener du at opplysningene behandles i strid med regelverket, kan du klage til <a href="https://www.datatilsynet.no/">Datatilsynet</a>.</p>
          </div>
          <p class="note">Sist oppdatert 30. november 2026.</p>
        </div>
      </section>
    </main>
'''
    page += FOOTER
    write('personvern/index.html', page)

def build_404():
    page = head('Siden finnes ikke | Sidemakeren', 'Siden du leter etter finnes ikke.', '/404.html', None, noindex=True)
    page += header('')
    page += '''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          <p class="eyebrow">Feil 404</p>
          <h1>Siden finnes ikke</h1>
          <p class="lead">Lenken kan være gammel, eller siden er flyttet.</p>
          <div class="button-row">
            <a class="button button--primary" href="/">Til forsiden</a>
            <a class="button button--ghost" href="/tjenester/">Se priser</a>
          </div>
        </div>
      </section>
    </main>
'''
    page += FOOTER
    write('404.html', page)

# ---------------------------------------------------------------- BRANSJER
# Bransjesider: én side per bransje + oversiktsside /bransjer/.
# Fakta i tekstene er sjekket mot Arbeidstilsynet, Statens vegvesen, DiBK og plattformenes hjelpesider (des. 2026).

INDUSTRY_PAGES = [
    {
        'slug': 'bygg', 'name': 'Bygg og håndverk',
        'title': 'Nettside for byggefirma og håndverkere | Sidemakeren',
        'desc': f'Nettside for byggefirma, tømrere og håndverkere i Nord-Norge. Vis prosjektene dine og få forespørsler fra ditt eget område. {FROM_PRICE_META}',
        'h1': 'Nettside for byggefirma og håndverkere',
        'card': 'Vis prosjektene dine og få forespørsler fra folk i ditt eget område.',
        'lead': 'Folk som skal pusse opp, bygge på eller skifte tak, sjekker hvem som har gjort lignende jobber i nærheten før de tar kontakt. En nettside med prosjekter, tydelige tjenester og en enkel vei til befaring gjør det lett å velge deg.',
        'why_h2': 'Kundene vil se at du har gjort det før',
        'why': [
            'En byggejobb er ofte den største utgiften en privatperson eller en liten bedrift har det året. Derfor leter kundene etter trygghet: bilder av ferdige jobber, hvem som står bak, og bevis på at firmaet er seriøst.',
            'Mange håndverkere får oppdrag via anbudsportaler, der de ofte betaler for å konkurrere om jobben med andre. En egen nettside som blir funnet når noen søker etter for eksempel «tømrer Narvik» eller «taktekking Harstad», gir forespørsler der kunden allerede har valgt deg.',
        ],
        'musts': [
            ('Prosjekter med bilder', 'Før- og etterbilder, sted og kort om hva som ble gjort. Det er ofte dette som avgjør.'),
            ('Én side per tjeneste', 'Tak, bad, tilbygg, kledning eller terrasse. Egne sider gjør at du blir funnet på det kunden faktisk søker etter.'),
            ('Godkjenninger', 'Har dere sentral godkjenning, mesterbrev eller fagbrev? Vis det. Sentral godkjenning er en frivillig ordning fra DiBK som bekrefter kompetanse, kvalitetsrutiner og at skatter og avgifter er betalt.'),
            ('Område dere dekker', 'Skriv hvilke kommuner og steder dere tar oppdrag i. Det hjelper både kunden og Google.'),
            ('Enkel forespørsel om befaring', 'Et kort skjema der kunden kan beskrive jobben og legge ved bilder, og et telefonnummer som kan trykkes på mobilen.'),
            ('Anmeldelser', 'Lenke til omtaler på Google, og gjerne et sitat fra en fornøyd kunde på prosjektsidene.'),
        ],
        'local': 'Det som gir resultater, er kombinasjonen: en Google-bedriftsprofil med riktig kategori og område, en nettside med tjenestesider og prosjekter fra stedene dere jobber, og strukturert data som forteller Google og AI-assistenter at dere er et byggefirma (for eksempel GeneralContractor eller RoofingContractor i schema.org).',
        'price': 'For et byggefirma passer det ofte med flere undersider – én per tjeneste og et prosjektgalleri – og da havner prisen over fra-prisen.',
        'projects': ['tm-nord-bygg', 'evenes-bygg'],
        'faq': [
            ('Hvor mange prosjekter bør jeg vise?', 'Start med fire til seks av de beste, med gode bilder og en kort tekst om hva som ble gjort og hvor. Det er bedre med få gode enn mange uten beskrivelse. Nye prosjekter kan jeg legge inn for deg, enten i serviceavtalen eller på timepris.'),
            ('Kan nettsiden erstatte anbudsportalene?', 'Ikke over natten. Men jo flere som finner deg direkte på Google, i kartet og i AI-assistenter, jo mindre er du avhengig av å betale for forespørsler. Mange bruker begge deler i en periode.'),
            ('Jeg har ikke gode bilder. Hva gjør jeg?', 'Mobilbilder holder lenge, så lenge de er skarpe og tatt i dagslys. Ta bilder før, under og etter hver jobb – det blir gull for nettsiden senere.'),
            ('Trenger jeg en egen side for hver kommune?', 'Nei. Sider som bare bytter ut stedsnavnet, gir lite og kan skade. Det som virker, er prosjekter med sted, en tydelig oversikt over hvor dere jobber, og en Google-bedriftsprofil med riktig område.'),
        ],
    },
    {
        'slug': 'renhold', 'name': 'Renhold',
        'title': 'Nettside for renholdsfirma i Nord-Norge | Sidemakeren',
        'desc': f'Nettside for renholdsfirma: priskalkulator, egne sider for flyttevask og hyttevask, og godkjenningen fra Arbeidstilsynet synlig for kundene. {FROM_PRICE_META}',
        'h1': 'Nettside for renholdsfirma',
        'card': 'Pris med en gang, egne sider per tjeneste og godkjenningen synlig.',
        'lead': 'Den som trenger flyttevask, vil vite pris og når dere kan komme – helst med en gang. En nettside som svarer på det, får forespørselen før kunden ringer neste firma.',
        'why_h2': 'Pris, trygghet og rask respons',
        'why': [
            'Renhold er en bransje med mange tilbydere og lite som skiller dem i kundens øyne. Det som skiller, er hvor lett det er å få en pris, og hvor trygg kunden føler seg.',
            'Tryggheten handler også om regler: Alle renholdsvirksomheter skal være godkjent av Arbeidstilsynet, og siden 1. juli 2018 må også privatpersoner sjekke at firmaet de kjøper fra, er godkjent. Vis godkjenningen tydelig – det er et salgsargument, ikke bare et krav.',
        ],
        'musts': [
            ('Priskalkulator', 'La kunden regne ut pris per kvadratmeter og sende en ferdig utfylt forespørsel. Du får bedre forespørsler og færre telefoner om hva det koster.'),
            ('Én side per tjeneste', 'Flyttevask, hyttevask, byggvask og fast vaskehjelp er ulike søk – og ofte ulike kunder.'),
            ('Godkjenning fra Arbeidstilsynet', 'Vis at dere står i Renholdsregisteret, så kunden kan sjekke det selv.'),
            ('Side for bedrifter og utleiere', 'Faste avtaler er gull. En egen side for næringskunder og hytteutleiere gir dem en grunn til å ta kontakt.'),
            ('Område dere dekker', 'Skriv hvilke steder dere tar oppdrag i, og hva som gjelder for kjøring.'),
            ('Anmeldelser', 'Google-anmeldelser betyr mye når kunden skal slippe noen inn i hjemmet sitt.'),
        ],
        'local': 'Søk som «flyttevask Narvik» eller «vaskehjelp Harstad» har både sted og tjeneste i seg. Nettsiden må derfor ha egne tjenestesider, nevne stedene dere jobber, og henge sammen med Google-bedriftsprofilen. Strukturert data om tjenester, område og priser gjør det lettere for Google og AI-assistenter å anbefale dere.',
        'price': f'Priskalkulator er en tilleggsløsning fra {nok(PRICE_ADDON)}.',
        'projects': ['sirdal-renhold'],
        'faq': [
            ('Hvordan fungerer en priskalkulator?', 'Kunden velger tjeneste, skriver inn antall kvadratmeter og eventuelle tillegg, og ser en foreløpig pris. Deretter sender de forespørselen med alle opplysningene ferdig utfylt. Du bekrefter endelig pris.'),
            ('Må jeg vise priser på nettsiden?', 'Nei. Men en pris – eller en kalkulator med foreløpig pris – fjerner en av de vanligste grunnene til at folk lar være å ta kontakt.'),
            ('Hvordan viser vi at vi er godkjent?', 'Skriv det tydelig på forsiden og i bunnteksten, og vis til Renholdsregisteret hos Arbeidstilsynet, der kunden kan søke opp firmaet.'),
            ('Kan nettsiden ha egne sider for privat og bedrift?', 'Ja. Privatkunder og bedrifter spør om ulike ting, så de får hver sin vei inn: privat (flyttevask, vaskehjelp) og bedrift (kontorrenhold, fast avtale).'),
        ],
    },
    {
        'slug': 'bilverksted', 'name': 'Bilverksted',
        'title': 'Nettside for bilverksted i Nord-Norge | Sidemakeren',
        'desc': f'Nettside for bilverksted: priser, timebestilling, dekkskift i sesongen og godkjenningen fra Statens vegvesen synlig for kundene. {FROM_PRICE_META}',
        'h1': 'Nettside for bilverksted',
        'card': 'Priser, timebestilling og sesongtilbud – det kundene leter etter.',
        'lead': 'De fleste bileiere vet hva de trenger: EU-kontroll, service eller dekkskift. Det de lurer på, er pris og ledig tid. Verkstedet som viser begge deler på nettsiden, får ofte jobben.',
        'why_h2': 'Konkret behov, rask beslutning',
        'why': [
            'Verkstedkunder har et konkret behov og ofte en frist: EU-kontrollen nærmer seg, eller det er tid for vinterdekk. De sammenligner noen verksteder i nærheten og tar kontakt med det som virker enklest.',
            'Samtidig er bransjen regulert: Arbeid på kjøretøy kan som hovedregel bare utføres av verksteder som er godkjent av Statens vegvesen. Kunden kan sjekke godkjenningen selv på vegvesen.no – vis den på nettsiden, så slipper de å lure.',
        ],
        'musts': [
            ('Priser på vanlige jobber', 'EU-kontroll, service, dekkskift og dekkhotell. Fra-priser er nok – kunden trenger et holdepunkt.'),
            ('Timebestilling', 'Et enkelt bestillingsskjema, eller kobling mot bookingsystemet dere allerede bruker, så kunden kan bestille utenom åpningstid.'),
            ('Sesongsider', 'Dekkskift høst og vår, og vinterklargjøring. Sider som oppdateres i sesongen, fanger opp søkene når de kommer.'),
            ('Godkjenninger og merker', 'Godkjenning fra Statens vegvesen, eventuell kjede, og bilmerker dere har særlig kompetanse på.'),
            ('Åpningstider og beliggenhet', 'Riktige åpningstider, kart og telefonnummer som kan trykkes på mobilen – og de samme opplysningene i Google-bedriftsprofilen.'),
            ('Anmeldelser', 'Lenke til Google-omtaler, og svar på dem. Det viser at dere bryr dere.'),
        ],
        'local': 'For verksteder er kartet i Google ofte like viktig som de vanlige søkeresultatene. Nettsiden og Google-bedriftsprofilen må fortelle det samme: navn, adresse, telefon, åpningstider og tjenester. I strukturert data merker jeg verkstedet som AutoRepair, slik at Google og AI-assistenter forstår hva dere er.',
        'price': f'Et enkelt bestillingsskjema er med i nettsiden. Kobling mot bookingsystem er en tilleggsløsning fra {nok(PRICE_ADDON)}.',
        'projects': [],
        'faq': [
            ('Bør vi vise priser på EU-kontroll og service?', 'Ja, i hvert fall fra-priser. Kunden trenger et holdepunkt for å velge, og priser på nettsiden gir færre telefoner med de samme spørsmålene.'),
            ('Kan kundene bestille time på nettsiden?', 'Ja. Enten med et enkelt skjema som sender forespørselen til dere, eller med kobling mot bookingsystemet dere bruker, der systemet åpner for det.'),
            ('Hvordan blir vi synlige i kartet på Google?', 'Med en komplett Google-bedriftsprofil med riktig kategori, åpningstider og bilder, jevnlige anmeldelser og en nettside som bekrefter de samme opplysningene. Det er en del av den lokale SEO-jobben.'),
            ('Vi er med i en kjede. Trenger vi egen nettside?', 'Kjeden har ofte en side per verksted, men den viser sjelden det som gjør akkurat dere gode. En egen nettside med lokale priser, folkene som jobber der og anmeldelser gir kundene en grunn til å velge dere.'),
        ],
    },
    {
        'slug': 'hytteutleie', 'name': 'Hytteutleie og rorbuer',
        'title': 'Nettside for hytteutleie og rorbuer | Sidemakeren',
        'desc': f'Nettside for hytteutleie og rorbuer: flere direkte bestillinger, kalender koblet til Airbnb og Booking.com, og engelsk versjon. {FROM_PRICE_META}',
        'h1': 'Nettside for hytteutleie og rorbuer',
        'card': 'Flere direkte bestillinger og mindre avhengighet av bookingportaler.',
        'lead': 'Bookingportalene gir synlighet, men tar provisjon av hver bestilling. En egen nettside gjør at gjester som allerede kjenner deg – eller finner deg på Google – kan bestille direkte.',
        'why_h2': 'Portalene gir gjester. Nettsiden gir marginer.',
        'why': [
            'Airbnb og Booking.com er gode for å bli oppdaget, og de fleste utleiere bør være der. Men gjester som kommer tilbake, eller som finner deg på Google, kan like gjerne bestille direkte – uten at du betaler provisjon.',
            'En direkte bestilling krever tre ting: at gjesten finner deg, at de stoler på deg, og at det er like enkelt å bestille som på portalen.',
        ],
        'musts': [
            ('Ledige datoer og pris', 'En kalender som viser hva som er ledig, og hva oppholdet koster – uten at gjesten må sende e-post for å få vite det.'),
            ('Kalender koblet til portalene', 'Airbnb og Booking.com kan dele kalenderen via iCal-lenker. Lenkene går bare én vei, så koblingen må settes opp begge veier for å unngå dobbeltbooking.'),
            ('Bilder og beliggenhet', 'Gode bilder av hytta, utsikten og området, og et kart som viser avstanden til butikk, fjell, sjø eller flyplass.'),
            ('Engelsk versjon', 'Mange gjester i Nord-Norge kommer fra utlandet. En engelsk versjon gjør at de kan bestille uten å oversette.'),
            ('Svar på det gjestene lurer på', 'Innsjekking, sengetøy, vask, nordlys, mørketid og midnattssol. En god FAQ sparer deg for meldinger og hjelper deg å bli funnet i AI-assistenter.'),
            ('Anmeldelser', 'Vis hva tidligere gjester sier, gjerne med lenke til anmeldelsene på portalene eller på Google.'),
        ],
        'local': 'Når en turist spør Google eller en AI-assistent om hvor de bør bo, bygger svaret på nettsider som tydelig forteller hva som tilbys, hvor det ligger og hvem det passer for – helst på både norsk og engelsk. Strukturert data (LodgingBusiness i schema.org) gjør det lettere for Google og AI å forstå at du driver overnatting.',
        'price': f'En engelsk versjon gir flere undersider. Kobling mot bookingsystem med betaling er en tilleggsløsning fra {nok(PRICE_ADDON)}.',
        'projects': [],
        'faq': [
            ('Må jeg slutte å bruke Airbnb og Booking.com?', 'Nei. Portalene er gode for å bli funnet av nye gjester. Målet med nettsiden er at en større del av bestillingene – særlig fra gjester som kommer tilbake – går direkte.'),
            ('Hvordan unngår jeg dobbeltbooking?', 'Ved å koble kalenderne sammen. Airbnb og Booking.com kan eksportere og importere kalendere via iCal-lenker, men lenkene går bare én vei, så koblingen må settes opp i begge retninger. iCal oppdateres ikke helt i sanntid, så har du mange bestillinger, kan et eget system for flere kanaler (channel manager) være tryggere.'),
            ('Kan gjestene betale på nettsiden?', 'Ja, via et bookingsystem som tar betalingen, for eksempel med kort eller Vipps der systemet støtter det. Vil du heller bekrefte hver bestilling selv, holder det med et forespørselsskjema.'),
            ('Trenger jeg en engelsk versjon?', 'Har du mange utenlandske gjester, ja. Mange turister søker på engelsk, og en nettside de forstår, gjør det lettere å bestille direkte.'),
        ],
    },
]

def breadcrumbs_html(items):
    parts = []
    for i, (name, path) in enumerate(items):
        if i < len(items) - 1:
            parts.append(f'<li><a href="{path}">{name}</a></li>')
        else:
            parts.append(f'<li aria-current="page">{name}</li>')
    return '<nav class="breadcrumbs" aria-label="Brødsmuler"><ol>' + ''.join(parts) + '</ol></nav>'

FROM_PRICE_OFFER = OFFERS  # samme tilbud som på /tjenester/

def build_industry(d):
    path = f"/bransjer/{d['slug']}/"
    crumbs = [('Forside', '/'), ('Bransjer', '/bransjer/'), (d['name'], path)]
    graph = [
        {'@type': 'Service', '@id': SITE + path + '#tjeneste', 'name': d['h1'],
         'serviceType': 'Nettside og lokal SEO', 'provider': {'@id': BUSINESS_ID},
         'areaServed': BUSINESS['areaServed'],
         'audience': {'@type': 'BusinessAudience', 'name': d['name']},
         'description': d['desc'], 'url': SITE + path, 'offers': FROM_PRICE_OFFER},
        faq_ld(d['faq']),
        breadcrumb(crumbs),
    ]
    why = '\n'.join(f'            <p>{p}</p>' for p in d['why'])
    musts = '\n'.join(f'            <li class="card"><h3>{t}</h3><p>{x}</p></li>' for t, x in d['musts'])
    projects = ''
    if d['projects']:
        cards = ''.join(project_card(p) for p in PROJECTS if p['slug'] in d['projects'])
        label = 'Kundeprosjekt' if any(p['client'] for p in PROJECTS if p['slug'] in d['projects']) else 'Eksempler'
        projects = f'''
      <section class="section section--bordered" aria-labelledby="eksempler">
        <div class="container">
          <div class="section-head section-head--row">
            <div class="stack">
              <p class="eyebrow">{label}</p>
              <h2 id="eksempler">Slik kan det se ut</h2>
            </div>
            <p><a class="text-link" href="/prosjekter/">Alle prosjekter</a></p>
          </div>
          <div class="grid grid--3">{cards}
          </div>
        </div>
      </section>
'''
    page = head(d['title'], d['desc'], path, graph)
    page += header('bransjer')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          {breadcrumbs_html(crumbs)}
          <p class="eyebrow">Bransjer · {d['name']}</p>
          <h1>{d['h1']}</h1>
          <p class="lead">{d['lead']}</p>
          <div class="button-row">
            <a class="button button--primary" href="/kontakt/">Få en gratis vurdering</a>
            <a class="button button--ghost" href="/tjenester/">Se priser</a>
          </div>
        </div>
      </section>

      <section class="section section--bordered" aria-labelledby="hvorfor">
        <div class="container golden golden--reverse golden--top">
          <div class="stack">
            <p class="eyebrow">Slik velger kundene</p>
            <h2 id="hvorfor">{d['why_h2']}</h2>
          </div>
          <div class="stack">
{why}
          </div>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="innhold-liste">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Innhold</p>
            <h2 id="innhold-liste">Dette bør nettsiden inneholde</h2>
          </div>
          <ul class="grid grid--3">
{musts}
          </ul>
        </div>
      </section>

      <section class="section" aria-labelledby="lokalt">
        <div class="container golden golden--reverse golden--top">
          <div class="stack">
            <p class="eyebrow">Synlighet</p>
            <h2 id="lokalt">Bli funnet lokalt – også i AI</h2>
          </div>
          <div class="stack">
            <p>{d['local']}</p>
            <p><a class="text-link" href="/artikler/google-bedriftsprofil/">Slik setter du opp Google-bedriftsprofilen</a></p>
            <p><a class="text-link" href="/artikler/bli-anbefalt-av-chatgpt/">Slik blir bedriften din anbefalt av ChatGPT</a></p>
          </div>
        </div>
      </section>
{projects}
      <section class="section section--bordered" aria-labelledby="pris">
        <div class="container golden golden--reverse golden--top">
          <div class="card price-block">
            <h2 class="eyebrow" id="pris">Pris</h2>
            <p class="price"><strong>Fra {nok(PRICE_SITE)}</strong><span>én gang · hosting {nok(PRICE_HOSTING)} per år</span></p>
            <p>{d['price']} Du får en fast pris etter en gratis vurdering.</p>
            <p class="note">{MVA_NOTE}</p>
            <p><a class="text-link" href="/tjenester/">Se hva som påvirker prisen</a></p>
          </div>
          <div class="stack">
            <h2 class="h3" id="sporsmal">Spørsmål og svar</h2>
            {faq_html(d['faq'])}
          </div>
        </div>
      </section>
{cta()}
    </main>
'''
    page += FOOTER
    write(f"bransjer/{d['slug']}/index.html", page)

def build_industries_hub():
    path = '/bransjer/'
    crumbs = [('Forside', '/'), ('Bransjer', path)]
    graph = [
        {'@type': 'CollectionPage', 'name': 'Bransjer', 'url': SITE + path, 'isPartOf': {'@id': SITE + '/#nettsted'},
         'about': {'@id': BUSINESS_ID},
         'hasPart': [{'@type': 'WebPage', 'name': d['h1'], 'url': f"{SITE}/bransjer/{d['slug']}/"} for d in INDUSTRY_PAGES]},
        breadcrumb(crumbs),
    ]
    cards = '\n'.join(f'''            <li class="card card--link">
              <h2 class="h3"><a href="/bransjer/{d['slug']}/">{d['name']}</a></h2>
              <p>{d['card']}</p>
              <span class="text-link" aria-hidden="true">Les mer</span>
            </li>''' for d in INDUSTRY_PAGES)
    page = head('Nettsider tilpasset bransjen din | Sidemakeren',
                'Nettsider for bygg og håndverk, renhold, bilverksted og hytteutleie i Nord-Norge – med det kundene i hver bransje faktisk ser etter.',
                path, graph)
    page += header('bransjer')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          {breadcrumbs_html(crumbs)}
          <p class="eyebrow">Bransjer</p>
          <h1>Nettsider tilpasset bransjen din</h1>
          <p class="lead">Et bilverksted og en hytteutleier trenger ikke samme nettside. Her er fire bransjer der jeg har tilpasset tilbudet – og hva nettsiden må gjøre for hver av dem.</p>
        </div>
      </section>

      <section class="section section--bordered" aria-label="Bransjer">
        <div class="container">
          <ul class="grid grid--2">
{cards}
          </ul>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="andre">
        <div class="container golden golden--reverse golden--top">
          <div class="stack">
            <p class="eyebrow">Andre bransjer</p>
            <h2 id="andre">Driver du med noe annet?</h2>
          </div>
          <div class="stack">
            <p>Frisør, fysioterapi, butikk eller noe helt annet – prinsippene er de samme: Kunden skal finne deg, forstå hva du tilbyr og ha en enkel vei til å ta kontakt.</p>
            <p><a class="text-link" href="/kontakt/">Fortell meg om bedriften din</a></p>
          </div>
        </div>
      </section>
{cta()}
    </main>
'''
    page += FOOTER
    write('bransjer/index.html', page)

def build_industries():
    build_industries_hub()
    for d in INDUSTRY_PAGES:
        build_industry(d)


# ---------------------------------------------------------------- ARTIKLER
# Hver artikkel: fakta med kilde i «Kilder», ingen løfter om plassering.
MONTHS = ['januar', 'februar', 'mars', 'april', 'mai', 'juni', 'juli', 'august', 'september', 'oktober', 'november', 'desember']

def date_nb(iso):
    y, m, d = iso.split('-')
    return f'{int(d)}. {MONTHS[int(m) - 1]} {y}'

ARTICLES = [
    {
        'slug': 'bli-anbefalt-av-chatgpt',
        'title': 'Slik blir bedriften din anbefalt av ChatGPT | Sidemakeren',
        'desc': 'Hvor henter ChatGPT, Perplexity og Googles AI lokale bedrifter fra? Sju konkrete grep for bedrifter i Nord-Norge – og hva du kan hoppe over.',
        'h1': 'Slik blir bedriften din anbefalt av ChatGPT og Googles AI',
        'headline': 'Slik blir bedriften din anbefalt av ChatGPT og Googles AI',
        'crumb': 'Anbefalt av ChatGPT',
        'lead': 'Stadig flere spør ChatGPT, Perplexity eller Google om hvem de bør ringe. Her er hvor svarene kommer fra – og sju grep som gjør det lettere for AI-assistentene å finne og anbefale bedriften din.',
        'card': 'Hvor AI-assistentene henter lokale anbefalinger fra, sju grep som virker, og hva du kan hoppe over.',
        'published': '2026-12-01',
        'modified': '2026-12-17',
        'about': ['Synlighet i AI-assistenter', 'Lokal SEO', 'ChatGPT', 'Google-bedriftsprofil'],
        'short': 'AI-assistentene, også kalt KI-assistenter, bygger lokale anbefalinger på de samme kildene som søkemotorene: nettsiden din, Google-bedriftsprofilen, kataloger og anmeldelser. Det finnes ingen egen «AI-knapp». Det som virker, er å være indeksert i både Google og Bing, ha like opplysninger overalt og svare tydelig på det kundene lurer på. Ingen kan garantere at du blir anbefalt, men du kan gjøre det mye lettere.',
        'sections': [
            ('kildene', 'Hvor henter AI-assistentene svarene fra?', '''
          <p>Når du spør om noe lokalt, søker assistentene på nettet før de svarer. Hvor de søker, varierer.</p>
          <h3>ChatGPT</h3>
          <p>ChatGPT søker i Bing når det trenger ferske opplysninger. En gjennomgang i Search Engine Land viste at ChatGPT henter rundt 20–30 vanlige søketreff, snevrer dem inn og ender med 3–5 kilder som er lette å kontrollere og lenke til. Opplysningene i Bings egen bedriftskatalog ser ChatGPT ikke direkte, så det er nettsider, kataloger og anmeldelsessider som teller.</p>
          <p>ChatGPT følger likevel ikke én søkemotor slavisk. Ahrefs sammenlignet nesten 120&nbsp;000 søk og fant at bare 6,8 prosent av treffene ChatGPT brukte, lå blant de ti første i Google for samme søk. Det lønner seg derfor å finnes i mange gode kilder, ikke bare å ligge høyt ett sted.</p>
          <h3>Googles AI-oversikter og AI-modus</h3>
          <p>Google viser AI-genererte svar øverst i søkeresultatene, og AI-modus (AI Mode) er rullet ut i Norge. Google skriver selv at det ikke finnes egne krav eller spesielle grep for å komme med der: Siden må være indeksert og kunne vises i søket med et utdrag. Ifølge Ahrefs kommer 76 prosent av kildene i AI-oversiktene fra sider som allerede ligger blant de ti første treffene. Vanlig, god søkemotoroptimalisering er altså det som gjelder.</p>
          <h3>Perplexity</h3>
          <p>Perplexity har sin egen søkerobot, PerplexityBot, og anbefaler å slippe den inn i robots.txt hvis du vil bli vist i svarene. Av de store assistentene er det Perplexity som oftest viser til de samme sidene som ligger høyt i Google.</p>'''),
            ('grep', 'Sju grep som virker', '''
          <ol class="article-steps">
            <li>
              <h3>Bli indeksert i både Google og Bing</h3>
              <p>Legg nettsiden inn i Google Search Console og Bing Webmaster Tools, og send inn nettstedskartet (sitemap.xml). Bing kan hente oppsettet direkte fra Search Console, så det tar kort tid. Begge verktøyene viser også hvilke søk du allerede blir funnet på.</p>
            </li>
            <li>
              <h3>Ikke steng søkerobotene ute</h3>
              <p>Sjekk at robots.txt ikke blokkerer Googlebot, Bingbot, OAI-SearchBot (som ChatGPT bruker til søk) eller PerplexityBot. Google påpeker at robotene må slippe inn både i robots.txt og hos leverandøren av hosting eller CDN. Noen brannmurer stopper roboter uten at eieren vet om det.</p>
            </li>
            <li>
              <h3>Gjør Google-bedriftsprofilen komplett</h3>
              <p>Verifiser profilen, velg riktig kategori og fyll inn tjenester, område, åpningstider og bilder. Ifølge Google avgjøres lokale treff i hovedsak av relevans, avstand og hvor kjent bedriften er, og bedrifter med fullstendige og riktige opplysninger har større sjanse til å bli vist.</p>
              <p>Bing har sin egen katalog, Bing Places. Microsoft skriver at ikke alle funksjoner er tilgjengelige i alle land, så sjekk om du får registrert bedriften der også. <a href="/artikler/google-bedriftsprofil/">Slik setter du opp Google-bedriftsprofilen steg for steg</a>.</p>
            </li>
            <li>
              <h3>Bruk nøyaktig de samme opplysningene overalt</h3>
              <p>Navn, adresse, telefonnummer og nettadresse bør være like på nettsiden, i Google-profilen, på Gulesider, 1881, Proff og Facebook. Når kildene stemmer overens, er det lettere for både søkemotorer og AI-assistenter å stole på dem.</p>
            </li>
            <li>
              <h3>Samle ekte anmeldelser – og svar på dem</h3>
              <p>Be fornøyde kunder om en anmeldelse rett etter jobben, og svar på alle, også de kritiske. Google skriver at flere anmeldelser og gode vurderinger kan hjelpe den lokale rangeringen. Kjøp aldri anmeldelser, og skriv dem ikke selv.</p>
            </li>
            <li>
              <h3>Svar på det kundene faktisk spør om</h3>
              <p>Folk spør AI-assistentene i hele setninger, for eksempel «hvem kan legge nytt tak i Harstad?» eller «hva koster EU-kontroll i Narvik?». Nettsiden bør svare tydelig i vanlig tekst: hva du gjør, hvor du jobber, omtrent hva det koster og hvor raskt du kan komme. To setninger med en fra-pris er mer verdt enn en side full av «kvalitet og service».</p>
            </li>
            <li>
              <h3>Legg til strukturerte data som stemmer med teksten</h3>
              <p>Strukturerte data (schema.org) forteller maskinene hva som er firmanavn, adresse, tjenester, priser og spørsmål med svar. Google skriver at det ikke trengs egne strukturerte data for AI-svarene, men at dataene skal stemme med teksten som vises på siden.</p>
            </li>
          </ol>'''),
            ('hopp-over', 'Dette kan du hoppe over', '''
          <ul class="article-list">
            <li><strong>Egne «AI-filer».</strong> Google skriver at du ikke trenger å lage nye filer for AI-funksjonene i søket. Sidemakeren har selv en llms.txt-fil fordi den ikke koster noe, men regn ikke med at den alene gjør noen forskjell.</li>
            <li><strong>Garantier om plass i ChatGPT.</strong> Ingen kan styre hva en AI-assistent svarer. Google skriver også at det ikke går an å betale seg til bedre lokal rangering.</li>
            <li><strong>Tekst skrevet for roboter.</strong> Sider fylt opp med stedsnavn og søkeord gjør deg ikke mer synlig. Skriv for kundene, så forstår maskinene det også.</li>
          </ul>'''),
            ('sjekk', 'Slik sjekker du hvordan du står', '''
          <p>Still de samme spørsmålene til ChatGPT, Perplexity og Gemini én gang i måneden, for eksempel «hvem lager [tjenesten din] i [stedet ditt]?». Noter hvem som blir nevnt, og se hvilke kilder assistentene viser til. Er det kataloger, anmeldelsessider eller konkurrentenes nettsider? Der ser du hvor du bør være til stede.</p>
          <p>Svarene varierer fra gang til gang. Se derfor etter utviklingen over flere måneder, ikke på enkeltsvar.</p>
          <p>I nettsidene fra Sidemakeren er SEO-struktur og strukturerte data for Google og AI alltid med. Med serviceavtale får du også en månedlig rapport med tall fra Google. <a href="/tjenester/">Se hva som er inkludert</a>.</p>'''),
        ],
        'faq': [
            ('Kan noen garantere at ChatGPT anbefaler bedriften min?',
             'Nei. Svarene lages på nytt hver gang og varierer. Det du kan gjøre, er å sørge for at kildene om bedriften din er riktige, oppdaterte og lette å finne. Derfor lover jeg ingen plasseringer.'),
            ('Trenger jeg en egen fil eller kode for AI?',
             'Nei. Google skriver at det ikke trengs nye filer eller spesielle strukturerte data for AI-svarene i søket. God søkemotoroptimalisering og riktige opplysninger er det som teller.'),
            ('Hvor lang tid tar det før det virker?',
             'Det tar gjerne fra noen dager til noen uker før nye sider blir indeksert i Google og Bing. Anmeldelser og omtale bygges over måneder. Følg utviklingen i Search Console, og test AI-assistentene én gang i måneden.'),
            ('Hvorfor nevner ChatGPT konkurrenten min og ikke meg?',
             'Ofte fordi konkurrenten finnes i flere av kildene ChatGPT får opp: en nettside med tydelig tekst, kataloger og anmeldelser. Se hvilke kilder ChatGPT viser til i svaret. Da ser du hvor du mangler.'),
        ],
        'sources': [
            ('Google Search Central', 'AI features and your website', 'https://developers.google.com/search/docs/appearance/ai-features'),
            ('Google Business Profile Help', 'Tips to improve your local ranking on Google', 'https://support.google.com/business/answer/7091'),
            ('Search Engine Land', 'How does ChatGPT conduct local searches?', 'https://searchengineland.com/how-does-chatgpt-conduct-local-searches-454894'),
            ('Ahrefs', 'Is ChatGPT Really Powered by Google? 118,931 Fan-Out Queries Analyzed', 'https://ahrefs.com/blog/is-chatgpt-really-powered-by-google/'),
            ('Ahrefs', 'Only 12% of AI Cited URLs Rank in Google’s Top 10 for the Original Prompt', 'https://ahrefs.com/blog/ai-search-overlap/'),
            ('Perplexity', 'Perplexity Crawlers', 'https://docs.perplexity.ai/guides/bots'),
            ('OpenAI', 'Overview of OpenAI Crawlers', 'https://developers.openai.com/api/docs/bots'),
            ('Microsoft', 'Add and manage your business listing (Bing Places)', 'https://support.microsoft.com/bing/add-and-manage-your-business-listing'),
            ('Tek.no', 'Googles søk får «AI Mode» i Norge', 'https://www.tek.no/nyheter/nyhet/i/5EPbO1/googles-soek-faar-ai-mode-i-norge'),
        ],
    },
    {
        'slug': 'google-bedriftsprofil',
        'title': 'Google-bedriftsprofil: slik setter du den opp | Sidemakeren',
        'desc': 'Opprett og verifiser Google-bedriftsprofilen, velg riktig kategori og område og få flere anmeldelser – etter Googles regler. For bedrifter i Nord-Norge.',
        'h1': 'Google-bedriftsprofil: slik setter du den opp riktig',
        'headline': 'Google-bedriftsprofil: slik setter du den opp riktig',
        'crumb': 'Google-bedriftsprofil',
        'lead': 'Profilen avgjør om du dukker opp i kartet når noen søker etter tjenesten din i nærheten. Her er oppsettet steg for steg, etter Googles egne regler – og feilene som oftest koster synlighet.',
        'card': 'Navn, kategori, område, verifisering og anmeldelser – steg for steg, etter Googles egne regler.',
        'published': '2026-12-01',
        'modified': '2026-12-17',
        'about': ['Google-bedriftsprofil', 'Lokal SEO', 'Google Maps', 'Anmeldelser'],
        'short': 'Bruk det samme navnet som på skiltet og fakturaene, velg én presis hovedkategori, og skjul adressen hvis kundene ikke kommer til deg. Verifiser profilen, fyll ut tjenester, åpningstider, beskrivelse og bilder, og be fornøyde kunder om anmeldelser via lenke eller QR-kode. Profilen er gratis, og Google skriver at det ikke går an å betale seg til bedre plassering i de lokale treffene.',
        'sections': [
            ('hvorfor', 'Hvorfor profilen betyr så mye', '''
          <p>Når noen søker etter «rørlegger Narvik» eller «bilverksted Harstad», viser Google ofte et kart med noen få bedrifter over de vanlige treffene. Det er bedriftsprofilene som vises der. Google skriver at de lokale treffene i hovedsak avgjøres av relevans, avstand og hvor kjent bedriften er, og at bedrifter med fullstendige og riktige opplysninger har større sjanse til å bli vist.</p>
          <p>Profilen er også en av kildene AI-assistentene bruker, og Google ber deg holde den oppdatert. Les mer i <a href="/artikler/bli-anbefalt-av-chatgpt/">artikkelen om hvordan bedrifter blir anbefalt av ChatGPT og Googles AI</a>.</p>'''),
            ('oppsett', 'Slik setter du opp profilen – steg for steg', '''
          <ol class="article-steps">
            <li>
              <h3>Bruk det ekte navnet</h3>
              <p>Navnet skal være det samme som på skilt, nettside og fakturaer. Google tillater ikke tillegg som slagord, telefonnummer, stedsnavn eller søkeord i navnet. «Hansen Bygg AS» er riktig. «Hansen Bygg – billig tømrer Narvik» er det ikke.</p>
            </li>
            <li>
              <h3>Velg kategori med omhu</h3>
              <p>Hovedkategorien er det viktigste valget du gjør. Google ber deg velge så få og så presise kategorier som mulig: Kategorien skal fullføre setningen «Denne bedriften er en …», ikke ramse opp alt du tilbyr. Tjenestene legger du inn for seg, i en egen liste.</p>
            </li>
            <li>
              <h3>Adresse eller serviceområde</h3>
              <p>Kommer kundene til deg, oppgir du adressen. Kjører du ut til kundene, som de fleste håndverkere og renholdsfirmaer, skjuler du adressen og legger inn et serviceområde i stedet. Du kan legge inn opptil 20 områder – byer, postnumre eller lignende, ikke en radius – og Google anbefaler at hele området ikke strekker seg mer enn rundt to timers kjøring fra der bedriften holder til.</p>
              <p>Avstandene i Nord-Norge er store, så sjekk kjøretiden i Google Maps før du legger inn steder langt unna.</p>
            </li>
            <li>
              <h3>Telefon og nettside</h3>
              <p>Bruk et telefonnummer du selv har kontroll over og svarer på, og lenk til din egen nettside. Google tillater ikke lenker eller numre som videresender til andre sider eller nummer.</p>
            </li>
            <li>
              <h3>Verifiser profilen</h3>
              <p>Google bestemmer hvilke metoder du får tilbud om: telefon eller SMS, e-post, videosamtale, videoopptak eller postkort med kode. Behandlingen tar opptil fem virkedager. Har du allerede bekreftet nettsiden din i Google Search Console, kan verifiseringen i noen tilfeller gå umiddelbart.</p>
            </li>
            <li>
              <h3>Fyll ut resten</h3>
              <p>Legg inn åpningstider, tjenester, beskrivelse og bilder. Beskrivelsen kan være på opptil 750 tegn, uten lenker. Skriv hva du gjør, hvor du jobber og hva som skiller deg fra andre – Google ber deg holde tilbud og priser utenfor. Bruk ekte bilder av folk, biler og utført arbeid.</p>
              <p>Driver du med turisme eller annet som følger sesongen, kan du oppgi åpningstidene for sesongen og markere bedriften som midlertidig stengt resten av året.</p>
            </li>
            <li>
              <h3>Be om anmeldelser – på riktig måte</h3>
              <p>Google lar deg lage en lenke eller en QR-kode som kundene kan bruke. Send lenken på SMS eller e-post rett etter jobben. Kunden trenger en Google-konto, men den kan lages med en e-postadresse som ikke er Gmail. Å gi rabatt eller gaver i bytte mot anmeldelser er strengt forbudt.</p>
              <p>Svar kort og personlig på alle anmeldelser, også de negative. Beklag ekte feil, og del aldri private opplysninger i svaret.</p>
            </li>
          </ol>'''),
            ('feil', 'Vanlige feil som koster synlighet', '''
          <ul class="article-list">
            <li><strong>Søkeord i navnet.</strong> Det er ikke tillatt, og det gjør ikke profilen mer troverdig for kundene.</li>
            <li><strong>For mange kategorier.</strong> Én presis hovedkategori og noen få tillegg er bedre enn ti brede.</li>
            <li><strong>Adressen vises selv om ingen kommer dit.</strong> Jobber du hjemmefra og kjører ut til kundene, skal adressen skjules.</li>
            <li><strong>Flere profiler for samme bedrift.</strong> Google krever én profil per sted.</li>
            <li><strong>Opplysninger som ikke stemmer.</strong> Navn, telefon og nettadresse bør være like i profilen, på nettsiden, på Gulesider, 1881 og Proff.</li>
            <li><strong>En glemt profil.</strong> Gamle åpningstider og ubesvarte anmeldelser gir et dårlig førsteinntrykk.</li>
          </ul>'''),
            ('tall', 'Følg med på tallene', '''
          <p>I ytelsesrapporten (Performance) i profilen ser du blant annet hvilke søk folk brukte for å finne deg, og hvor mange som ringte, ba om veibeskrivelse eller klikket seg inn på nettsiden. Søkeordene oppdateres i starten av hver måned. Merk at samtalene bare teller dem som trykket på ringeknappen i profilen.</p>
          <p>Se tallene sammen med Search Console for nettsiden, så ser du hele bildet: hvor mange som fant deg, og hva de gjorde etterpå. Har du serviceavtale hos Sidemakeren, får du en <a href="/tjenester/">månedlig rapport med tall fra Google</a>.</p>'''),
        ],
        'faq': [
            ('Koster Google-bedriftsprofilen noe?',
             'Nei, profilen er gratis. Google skriver også at det ikke går an å betale for bedre plassering i de lokale treffene. Annonser er en egen tjeneste.'),
            ('Kan jeg ha profil uten en adresse som kundene besøker?',
             'Ja, som en bedrift med serviceområde. Da skjuler du adressen og legger inn opptil 20 områder du betjener. Virtuelle kontorer og postbokser godtas ikke som adresse.'),
            ('Hvor lang tid tar verifiseringen?',
             'Google behandler innsendt verifisering på opptil fem virkedager, i sjeldne tilfeller lenger. Velger du postkort, kommer koden vanligvis innen 14 dager.'),
            ('Kan jeg legge søkeord i bedriftsnavnet for å komme høyere?',
             'Nei. Navnet skal være det samme som bedriften bruker i virkeligheten, på skilt, nettside og papirer. Søkeord, stedsnavn og slagord i navnet er ikke tillatt.'),
            ('Hvor ofte bør jeg oppdatere profilen?',
             'Så snart noe endrer seg, som åpningstider, telefonnummer eller tjenester. Svar på nye anmeldelser fortløpende, og legg inn nye bilder av og til.'),
        ],
        'sources': [
            ('Google Business Profile Help', 'Retningslinjer for hvordan bedriften skal presenteres på Google', 'https://support.google.com/business/answer/3038177'),
            ('Google Business Profile Help', 'Om bedriftskategorier', 'https://support.google.com/business/answer/7249669'),
            ('Google Business Profile Help', 'Serviceområde for bedrifter som kjører ut til kundene', 'https://support.google.com/business/answer/9157481'),
            ('Google Business Profile Help', 'Verifisering av bedriftsprofilen', 'https://support.google.com/business/answer/7107242'),
            ('Google Business Profile Help', 'Redigere profilen og regler for beskrivelsen', 'https://support.google.com/business/answer/3039617'),
            ('Google Business Profile Help', 'Anmeldelser: be om, svare på og regler', 'https://support.google.com/business/answer/3474122'),
            ('Google Business Profile Help', 'Tips to improve your local ranking on Google', 'https://support.google.com/business/answer/7091'),
            ('Google Business Profile Help', 'Ytelsesrapporten for bedriftsprofilen', 'https://support.google.com/business/answer/9918094'),
        ],
    },
]

def words(a):
    txt = ' '.join([a['short']] + [b for _, _, b in a['sections']] + [q + ' ' + x for q, x in a['faq']])
    return len(strip_tags(txt).split())

for _a in ARTICLES:
    _a['words'] = words(_a)
    _a['minutes'] = max(1, round(_a['words'] / 200))

def build_article(a):
    path = f"/artikler/{a['slug']}/"
    url = SITE + path
    crumbs = [('Forside', '/'), ('Artikler', '/artikler/'), (a['crumb'], path)]
    graph = [
        {'@type': 'Article', '@id': url + '#artikkel', 'headline': a['headline'], 'description': a['desc'],
         'url': url, 'mainEntityOfPage': url, 'inLanguage': 'nb',
         'datePublished': a['published'], 'dateModified': a['modified'],
         'author': {'@type': 'Person', '@id': PERSON_ID, 'name': 'Krzysztof Bytniewski', 'url': SITE + '/om-meg/'},
         'publisher': {'@id': BUSINESS_ID},
         'image': SITE + '/assets/images/og-sidemakeren.jpg',
         'isPartOf': {'@id': SITE + '/#nettsted'},
         'about': [{'@type': 'Thing', 'name': x} for x in a['about']],
         'wordCount': a['words'],
         'citation': [u for _, _, u in a['sources']]},
        faq_ld(a['faq']),
        breadcrumb(crumbs),
    ]
    toc_items = [('kort-svar', 'Kort svar')] + [(i, t) for i, t, _ in a['sections']] + [('sporsmal', 'Spørsmål og svar'), ('kilder', 'Kilder')]
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc_items)
    sections = '\n'.join(f'''
        <section aria-labelledby="{i}">
          <h2 id="{i}">{t}</h2>{body}
        </section>''' for i, t, body in a['sections'])
    sources = ''.join(f'<li>{pub}: <a href="{u}">{t}</a></li>' for pub, t, u in a['sources'])
    extra = (f'\n    <meta property="article:published_time" content="{a["published"]}">'
             f'\n    <meta property="article:modified_time" content="{a["modified"]}">')
    page = head(a['title'], a['desc'], path, graph, og_title=a['h1'], og_type='article', extra_meta=extra)
    page += header('')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          {breadcrumbs_html(crumbs)}
          <p class="eyebrow">Artikkel</p>
          <h1 class="article-title">{a['h1']}</h1>
          <p class="lead">{a['lead']}</p>
          <p class="byline">Av <a href="/om-meg/">Krzysztof Bytniewski</a> · <time datetime="{a['published']}">{date_nb(a['published'])}</time> · ca. {a['minutes']} min lesetid</p>
        </div>
      </section>

      <div class="section section--bordered">
        <div class="container">
        <article class="article">
          <section class="card article-answer" aria-labelledby="kort-svar">
            <h2 id="kort-svar" class="eyebrow">Kort svar</h2>
            <p>{a['short']}</p>
          </section>

          <nav class="article-toc" aria-labelledby="toc-tittel">
            <h2 id="toc-tittel" class="eyebrow">Innhold</h2>
            <ol>{toc}</ol>
          </nav>
{sections}

          <section aria-labelledby="sporsmal">
            <h2 id="sporsmal">Spørsmål og svar</h2>
            {faq_html(a['faq'])}
          </section>

          <section class="article-sources" aria-labelledby="kilder">
            <h2 id="kilder">Kilder</h2>
            <ol>{sources}</ol>
          </section>

          <aside class="card article-author" aria-label="Om forfatteren">
            <p><strong>Krzysztof Bytniewski</strong> driver Sidemakeren fra Bogen i Ofoten og lager nettsider for bedrifter i Nord-Norge. <a href="/om-meg/">Mer om meg</a></p>
          </aside>
        </article>
        </div>
      </div>
{cta()}
    </main>
'''
    page += FOOTER
    write(f"artikler/{a['slug']}/index.html", page)

def build_articles_hub():
    path = '/artikler/'
    crumbs = [('Forside', '/'), ('Artikler', path)]
    graph = [
        {'@type': 'CollectionPage', 'name': 'Artikler', 'url': SITE + path, 'isPartOf': {'@id': SITE + '/#nettsted'},
         'about': {'@id': BUSINESS_ID},
         'hasPart': [{'@type': 'Article', '@id': f"{SITE}/artikler/{a['slug']}/#artikkel", 'headline': a['headline'],
                      'url': f"{SITE}/artikler/{a['slug']}/", 'datePublished': a['published']} for a in ARTICLES]},
        breadcrumb(crumbs),
    ]
    cards = '\n'.join(f'''            <li class="card card--link">
              <p class="note"><time datetime="{a['published']}">{date_nb(a['published'])}</time> · ca. {a['minutes']} min</p>
              <h2 class="h3"><a href="/artikler/{a['slug']}/">{a['h1']}</a></h2>
              <p>{a['card']}</p>
              <span class="text-link" aria-hidden="true">Les artikkelen</span>
            </li>''' for a in sorted(ARTICLES, key=lambda x: x['published'], reverse=True))
    page = head('Artikler om nettsider, Google og AI | Sidemakeren',
                'Praktiske artikler for bedrifter i Nord-Norge om nettsider, lokal synlighet på Google og hvordan du blir anbefalt av AI-assistenter.',
                path, graph)
    page += header('')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          {breadcrumbs_html(crumbs)}
          <p class="eyebrow">Artikler</p>
          <h1>Artikler om nettsider og synlighet</h1>
          <p class="lead">Korte, praktiske svar på det bedrifter i Nord-Norge lurer på om nettsider, Google og AI. Med kilder, uten fagprat.</p>
        </div>
      </section>

      <section class="section section--bordered" aria-label="Artikler">
        <div class="container">
          <ul class="grid grid--2">
{cards}
          </ul>
        </div>
      </section>
{cta()}
    </main>
'''
    page += FOOTER
    write('artikler/index.html', page)

def build_articles():
    build_articles_hub()
    for a in ARTICLES:
        build_article(a)

# ---------------------------------------------------------------- LAG OG FORENINGER (gratis)
# Vilkår avtalt 02.12.2026: bidrag til lokalsamfunnet (ikke oppgitt antall per år), lokalt,
# foreningen betaler domenet, lenke i bunnteksten, små endringer et par ganger i året.
# Første prosjekt: Polsk forening i Narvik (Związek Polaków w Narwiku).
FRIVILLIG_FAQ = [
    ('Er det virkelig gratis?',
     'Ja. Jeg tar ikke betalt for å lage nettsiden eller for hostingen. Foreningen betaler bare domenet og eventuell e-post.'),
    ('Hvorfor gjør du dette?',
     'Lag og foreninger gjør en stor jobb for nærmiljøet, ofte på dugnad. Dette er mitt bidrag til lokalsamfunnet i Ofoten. Samtidig får jeg vist fram arbeidet mitt lokalt, og derfor ber jeg om en liten lenke i bunnteksten.'),
    ('Hvem eier nettsiden?',
     'Foreningen. Domenet registreres på dere, og vil dere flytte nettsiden senere, får dere med dere filene, tekstene og bildene.'),
    ('Kan alle foreninger få gratis nettside?',
     'Ordningen gjelder frivillige lag og foreninger uten fortjeneste i Ofoten og omegn. Jeg tar inn nye prosjekter når jeg har kapasitet, så det kan bli litt ventetid.'),
    ('Kan vi få endringer etter lansering?',
     'Ja. Små endringer et par ganger i året er med. Trenger dere mer enn det, avtaler vi det på forhånd.'),
]

def build_frivillig():
    path = '/frivillig/'
    crumbs = [('Forside', '/'), ('Lag og foreninger', path)]
    desc = 'Som et bidrag til lokalsamfunnet lager Sidemakeren gratis nettside for frivillige lag og foreninger i Ofoten og omegn. Dette er med, og slik søker dere.'
    graph = [
        {'@type': 'Service', '@id': SITE + path + '#tjeneste', 'name': 'Gratis nettside for lag og foreninger',
         'serviceType': 'Nettside for frivillige organisasjoner', 'provider': {'@id': BUSINESS_ID},
         'areaServed': BUSINESS['areaServed'],
         'audience': {'@type': 'Audience', 'audienceType': 'Frivillige lag og foreninger'},
         'description': desc, 'url': SITE + path,
         'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'NOK',
                    'description': 'Nettside og hosting uten kostnad. Foreningen betaler domenet.'}},
        faq_ld(FRIVILLIG_FAQ),
        breadcrumb(crumbs),
    ]
    page = head('Gratis nettside for lag og foreninger | Sidemakeren', desc, path, graph)
    page += header('')
    page += f'''
    <main id="innhold">
      <section class="page-hero">
        <div class="container">
          {breadcrumbs_html(crumbs)}
          <p class="eyebrow">Lag og foreninger</p>
          <h1>Gratis nettside for lag og foreninger</h1>
          <p class="lead">Lag og foreninger gjør en stor jobb for nærmiljøet, ofte på dugnad. Som mitt bidrag til lokalsamfunnet lager jeg gratis nettside for frivillige lag og foreninger i Ofoten og omegn: en rask og enkel nettside, bygget for å bli funnet på Google og i AI – uten månedspris.</p>
          <div class="button-row">
            <a class="button button--primary" href="/kontakt/">Søk om nettside</a>
            <a class="button button--ghost" href="#vilkar">Se vilkårene</a>
          </div>
        </div>
      </section>

      <section class="section section--bordered" aria-labelledby="hvem">
        <div class="container golden">
          <div class="stack">
            <p class="eyebrow">Hvem kan søke?</p>
            <h2 id="hvem">For lag som gjør noe for nærmiljøet</h2>
            <p>Idrettslag, kor og korps, velforeninger, kulturforeninger, foreldreutvalg og innvandrerforeninger har ofte ingen budsjett til nettside – men folk må likevel finne dem. En enkel nettside gjør det lettere å få nye medlemmer, frivillige og sponsorer.</p>
          </div>
          <ul class="check-list">
            <li>Frivillig lag eller forening uten fortjeneste</li>
            <li>Holder til i Ofoten, Narvik, Evenes, Harstad eller omegn</li>
            <li>Trenger en enkel nettside: hvem dere er, hva dere gjør og hvordan man blir med</li>
          </ul>
        </div>
      </section>

      <section class="section section--muted" aria-labelledby="vilkar">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow">Vilkår</p>
            <h2 id="vilkar">Dette er med – og dette ber jeg om</h2>
          </div>
          <ul class="grid grid--3">
            <li class="card">
              <h3>Dette er med</h3>
              <ul class="check-list">
                <li>Nettside på én eller noen få sider, tilpasset mobil</li>
                <li>Tekster som vi skriver sammen</li>
                <li>Kontaktskjema</li>
                <li>SEO-struktur og strukturert data for Google og AI</li>
                <li>Hosting uten kostnad</li>
                <li>Små endringer et par ganger i året</li>
              </ul>
            </li>
            <li class="card">
              <h3>Dette dekker foreningen</h3>
              <ul class="check-list">
                <li>Domenet, registrert på foreningen</li>
                <li>E-post, hvis dere ønsker det</li>
              </ul>
            </li>
            <li class="card card--accent">
              <h3>Dette ber jeg om</h3>
              <ul class="check-list">
                <li>En liten lenke i bunnteksten: «Nettside: Sidemakeren»</li>
                <li>At jeg kan vise nettsiden som eksempel på sidemakeren.no</li>
              </ul>
            </li>
          </ul>
          <p class="section-note">Jeg tar inn nye prosjekter når jeg har kapasitet, så det kan bli litt ventetid.</p>
        </div>
      </section>

      <section class="section" aria-labelledby="forste">
        <div class="container golden">
          <div class="stack">
            <p class="eyebrow">Første prosjekt</p>
            <h2 id="forste">Polsk forening i Narvik</h2>
            <p>Den polske foreningen i Narvik er den første som får nettside gjennom ordningen. Foreningen samler polakker og alle som er interessert i polsk kultur, og tar vare på minnesteder knyttet til kampene om Narvik. Nettsiden er under arbeid.</p>
            <figure class="project-shot">
              {picture('prosjekt-polsk-forening-narvik', 'Forsiden til nettsiden for Polsk forening i Narvik', [640, 1280], '(min-width: 60em) 36rem, 100vw', 1280, 800)}
            </figure>
          </div>
          <div class="stack">
            <h3>Slik søker dere</h3>
            <p>Send en kort melding via kontaktskjemaet og velg «Gratis nettside for lag eller forening». Skriv hva foreningen heter, hva dere driver med og hva nettsiden skal brukes til.</p>
            <div class="button-row">
              <a class="button button--primary" href="/kontakt/">Søk om nettside</a>
            </div>
          </div>
        </div>
      </section>

      <section class="section section--bordered" aria-labelledby="sporsmal">
        <div class="container golden golden--reverse">
          <div class="stack">
            <p class="eyebrow">Spørsmål og svar</p>
            <h2 id="sporsmal">Det foreninger lurer på</h2>
          </div>
          {faq_html(FRIVILLIG_FAQ)}
        </div>
      </section>
    </main>
'''
    page += FOOTER
    write('frivillig/index.html', page)

def build_sitemap():
    paths = ['/', '/tjenester/', '/bransjer/', '/bransjer/bygg/', '/bransjer/renhold/', '/bransjer/bilverksted/', '/bransjer/hytteutleie/',
             '/artikler/'] + [f"/artikler/{a['slug']}/" for a in ARTICLES] + ['/frivillig/', '/prosjekter/', '/om-meg/', '/kontakt/', '/personvern/']
    urls = '\n'.join(f'  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{UPDATED}</lastmod>\n  </url>' for p in paths)
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')

build_home(); build_services(); build_industries(); build_articles(); build_frivillig(); build_projects(); build_about(); build_contact()
build_thanks(); build_privacy(); build_404(); build_sitemap()
