# Onyx Athletic Club

Premium gym / fitness club landing page. Static site, zero build step.

## Live Demo

[PASTE_LIVE_URL_HERE]

## Features

- Responsive design
- Premium dark aesthetic
- Membership plans
- Coaches section
- Testimonials
- FAQ
- Booking modal
- Mobile CTA
- Scroll animations
- Scroll-scrubbed cinematic video
- 3-step private tour booking flow

## Structure

```
onyx-gym-demo/
├── index.html                 # full landing page (HTML + inline CSS/JS)
├── terms.html                 # membership terms page (footer link)
├── assets/
│   ├── images/
│   │   └── experience-poster.jpg   # poster frame for the scroll video
│   ├── videos/
│   │   └── experience.mp4          # scroll-scrubbed film (7.3 MB)
│   └── fonts/                      # empty, fonts load from Google Fonts
├── vercel.json                # cache headers for /assets
└── README.md
```

## Run locally

```bash
python3 serve.py 3000
# then open http://localhost:3000
```

`serve.py` is a tiny static server that supports HTTP Range requests. Use it
instead of `python3 -m http.server`: the built-in module does not serve byte
ranges, so the scroll-scrubbed video loads but refuses to seek. Vercel, Netlify
and GitHub Pages all serve ranges, so the effect works in production.

Always serve over HTTP, never open the file as a `file://` path.

## Deploy

### Vercel (drag & drop)

1. Open https://vercel.com/new
2. Drop the `onyx-gym-demo` folder in
3. No framework, no build command, output directory `.`

### Vercel CLI

```bash
cd onyx-gym-demo
vercel --prod
```

### Netlify

```bash
cd onyx-gym-demo
netlify deploy --prod --dir .
```

Or drop the folder on https://app.netlify.com/drop

### GitHub Pages

```bash
cd onyx-gym-demo
git init && git add . && git commit -m "Onyx Athletic Club demo"
git branch -M main
git remote add origin git@github.com:<user>/onyx-gym-demo.git
git push -u origin main
```

Then enable Pages in Settings > Pages, source `main` / root.

## External dependencies

- Google Fonts: Archivo, Instrument Sans
- GSAP 3.12.5 + ScrollTrigger (cdnjs)
- Photography: Unsplash CDN (hotlinked, fine for a demo, self-host for production)

All requested over HTTPS, so no mixed-content warnings. Animations degrade
gracefully if GSAP fails to load, and respect `prefers-reduced-motion`.

## Verified before hand-off

Headless Chromium at 1440x900 and 390x844:

- 0 console errors, 0 failed requests, 0 broken images (30 images)
- no horizontal overflow at either width
- navbar, all anchor links and section IDs resolve
- mobile menu opens/closes, sticky CTA shows on mobile and hides on desktop
- join modal: validation blocks empty submits, valid submit reaches the summary
- private tour flow: 8 days, 4 slots, all 3 steps plus confirmation
- FAQ accordions open and close
- scroll video: metadata loads and currentTime tracks scroll progress
- terms.html returns 200
- animations degrade gracefully when the GSAP CDN is unreachable
