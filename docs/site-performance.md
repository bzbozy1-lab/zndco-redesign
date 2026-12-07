# Identity and loading audit

The full-colour mark stays in the masthead. The two paths use a single pearl colour in every shared footer, a document sign-off. The empty News and Achievements states use the same mark in a single contrasting ink. The original geometry, logo downloads, colour palette and article content are unchanged. These roles are informed by [IBM's positive and reversed logo guidance](https://www.ibm.com/design/language/ibm-logos/8-bar/), not by copying a visual asset.

| Measured change | Before | After |
| --- | ---: | ---: |
| Home stylesheet requests | 4 | 2 |
| Parser-blocking external scripts | 1 | 0 |
| Both Arabic font weights, untransferred file bytes | 122,188 | 87,124 |
| Catering image, e.g. 390px viewport and DPR 1, candidate file bytes | 80,678 | 34,752 |
| Intentional outgoing page-transition wait | 235ms | 190ms |

File sizes are build measurements, not Core Web Vitals or promises about a visitor's connection. Candidate selection varies by viewport, density and browser. The large originals are retained. First-paint theme and route state are inlined; interactive code is deferred. The shared styles preserve cascade order, use a content-derived version in the URL and remain shared across languages. Prefetch is an opt-in browser hint for public local routes on user intent. It does not preload all pages or change navigation for other browsers. References: [web.dev LCP](https://web.dev/articles/optimize-lcp/), [web.dev font guidance](https://web.dev/articles/font-best-practices), and [Chrome's speculation rules guide](https://developer.chrome.com/docs/web-platform/implementing-speculation-rules).

Run `python scripts/build.py`, `python scripts/check.py`, `python scripts/check-performance.py` and `node scripts/check-motion.mjs`. Do not edit runtime.css directly; it is regenerated.
