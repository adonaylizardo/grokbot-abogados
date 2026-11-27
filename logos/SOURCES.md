# Footer / portada logos
- spacex.png — white SpaceX wordmark, cropped from ppt/media/image2.png of Adonay's Drive deck "Copia de Grok Bot Comunidad (ES) v3" (/workspace/grokbot-abogados/drive/Copia_Grok_Bot_Comunidad_ES_v3.pptx; identical file in the Engineers PPTX). src/spacex-wordmark-white_pptx-image2.png
- grokbot-face.png — Grok Bot face mark only (reference deck uses the face icon, not the lockup), cropped from grokbot.png = ppt/media/image25.png of the same PPTX. src/grokbot-lockup-white_pptx-image25.png
- sinergia.png — white "S" mark (blue bg removed) from Drive "Academia Sinergia logo.png" (https://drive.google.com/file/d/1SVlM2_E0Pf2ktfx9JwO5UVHvHK1Pk9-t/view). Also: "sinergia logo.png" (1fLI90JV1dkc2hOPkwYEbTlCc53Eb4bPi).
- Casa de Ley (official, venue in Barquisimeto) — from Johanna's email (provenance: /workspace/spacexai-evento/refs/casa-ley/PROCEDENCIA.md; originals 1000371016.jpg / 1000371017.jpg). White-alpha copies: src/casa-ley-lockup-white-trim.png (from /workspace/spacexai-evento/luma-lawyers/casa-ley-lockup-white-trim.png) and src/casa-de-ley-lockup-white-alpha.png (from .../luma-lawyers/v2-oficial/work/).
  - casa-de-ley-h.png — horizontal recomposition: official temple+book icon placed left of the official "CASA DE LEY" wordmark (pixels from the trim file, only rearranged/scaled; subline "SABBAGH, CAMACHO, CHÁVEZ, & ASOCIADOS" dropped because it is illegible at footer/top-row size). Used in footer and portada.
  - casa-de-ley-lockup.png — full stacked lockup, used large on the Gracias slide (33).
  - casa-de-ley-icon.png — temple+book symbol only (no letters), cropped from the trim file; used in the footer of every slide except the portada.
  - Portada top row keeps casa-de-ley-h.png (icon + CASA DE LEY).

# r2 (27 nov 2026)
- Sinergia lockup = sinergia.png (S mark) + the word "Sinergia" set live in Helvetica (fallback Helvetica Neue / Arial).
- assets/oficial/*: images from Adonay's Drive deck "Grok Bot Comunidad (ES) v3" (local copy /workspace/grokbot-abogados/drive/Copia_Grok_Bot_Comunidad_ES_v3.pptx): slide 5 UI illustrations (red panel keyed to alpha → ui-*.png), slide 7 card images (pq-*.png; pq-termina and pq-plantillas cropped), tinted with CSS to the deck's amber.
- assets/clientes/*: white mono client logos from /workspace/slides/unesr-dict-2026/assets/logos-clientes/ (see its SOURCES.md); Valmy excluded.
- assets/people/adonay.png: crop of /workspace/sinfondo/adonay-sin-fondo-2500.png.
- assets/white_droplet_bot_v2.gif: the original white droplet GIF lost its eyes after frame 1 (eye holes + no frame disposal). Rebuilt from yellow_1.gif's frames recolored white (same character/motion, disposal 2), so the eyes stay visible.
- assets/qr-grokbot.svg/.png: tools/qr.py (EC L, quiet zone 4), decoded OK with OpenCV.
