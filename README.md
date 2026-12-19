# Azul Bay Cafe — Online Menu & Hardcopy

- **Online menu:** https://error-code22.github.io/azul-bay-menu/
- **Printable PDF:** https://error-code22.github.io/azul-bay-menu/menu.pdf

No build step, no dependencies. Everything is driven by one data file, `menu.js`.

## Files

| File         | What it is                                                          |
|--------------|---------------------------------------------------------------------|
| `menu.js`    | **All prices and dishes** — `MENU` (food) and `DRINKS`              |
| `index.html` | Online menu — dark navy theme, phone-first, no buttons or search    |
| `print.html` | Hardcopy source — A4, 2 pages (open in a browser and press Print)   |
| `menu.pdf`   | Ready-to-print PDF generated from `print.html`                      |
| `logo.png`   | Header logo (725×340)                                               |
| `qr.png`     | QR code printed at the bottom of the back page                      |

## Hardcopy (2 pages, A4, double-sided)

- **Page 1 — front:** logo, "Menu", *Delicious Food • Great Drinks*, **Hot & Cold Drinks**
  (Coffee, Tea, Local Favourites, Cold Drinks), "Welcome · Karibu" and the phone numbers.
- **Page 2 — back:** **Food Menu** in two columns (all 35 dishes) and the QR code at the bottom
  with "Scan for our online menu".

Print `menu.pdf` on A4, **double-sided, flip on long edge, 100% scale** (not "fit to page").
Best at a print shop for full colour. Printing as *2 pages per sheet, double-sided* gives an
A5 booklet sheet instead.

The hardcopy deliberately stays **light (white paper, navy ink)** so it prints cleanly and cheaply;
only the online menu uses the dark navy background.

### Regenerating `menu.pdf` after editing `menu.js`

```powershell
cd C:\src\azul-bay-menu
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu `
  --no-pdf-header-footer --print-to-pdf="C:\src\azul-bay-menu\menu.pdf" `
  "file:///C:/src/azul-bay-menu/print.html"
git add -A; git commit -m "Update menu"; git push
```

(You can also just open `print.html` in Chrome → **Print / Save as PDF**.)

## Design

**Online menu** — colours taken from the logo:

| Token    | Value     | Used for                                   |
|----------|-----------|--------------------------------------------|
| `--bg`   | `#0c1a3a` | Deep navy page background                  |
| `--sky`  | `#57b0ea` | Links, focus outline                       |
| `--sun`  | `#f7c33f` | Prices, category dots                      |
| text     | `#eef4fd` | Dish names; category headers are pure white|

Category headers (BEEF, FISH, BEANS & NDENGU …) are **larger and bolder** (1.06rem, weight 800,
uppercase) than the dish names (0.95rem, weight 500). Layout is a classic printed menu: dotted
leader between dish and price, no cards or buttons.

**Hardcopy** — white paper, navy `#14265c` + gold `#f7c33f`, framed border; category headers are
also larger and bolder (14pt on the front, 10.8pt on the back) than the dishes under them.

## Updating prices

Edit `menu.js`:

```js
{ category: "Extras", name: "Plain Chapati", price: 40, note: "", available: true },
```

| Field       | Meaning                                                          |
|-------------|------------------------------------------------------------------|
| `category`  | Groups the item under a heading. New values create new sections.  |
| `name`      | Dish name shown to the guest.                                    |
| `price`     | Number only, no commas. Shown as `280/=` and grouped by 1,000.    |
| `note`      | Small grey line under the name (e.g. "Served with 2 ugali").      |
| `available` | Set to `false` to grey it out and show **Sold Out**.              |

Then commit, push, and regenerate the PDF if the hardcopy should change too.

## Current confirmed prices

- **Plain Chapati — 40/=** (confirmed by owner; replaces the old 30/=)
- **Beans & Ndengu section** (updated by owner):
  - Plain Beans 60/= · Beans + 1 Chapati 100/= · Beans + Rice 110/=
  - Plain Ndengu 40/= · Ndengu + 1 Chapati 80/= · Ndengu + Rice 90/=
- The old "Beans/Ndengu + 2 Chapati 100/=" line was dropped when the section was split into
  separate Beans and Ndengu items.

## Notes on the drinks data

`DRINKS` uses the prices from the old laminated menu (no updated drink prices were given):

- Coffee: White 100/=, Black 50/=
- Tea: With Milk Small Mug 30/=, Big Mug 50/=; Special Tea/Herbal White 80/=, Black 50/=
- Local Favourites: Uji 30/=, Cassava 30/=
- Cold Drinks: Soda 70/=

The old menu also listed *Nyoyo Githeri 80* and *Chapati 30* under Local Favourites. They were left
off the drinks page because Githeri and Chapati now appear on the food page at the current prices
(Githeri Plain 100/=, Plain Chapati 40/=). Add them to `DRINKS` if you want them on the front too.

The QR caption says "Scan for our online menu" — that assumes `qr.png` points to
https://error-code22.github.io/azul-bay-menu/. Replace `qr.png` if the code should point elsewhere.
