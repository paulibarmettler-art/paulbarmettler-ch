# BRIEF: paulbarmettler.ch — VoiceNutri-Produkt-Website

paulbarmettler.ch ist die PRODUKT-Website von VoiceNutri (KI-Ernährungs-App, iOS/Android). 90% VoiceNutri, 10% Paul. KEINE Personal-Brand-Site, KEIN Fitness-Coaching, KEINE Affiliates. Alles DEUTSCH. Einzige E-Mail: paul@barmettler.ch. NIRGENDS "Ibarmettler" schreiben (häufiger Tippfehler — es heisst "Barmettler").

## Architektur (entschieden)
- Frontend: **Astro** (statischer Output, clean URLs ohne .html — Astro-Default `dist/<route>/index.html`)
- Backend: **FastAPI** (`server/main.py`) — served den Astro-`dist/`-Output ALS StaticFiles UND `/api/contact` (POST, validiert name/email/message, loggt + gibt `{"ok": true}` zurück; kein SMTP nötig, mailto ist primärer Kontaktweg)
- Ein Railway-Service, Dockerfile multi-stage: `node:22-alpine` baut Astro → `python:3.12-slim` mit fastapi+uvicorn served `dist/` + API. Port: `$PORT`.
- Projektstruktur: `~/Developer/paulbarmettler-ch/` mit `site/` (Astro), `server/` (FastAPI), `Dockerfile`

## Routen (Astro-Pages)
- `/` — VoiceNutri-Landing: Hero ("Erreiche deine Ziele — mit VoiceNutri" / Sub: "Die KI-Ernährungs-App die dich versteht. Sprich, tracke, optimiere." / CTA "Jetzt herunterladen"), Features-Teaser (3 Karten: Sprach-Eingabe „Sag einfach ‚Hähnchen mit Reis' und VoiceNutri loggt es", KI-Analyse „Personalisierte Insights zu deiner Ernährung", Fortschritt „Ziele setzen, erreichen, feiern"), Screenshots-Sektion, Download-Buttons (App Store + Google Play als Badge-SVGs inline, href="#" data-placeholder="true"), Reviews-Teaser, FAQ (5-6 Fragen: Wie funktioniert Spracheingabe? Kostenlos? Datenschutz? Offline? Welche Sprachen?), Footer
- `/features` — alle App-Funktionen im Detail (Spracheingabe, KI-Nährwert-Analyse, Ziele/Fortschritt, HealthKit, Barcode/Foto falls plausibel — halte dich an Kern-Features, nicht erfinden was unsicher ist: Kern = Voice-Logging, KI-Analyse, Ziele, Insights)
- `/reviews` — Testimonial-Karten (3-4 Platzhalter-Zitate mit data-placeholder, ehrlich als "Beta-Feedback" gelabelt — KEINE erfundenen App-Store-Ratings), "Bewerte VoiceNutri"-CTA
- `/datenschutz`, `/agb`, `/impressum` — Legal. Content-Quelle: `/Users/paul/Developer/voice-nutrition-app/app/app/datenschutz.tsx` und `agb.tsx` (Texte extrahieren, in sauberes HTML, Tippfehler "Ibarmettler"→"Barmettler" fixen). Impressum: Paul Barmettler, Schweiz, paul@barmettler.ch (Adresse als data-placeholder-Zeile).
- `/developer` — klein: Bio "Paul Barmettler — Fitness Coach & Developer, 20, Schweiz", Projekte (VoiceNutri, Supplement-Bot), GitHub (https://github.com/paulibarmettler-art) + LinkedIn (href="#" data-placeholder)
- `/robots.txt`, `/sitemap.xml` (Astro @astrojs/sitemap oder statisch), `/llms.txt` (Inhalt siehe unten)

## Design
VoiceNutri-Brand: Grün/Dunkel. Schau in `/Users/paul/Developer/voice-nutrition-app/app/` nach Theme/Farben (z.B. constants/Colors o.ä.) und übernimm die Markenfarbe. Fallback: Dunkel #0b0f0d, Grün-Akzent #22c55e-Familie. Modern, App-Landing-Ästhetik, mobile-first, Fluid Type (clamp), dezente Scroll-Reveals (IntersectionObserver, prefers-reduced-motion). Kein Framework-CSS, kein Tailwind — plain CSS in Astro.

## Bilder
`~/Developer/paulbarmettler-ch/assets-src/hero_*.jpg` + `lifestyle_*.jpg` (Higgsfield, laufen gerade — falls beim Build noch nicht da: CSS-Gradient-Fallback einbauen und Bilder referenzieren, sie kommen). App-Screenshots: suche PNGs in `/Users/paul/Developer/voice-nutrition-app/` (assets, screenshots, store-Ordner); falls keine brauchbaren: Phone-Mockup mit CSS bauen (dunkler Frame + hero-Bild).

## SEO + LLM
- Meta: title/description pro Seite (VoiceNutri-Keywords: KI Ernährungs-App, Kalorien tracken per Sprache, Ernährungstagebuch)
- Schema.org JSON-LD auf `/`: SoftwareApplication (name VoiceNutri, applicationCategory HealthApplication, operatingSystem "iOS, Android", author Person Paul Barmettler)
- OG-Tags + og:image (nutze hero_1.jpg)
- `/llms.txt`: Markdown — "# VoiceNutri — KI-Ernährungs-App", Beschreibung "Sprich. Tracke. Optimiere.", Entwickler Paul Barmettler (Schweiz), Plattformen iOS/Android, kostenlos mit In-App-Käufen, Features (Sprach-Eingabe, KI-Nährwert-Analyse, personalisierte Ziele), Links (Website, Datenschutz-URL; App-Store-Link als [folgt])

## Deploy
Railway-Projekt existiert: ID f01d7292-7432-4bcc-ac44-47b126d89040, Service "paulbarmettler-website", Domain https://paulbarmettler-website-production.up.railway.app. Neuer Code ERSETZT die alte Site (Pivot beschlossen). `railway link -p f01d7292-7432-4bcc-ac44-47b126d89040` + `railway service paulbarmettler-website` + `railway up --detach`.

## Hard Rules
- Alles Deutsch. Nur paul@barmettler.ch. Kein "Ibarmettler". Clean URLs. Paul nur in /developer + Footer ("Entwickelt von Paul Barmettler"). Keine erfundenen Bewertungszahlen/Downloads.
