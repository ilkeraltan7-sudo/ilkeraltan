# İlker Altan

Personal site for İlker Altan, volleyball coach. One static page: HTML, CSS and JavaScript. Turkish by default, with an English toggle. No build step and no backend.

The copy uses only confirmed facts. Empty sections are marked in the page and listed below so they can be filled later without inventing trophies, dates or quotes.

## Preview locally

From this folder:

```bash
python3 -m http.server 8765
```

Open http://localhost:8765 . The language buttons are TR and EN. The choice is remembered in this browser under the key `ilker-altan-lang`. With JavaScript off, the page stays in Turkish.

Check that the Turkish text and the script still match:

```bash
python3 scripts/check_content.py
```

## Deploy

The site is the repository root. There is no install and no build command.

### GitHub Pages

1. Push the files to a public GitHub repository (a project site or a user site).
2. In the repository settings, open Pages and deploy from branch `main`, folder `/ (root)`.
3. `.nojekyll` is already in the root so asset folders are published as-is.
4. The live address is https://ilkeraltan7-sudo.github.io/ilkeraltan/ . Canonical and social image tags in `index.html` already point there.

### Vercel

Import the git repository. Framework preset: Other. Leave the build command empty. Output directory: the repository root.

### Netlify

Connect the repository, or drag this folder into Netlify Drop. Publish directory: the repository root. Build command: none.

## Edit the words

Turkish is in `index.html` (so the page works before JavaScript runs). The same Turkish strings, and every English string, are in `js/main.js`. Change both, then run `python3 scripts/check_content.py`.

Search the project for `TODO(` and `data-todo` when filling a gap.

## Placeholders

These are empty on purpose. On the public page the empty blocks stay in the HTML with the `hidden` attribute, so the live site reads as a finished page. Remove `hidden` when the facts are filled. Do not invent the missing facts.

| Topic | Where to fill it |
| --- | --- |
| Personal motto | Live line, written when he asked: “Sayıyı gör. Oyunu oku.” Replace `motto.body` if he wants different words. |
| U21 statistician | Team name, country if any, and years. `data-todo="u21"`. |
| Month-level dates | Year ranges are printed as given. The only confirmed month is August 2025 (THY). Some ranges overlap: national team 2016–2023, Tokat Belediye Plevne 2019–2022, Al Ain 2022–2024. |
| Education | Profile, `data-todo="education"`. |
| Languages | Profile, `data-todo="languages"`. |
| Trophies and moments | `data-todo="trophies"`. Confirmed titles only. |
| Gallery | `data-todo="gallery"`. Add files under `img/gallery/`. The two portraits already in `img/` are the hero and profile photos. |
| People | `data-todo="people-coaches"` and `data-todo="people-players"`. Davide Mazzanti is already named as THY head coach in the profile. |
| Interviews and press | `data-todo="press"`. Title, outlet, date and URL. |
| PDF CV | `data-todo="cv-pdf"`. Save the file as `cv/ilker-altan.pdf` and replace the disabled button. |
| Public site URL | Set to https://ilkeraltan7-sudo.github.io/ilkeraltan/ |
| Email or phone | `TODO(contact)` in the footer, only if he wants them public. |

Leagues, divisions and head coaches of past teams are omitted because they were not provided.

## Photos and type

- `img/portrait.webp` — hero portrait
- `img/profile.webp` — profile photograph
- `img/og.webp` — social preview (1200×630)
- `img/apple-touch.png` — home-screen icon

The photographs were re-encoded as WebP and camera metadata was dropped. The hero photo shows him in a club polo; the site does not redraw that crest or any other club logo.

Syne and Outfit are under the SIL Open Font License. See `fonts/syne-OFL.txt` and `fonts/outfit-OFL.txt`.

## Links on the page

- Volleybox: https://women.volleybox.net/tr/ilker-altan-p47504
- Instagram: https://instagram.com/ilkeraltan7
- LinkedIn: https://linkedin.com/in/ilker-altan-51354b149
- VolleyZones: https://volleyzones.com
