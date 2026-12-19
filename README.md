# Azul Bay Hotel — Digital Menu

A single-file, mobile-first menu page. No build step, no dependencies — just `index.html`.

## Publish on GitHub Pages

1. Create a repo (e.g. `azul-bay-menu`) on GitHub.
2. Upload `index.html` to the **root** of the repo (drag-and-drop works).
3. Repo → **Settings → Pages** → *Source*: **Deploy from a branch** → Branch: `main`, folder: `/ (root)` → **Save**.
4. Wait ~1 minute. Your menu is live at:
   `https://<your-username>.github.io/azul-bay-menu/`

To use a custom domain, add it under Settings → Pages → Custom domain.

## Updating the menu

Everything lives in the `MENU` array inside `index.html`:

```js
{ category: "Beef", name: "Beef + Rice", price: 280, note: "", available: true },
```

| Field       | Meaning                                                        |
|-------------|----------------------------------------------------------------|
| `category`  | Groups the item under a heading. New values create new groups.  |
| `name`      | Dish name shown to the guest.                                  |
| `price`     | Number only, no commas. Shown as `280/=` and grouped by 1,000.  |
| `note`      | Small grey line under the name (e.g. "Served with 2 ugali").    |
| `available` | Set to `false` to grey it out and show **Sold Out**.            |

Commit and push — GitHub Pages redeploys automatically in about a minute.

## Tips

- Search matches the dish name, category, and note, and handles multiple words.
- Press `/` anywhere to jump into the search box; `Esc` clears it.
- Printing (Ctrl+P) always prints the full menu, never a filtered view.
- Categories are generated from the data — add or remove a `category` and the chip row updates itself.

## To confirm

- **Plain Chapati** is listed at **30/=** (page 1 of the notes) but **40/=** on the other page.
  Edit the `price` in the Extras group once confirmed.
