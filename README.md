# Azul Bay Cafe — Digital Menu

A single-file, mobile-first menu page. No build step, no dependencies — just `index.html`.

**Live:** https://error-code22.github.io/azul-bay-menu/

## Design

Colours follow the Azul Bay logo:

| Token       | Value     | Used for                          |
|-------------|-----------|-----------------------------------|
| `--navy`    | `#14265c` | Wordmark, dish names, prices      |
| `--sky`     | `#2f8fd6` | Wave mark, search focus, buttons  |
| `--sun`     | `#f7c33f` | Sun mark, category dots           |
| `--bg`      | `#f2f8fd` | Page background (light mode)      |

All of these live at the top of the `<style>` block — change one value and the whole page follows.

The whole menu is displayed in one continuous scroll, grouped by category. There are no filter
buttons; the search box is the only control (press `/` to jump to it, `Esc` to clear).

## Updating the menu

Everything lives in the `MENU` array inside `index.html`:

```js
{ category: "Beef", name: "Beef + Rice", price: 280, note: "", available: true },
```

| Field       | Meaning                                                         |
|-------------|-----------------------------------------------------------------|
| `category`  | Groups the item under a heading. New values create new sections. |
| `name`      | Dish name shown to the guest.                                   |
| `price`     | Number only, no commas. Shown as `280/=` and grouped by 1,000.   |
| `note`      | Small grey line under the name (e.g. "Served with 2 ugali").     |
| `available` | Set to `false` to grey it out and show **Sold Out**.             |

Then:

```powershell
cd C:\src\azul-bay-menu
git add -A
git commit -m "Update prices"
git push
```

GitHub Pages redeploys automatically in about a minute.

## Swapping in the real logo image

The header currently uses an inline SVG (sun + waves + bird) plus a text wordmark, so the page
loads with zero image requests. To use the actual logo:

1. Save the logo as `logo.png` next to `index.html`.
2. Replace the `<svg class="mark">…</svg>` block with:
   `<img class="mark" src="logo.png" alt="Azul Bay Cafe" width="160" height="75" />`

## To confirm

- **Plain Chapati** is listed at **30/=** (page 1 of the notes) but **40/=** on the other page.
  Edit the `price` in the Extras section once confirmed.
