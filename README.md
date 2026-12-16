# Erika Gelić – portfolio

Statična stranica na dva jezika, bez frameworka i ovisnosti.

- Engleski (glavni): `index.html` + `case-study/*.html`
- Hrvatski: `hr/index.html` + `hr/case-study/*.html`
- Stil: `assets/styles.css` (tokeni boja, tipografije i razmaka na vrhu datoteke)
- Ponašanje: `assets/main.js` (diskretno pojavljivanje pri skrolanju, tipka → otvara sljedeći projekt)

## Mijenjanje sadržaja
1. Projekti: `scripts/projects.json` (EN) i `scripts/projects.hr.json` (HR). Redoslijed u datoteci = redoslijed na početnoj.
2. Hero, O meni, iskustvo, obrazovanje, kontakt: rječnik `UI` u `scripts/build.py`.
3. Email, LinkedIn i CV: `SITE` na vrhu `scripts/build.py`. CV je `assets/cv/Erika-Gelic-CV.pdf`.
4. Pokreni `python3 scripts/build.py`.

Generirani HTML ne mijenjaj ručno, sljedeći build ga pregazi.

### Struktura projekta u JSON-u
- `title`, `category`, `home` (jedna rečenica za početnu), `cover.src` (jedina slika projekta na početnoj)
- `summary` – kratak uvod na stranici projekta; `info` – parovi [oznaka, vrijednost]
- `challenge` – dva odlomka: [izazov, moj pristup]
- `gallery` – finalni ekrani redom (`src`, `alt`); prikazuju se jedan ispod drugog, bez teksta
- `secondary: true` – projekt ide u "Other work" (samo tekstualni red, bez slike)

Stariji, detaljniji sadržaj (istraživanje, wireframeovi, odluke) sačuvan je u `scripts/archive/`.

Slike stavi u `assets/images/<projekt>/` (WebP, ~1800 px širine). Ne objavljuj interne dizajne banke bez odobrenja.

`scripts/hero_art.svg` je stara interaktivna ilustracija, trenutačno se ne koristi.

## Lokalni pregled
```bash
python3 -m http.server 8000
```
pa otvori http://localhost:8000

## Objava
Cijelu mapu objavi na Vercelu. `vercel.json` uključuje čiste URL-ove (`/case-study/zrnce`).
