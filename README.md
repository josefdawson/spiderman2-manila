# Spider-Man 2: Manila Edition (Web App)

A browser-based 3D Spider-Man-inspired game set in Manila (single-page web app / PWA-ready).

## Run locally

Because this is a web app (and service workers require HTTP), run it with a local web server:

### Option 1 (Python)
```bash
cd spiderman-ph
python -m http.server 8080
```
Then open: http://localhost:8080

### Option 2 (Node)
```bash
npx serve spiderman-ph
```

You can also open `index.html` directly for quick testing, but PWA install/service worker may not work from `file://`.

## Files
- `index.html` - game
- `manifest.webmanifest` - web app manifest
- `sw.js` - service worker (offline/cache)
- `icon.svg` - app icon
