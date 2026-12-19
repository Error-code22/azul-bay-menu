# Azul Bay Cafe — Online Menu & Hardcopy

- **Online menu:** https://error-code22.github.io/azul-bay-menu/
- **Printable PDF (2 pages, A4 portrait, double-sided):** https://error-code22.github.io/azul-bay-menu/menu.pdf
- **Landscape one-page PDF (A4):** https://error-code22.github.io/azul-bay-menu/menu-landscape.pdf
- **Editable Word version (A4 landscape):** https://error-code22.github.io/azul-bay-menu/menu-landscape.docx

Everything is driven by one data file, `menu.js`.

## Files

| File                  | What it is                                                          |
|-----------------------|---------------------------------------------------------------------|
| `menu.js`             | **All prices and dishes** — `MENU` (food) and `DRINKS`              |
| `index.html`          | Online menu — white/pale-blue background, dark blue text, phone-first |
| `print.html`          | Hardcopy source — A4, 2 pages (open in a browser and press Print)   |
| `menu.pdf`            | Ready-to-print PDF generated from `print.html` (2 pages, portrait)  |
| `build_docx.py`       | Builds the landscape Word file from `menu.js` + `logo.png` + `qr.png` |
| `menu-landscape.docx` | Editable Word menu — **A4 landscape, 1 page**, front + back side by side |
| `menu-landscape.pdf`  | PDF exported from `menu-landscape.docx` (1 page, A4 landscape)      |
| `logo.png`            | Header logo (725×340)                                               |
| `qr.png`              | QR code printed on page 1 (front), next to the drinks          |

## Hardcopy (2 pages, A4, double-sided)

- **Page 1 — front:** logo, "Menu", *Delicious Food • Great Drinks*, **Hot & Cold Drinks**
  (Coffee, Soda), the **QR code** with "Scan for our online menu", then "Welcome · Karibu" and
  the phone numbers over a pale-blue wave along the bottom.
- **Page 2 — back:** **Food Menu** in two columns (all dishes) with a small footer line
  (prices in KES, sold-out note, phone numbers).

Print `menu.pdf` on A4, **double-sided, flip on long edge, 100% scale** (not "fit to page").
Best at a print shop for full colour. Printing as *2 pages per sheet, double-sided* gives an
A5 booklet sheet instead.

### Regenerating `menu.pdf` after editing `menu.js`

```powershell
cd C:\src\azul-bay-menu
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu `
  --no-pdf-header-footer --print-to-pdf="C:\src\azul-bay-menu\menu.pdf" `
  "file:///C:/src/azul-bay-menu/print.html"
git add -A; git commit -m "Update menu"; git push
```

(You can also just open `print.html` in Chrome → **Print / Save as PDF**.)

## Landscape one-page version (Word + PDF)

`menu-landscape.docx` is a single **A4 landscape** page holding both portrait pages side by side:

- **Left half — front:** logo, "MENU", *Delicious Food • Great Drinks*, **Hot & Cold Drinks**
  (Coffee, Soda), the QR code + "Scan for our online menu" and the "Welcome · Karibu" footer.
- **Right half — back:** **Food Menu** header with small logo, all dishes in two columns and
  the small footer line.

It is real, editable Word text (not an image): dotted-leader tab stops for dish → price,
borderless tables for the two halves and the two food columns. It needs **python-docx**
(`pip install python-docx`) and Microsoft Word (for the PDF export).

### Regenerating the landscape Word + PDF

1. Edit `menu.js`, then build the Word file:

   ```powershell
   cd C:\src\azul-bay-menu
   python build_docx.py
   ```

2. Export it to PDF with Word (adjust sizes/spacing in `build_docx.py` if text no longer fits
   on one page after adding many items):

   ```powershell
   $word = New-Object -ComObject Word.Application
   $word.Visible = $false
   $doc = $word.Documents.Open("C:\src\azul-bay-menu\menu-landscape.docx", $false, $true, $false)
   $doc.SaveAs2("C:\src\azul-bay-menu\menu-landscape.pdf", 17)   # 17 = PDF
   $doc.Close($false); $word.Quit()
   ```

3. Commit and push:

   ```powershell
   git add -A; git commit -m "Update landscape menu"; git push
   ```

If Word is already open with another document, close it first so the automation runs cleanly.
The layout targets one A4 landscape page (297×210 mm); after regenerating, check that Word
reports **1 page** (`$doc.ComputeStatistics(2)`).

## Design

**Online menu** — light background, dark blue text, colours taken from the logo:

| Token    | Value     | Used for                                   |
|----------|-----------|--------------------------------------------|
| `--navy` | `#14265c` | Dish names, prices, category headers       |
| `--sky`  | `#2f8fd6` | Links, focus outline                       |
| `--sun`  | `#f7c33f` | Category dots                              |
| `--bg`   | `#f2f8fd` | Pale-blue page background with white paper feel |

Category headers (BEEF, FISH, BEANS & NDENGU …) are **larger and bolder** (1.06rem, weight 800,
uppercase, dark blue) than the dish names (0.95rem, weight 500). Layout is a classic printed
menu: dotted leader between dish and price, no cards or buttons, no search bar.

**Hardcopy** — white paper, navy `#14265c` + gold `#f7c33f`, framed border and a pale wave on
the front; category headers are also larger and bolder (16pt on the front, 10.8pt on the back)
than the dishes under them.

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

## Current menu notes

**Beans & Ndengu** (updated by the owner):

- Plain Beans 60/= · Beans + 1 Chapati 100/= · Beans + Rice 110/=
- Plain Ndengu 40/= · Ndengu + 1 Chapati 80/= · Ndengu + Rice 90/=
- The old "Beans/Ndengu + 2 Chapati 100/=" line was dropped when the section was split into
  separate Beans and Ndengu items.

**Extras:** Plain Chapati 40/= (confirmed by owner; replaces the old 30/=) · Plain Rice 50/=.

**Drinks** (from the owner's handwritten drinks note — "Kofi" = coffee):

- Coffee: White Coffee 100/=, Black Coffee 50/=
- Soda: 300 ml 40/=, 200 ml 25/=, 500 ml 70/=

The old laminated menu's Tea, Special Tea/Herbal, Uji and Cassava were replaced by this note.
Add them back to `DRINKS` in `menu.js` if they are still sold.

The QR caption says "Scan for our online menu" — that assumes `qr.png` points to
https://error-code22.github.io/azul-bay-menu/. Replace `qr.png` if the code should point elsewhere.
