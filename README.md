# Sidemakeren – sidemakeren.no

Strona firmowa Sidemakeren: „Nettsider som blir funnet på Google og i AI. For bedrifter i Nord-Norge.”

Czysty HTML i CSS, minimum JavaScriptu (menu mobilne i przełącznik motywu). Bez frameworków. Hosting: Netlify, bez kroku budowania po stronie Netlify – w repo leżą gotowe pliki HTML.

**Strony HTML generuje skrypt `_build/build.py`** (Python 3, bez zależności). Teksty, ceny, FAQ, strony branżowe i artykuły zmieniasz w nim, a potem budujesz:

```bash
python3 _build/build.py .
```

Nie edytuj plików HTML ręcznie – następne budowanie je nadpisze. `assets/`, `robots.txt`, `llms.txt` i `netlify.toml` są zwykłymi plikami i edytujesz je bezpośrednio. Kontrola HTML: `npx html-validate -c _build/htmlvalidate.json "**/*.html"`.

## Struktura

```text
/
├── index.html              Forside
├── tjenester/index.html    Fra-pris, hosting og serviceavtale, sammenligning over tre år (Service + FAQPage)
├── bransjer/               Oversikt + bygg, renhold, bilverksted, hytteutleie
├── artikler/               Oversikt + artikler (Article + FAQPage, kilder)
├── prosjekter/index.html   Kundeprosjekter og eksempelsider
├── om-meg/index.html       Om Krzysztof (Person)
├── kontakt/index.html      Netlify-skjema + kontaktinfo
├── takk/index.html         Etter innsendt skjema (noindex)
├── personvern/index.html   Personvernerklæring
├── 404.html
├── robots.txt              Wszystkie boty, także AI, mają dostęp
├── sitemap.xml
├── llms.txt                Skrót oferty dla asystentów AI
├── _build/                 Generator stron (build.py) – zablokowany w netlify.toml
├── netlify.toml            Przekierowania 301 i nagłówki
├── favicon.ico, apple-touch-icon.png
└── assets/
    ├── css/styles.css      Tokeny: złoty podział (typografia) + Fibonacci (odstępy)
    ├── js/main.js          Menu mobilne + motyw jasny/ciemny
    ├── fonts/              Outfit (zmienna grubość, tylko latin, 32 KB) + licencja OFL
    └── images/             WebP w kilku szerokościach (srcset), og-sidemakeren.jpg,
                            sidemakeren-logo.svg / -hvit.svg (logo: S ze złotego podziału + „sidemakeren.” w Outfit 600)
```

Adresy URL to katalogi (`/tjenester/`), więc ścieżki do zasobów są bezwzględne (`/assets/...`). Lokalnie otwieraj przez serwer, nie przez `file://`:

```bash
npx serve .
# albo
python3 -m http.server 8000
```

## Gdzie co zmieniać

- **Teksty**: w `_build/build.py` (stałe na górze: telefon, e-mail, nr org.; listy `HOME_FAQ`, `SERVICES_FAQ`, `INDUSTRY_PAGES`, `ARTICLES`, `COMPARE`). Nagłówek i stopka są wspólne dla wszystkich stron.
- **Ceny**: model jednorazowy, bez abonamentu. Strona od 10 000 kr (płatne raz, do 5 podstron), hosting 1 790 kr/rok, serviceavtale 490 kr/mies. (opcjonalna), zmiany bez umowy 850 kr/godz. (min. 30 minut), tilleggsløsninger od 19 900 kr. Bez „eks. mva”: zdanie o mva jest w jednej stałej `MVA_NOTE`. Wszystkie kwoty są w stałych `PRICE_*` na górze `_build/build.py` (sumy na pierwszy rok i na 3 lata liczą się same), oferty w JSON-LD w `OFFERS`. Po zmianie cen popraw też `llms.txt`.
- **Kolory, odstępy, typografia**: zmienne na początku `assets/css/styles.css`. Akcent z logo: `#4A6B4F` (tekst w ciemnym motywie `#8FB894`).
- **Fonty**: nagłówki, ceny i pytania FAQ w Outfit (ten sam krój co w logo), tekst ciągły w Inter/fontach systemowych. Outfit jest hostowany na własnej domenie (bez Google Fonts) i wczytywany z wyprzedzeniem (`preload`). `Outfit Fallback` w CSS ma dopasowane wymiary, żeby nagłówki nie przeskakiwały przy ładowaniu.
- **Logo**: w nagłówku i stopce jest wklejone jako SVG (znak S + napis zamieniony na ścieżki, więc nie trzeba ładować fontu). S i kropka mają kolor akcentu (#4A6B4F, w ciemnym motywie #8FB894), ustawiany w CSS przez `.brand__s` i `.brand__dot`. Pliki do użytku poza stroną (Google Business Profile, faktury, LinkedIn): `assets/images/sidemakeren-logo.svg` (zielone S), `sidemakeren-logo-hvit.svg` (na ciemne tło), `sidemakeren-logo-svart-s.svg` (czarne S, gdy kolor nie wchodzi w grę, np. pieczątka).
- **Dane schema.org**: bloki `<script type="application/ld+json">` w `<head>` każdej strony. Treść FAQ w JSON-LD musi być identyczna z widocznym tekstem.

## Przed publikacją

1. Załóż skrzynkę `kontakt@sidemakeren.no` (albo zamień adres we wszystkich plikach).
2. Netlify → Site configuration → Domain management: dodaj `sidemakeren.no` jako domenę główną, a `nordtech.as` i `www.nordtech.as` jako aliasy. Dopiero wtedy działają przekierowania 301 z `netlify.toml`.
3. Netlify → Forms: włącz wykrywanie formularzy i powiadomienia e-mail dla formularza `kontakt`.
4. Sprawdź, czy nazwa prawna w stopce i w `personvern/index.html` (`NORDTech Krzysztof Bytniewski`, org.nr 937 309 295) zgadza się z wpisem w Brønnøysundregistrene.
5. Google Search Console: dodaj `sidemakeren.no`, wyślij `sitemap.xml`, a dla `nordtech.as` użyj narzędzia „Zmiana adresu”.
6. Zaktualizuj Google Business Profile, Proff, Gulesider, 1881 i LinkedIn: ta sama nazwa, telefon i adres URL.

## Marki pod NORDTech

Sidemakeren to marka (nie osobna firma) pod ENK NORDTech Krzysztof Bytniewski. Pod tym samym ENK działają też marka handyman/remonty i wynajem aut. Każda strona marki musi pokazywać nazwę firmy i nr org. (tu: stopka), a w schema.org wskazywać tę samą firmę (`parentOrganization` → `#nordtech`, ten sam `identifier`).

## Przekierowania 301

| Stary adres | Nowy adres |
| --- | --- |
| nordtech.as/* | sidemakeren.no/* (ta sama ścieżka) |
| /tjenester.html, /pakke.html, /pakke | /tjenester/ |
| /portfolio.html, /portfolio, /work.html | /prosjekter/ |
| /om.html, /om, /about.html | /om-meg/ |
| /kontakt.html, /contact.html | /kontakt/ |
