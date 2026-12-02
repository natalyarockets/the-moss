# The Moss website preview

Build the five static pages with `python3 site/build.py` from the project root. Open `site/dist/index.html` in a browser to review, or serve `site/dist` with a local HTTP server.

The editable articles live in `content/posts`. Shared page structure and home/guide copy live in `site/build.py`; the stylesheet is `site/style.css`. The renderer supports the Markdown subset used by these articles, not arbitrary Markdown.

This is a local editorial and visual preview. Pages deliberately include `noindex` until publication. Fonts use local system fallbacks; final typography remains to be chosen. No visitor data is collected, no download form is simulated, and no checkout is connected.

For the proposed Cloudflare Pages deployment, use the repository root, build command `python3 site/build.py`, and output directory `site/dist`. Before publishing, finalize the domain, remove preview indexing restrictions, add canonical URLs and a sitemap, review the content, and test in a browser. Signup/delivery and checkout follow the guide milestone.
