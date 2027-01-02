# Steak Buddy

The cheapest beef in Edmonton this week, from grocery flyers and local butchers.

**Prices are flyer-advertised. Confirm in store.**

## What's here

| File | What it does |
|---|---|
| `index.html` | The whole app. Open it in any browser. |
| `prices-backup.csv` | Copy of the price sheet, saved every evening. Used when a phone can't reach the sheet. |
| `manifest.webmanifest`, `sw.js`, `icon*` | Optional extras so phones can install it as an app. `index.html` works without them. |

## Updating prices

Open `index.html` in a text editor and find the block that starts with
`<script id="DATA"`. Each deal is one line:

```json
{"chain":"safeway","cut":"round","item":"Inside round marinating steak","price":6.99,"unit":"lb","start":"2026-11-26","end":"2026-12-02"}
```

- `unit` is `lb`, `kg` or `pkg`. For `pkg`, add `"pkgKg": 0.85` (the package weight in kg).
- `start` and `end` are the first and last day the price is valid. Expired deals hide themselves.
- `chain` must match a key under `chains`; `cut` must match a key under `cuts`.
- Set `"membership": true` on a chain to flag it as a membership/wholesale store.

Change `updated` and `refresh` at the top of the block when you refresh.

## Your own price reports

Reports you add in the app stay in your browser (localStorage). Use
**Export JSON** to back them up and **Import JSON** to restore them. They are
never sent anywhere and never belong in this repository.

## Credits

Map: [Leaflet](https://leafletjs.com) with © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors.
Store locations from OpenStreetMap. Flyer prices read from flipp.com.
