# Find ZNDCO

The contact page has one directory reachable as `contact.html#find-us` and `en/contact.html#find-us`. Pending channels are plain text, not links. Set the corresponding field in `content/contact-channels.json` to the approved public account URL and regenerate to activate it. Verify the account’s ownership before updating it.

The map covers the city of Al Kharj. It does not identify an office entrance or an exact company pin. The raster map has no WebGL requirement and is only loaded on request; the full map and telephone remain available without JavaScript. If an approved office pin is supplied, update the map and bilingual location labels together. No private address document is included in the site. Raster tiles follow the [OpenStreetMap tile policy](https://operations.osmfoundation.org/policies/tiles/), with visible attribution and without preloading off-screen maps. Leaflet 1.9.4 is vendored with its BSD-2-Clause license.

Reference patterns: [Maersk Saudi Arabia](https://www.maersk.com/local-information/imea/saudi-arabia) separates local office details from service requests. [Aramex's office finder](https://www.aramex.com/help/Content/Topics/Help_and_support/Find_an_office.htm) provides map and contact alternatives. The pictograms are original ZNDCO-style vectors, not copied social logos.

Build and check with `python scripts/build.py`, `python scripts/check.py`, `python scripts/check-performance.py`, and `node scripts/check-motion.mjs`.
