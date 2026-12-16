# luna’s little corner of the internet

Static files for GitHub Pages. The files are directly usable. For automatic seasonal defaults, set Settings > Pages > Source to GitHub Actions, then run the included Pages workflow from the default branch. Leave the custom domain blank unless you own and configure one. The human subscription page is feed.html; the machine-readable Atom feed is feed.xml. The feed sets xml:base to the canonical site root URL so relative entry links resolve consistently. Nix files are configuration excerpts, not a complete runnable system. The old OpenPGP key is retired. The admin directory is a static development layout and has no server-side functionality.

Version 0.9.0-alpha. Additional small tools are standalone local examples, and the low-level notes are personal study notes rather than reference documentation.

Garden links are reciprocal. The offline archive excludes itself. The avatar has a transparent background. Performance figures are local file sizes, not network measurements. Vesper is a lexer experiment, not a complete language.

Seasonal decoration uses CSS only. Each HTML document has its own settings view via URL fragments; choose snow, sakura, leaves or none under presentation, then return to the document. Default is set at deployment: Dec–Feb snow, Mar–May sakura, Jun–Aug none, Sep–Nov leaves (America/New_York). No persistence across ordinary navigation. Color scheme selection is not wired to the palette. Reduced-motion and print modes disable decoration.

The Pages workflow rebuilds on pushes to main, daily, or on manual dispatch. The build script is in .github and is not served. No browser scripts or persistent settings are added. If scheduled workflows are disabled after repository inactivity, re-enable them in Actions. The committed files default to winter; other defaults are applied to the deployed copy only.

## Journal archive and publication dates

The [journal archive](archive.html) contains entries dated from December 2023 through 2026. Each notebook entry has a standalone page; year pages preserve the old fragment links. The journal and feed index all entries. The Atom feed provides the site's current feed and uses the same entry links.

A new publication should land on main as one coherent change: stage the article, home and journal listings, Atom item, and any other index links; check chronology, links, and source/summary parity; deploy the resulting commit. Preserve the supplied entry dates and record actual publication and revision times accurately. See the [colophon](colophon.html#journal-archive) for the archive date convention.

## Site maintenance

The notebook pages use date-only entry dates; existing fragment identifiers are retained for compatibility. Longer entries are indexed on each year page. Notebook entries and standalone journal essays are individually addressable. The offline archive is rebuilt with the seasonal deployment script.

Run `python3 .github/check_site.py` from the repository root for link, archive and feed validation, and `python3 -m unittest discover -s .github/tests` for the downloadable Python and shell examples. The Rust example requires `rustc`; the C example requires a C compiler.


The combined notebook archive is available at `notebook.html`; it links all 309 dated short entries and the 31 long-form journal pages.
