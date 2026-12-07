# Page-to-page motion

| Phase | Feedback |
| --- | --- |
| Select | The link marks the source and the route ribbon shows the current and next pages. |
| Handoff | The same ribbon occupies the same corner in the next document. The rail completes and the arrow becomes a check. |
| Arrival | The destination title opens in the reading direction, with the first paragraph and hero art following. |
| Rest | The ribbon disappears; the page was usable throughout. |

No navigation curtain or new animation library. Route names use the current Arabic or English locale. Internal anchors and downloads are native. Browser history and reduced-motion preferences leave the temporary elements clear. The existing entrance, language and theme sequences remain separate.

Run `node scripts/check-motion.mjs` and `python scripts/check.py`.
