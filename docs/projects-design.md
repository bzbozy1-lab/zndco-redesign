# Projects portfolio

The site separates a public featured example, summaries from the company
profile, current service areas, and operational facilities. Work summaries
show the type of organisation and scope before the link. No client, project
status, date or result was inferred. The feature retains the same Oasis Plaza
photo; the two operational illustrations are identified in their alternative text.

References: [Bechtel Middle East projects](https://www.bechtel.com/regions/middle-east/)
for grouping and plain-language market filters; [Skanska Global portfolio](https://www.skanska.com/group/en/about-us/around-our-world/our-projects)
for separating portfolio browsing from corporate introduction. ZNDCO uses a
short row of filters rather than a search field because the current portfolio
contains only five summaries. All five are still visible without JavaScript.

The bilingual templates in `scripts/projects_page.py` build `projects.html`
and `en/projects.html`. Existing section anchors `#scope`, `#past-performance`,
`#work-visuals` and `#contact` continue to work.
