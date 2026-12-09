# luna’s little corner of the internet

Static files for GitHub Pages. The files are directly usable. For automatic seasonal defaults, set Settings > Pages > Source to GitHub Actions, then run the included Pages workflow from the default branch. Leave the custom domain blank unless you own and configure one. The human subscription page is feed.html; the machine-readable Atom feed is feed.xml. Its relative links resolve against the feed URL; for readers requiring absolute links, add xml:base with the canonical site root URL, including the trailing slash. Nix files are configuration excerpts, not a complete runnable system. The old OpenPGP key is retired. The admin directory is a static development layout and has no server-side functionality.

Version 0.9.0-alpha. Additional small tools are standalone local examples, and the low-level notes are personal study notes rather than reference documentation.

Garden links are reciprocal. The offline archive excludes itself. The avatar is the supplied illustration with a transparent background. Performance figures are local file sizes, not network measurements. Vesper is a lexer experiment, not a complete language.

Seasonal decoration uses CSS only. Each HTML document has its own settings view via URL fragments; choose snow, sakura, leaves or none under presentation, then return to the document. Default is set at deployment: Dec–Feb snow, Mar–May sakura, Jun–Aug none, Sep–Nov leaves (America/New_York). No persistence across ordinary navigation. Color scheme selection is not wired to the palette. Reduced-motion and print modes disable decoration.

The Pages workflow rebuilds on pushes to main, daily, or on manual dispatch. The build script is in .github and is not served. No browser scripts or persistent settings are added. If scheduled workflows are disabled after repository inactivity, re-enable them in Actions. The committed files default to winter; other defaults are applied to the deployed copy only.
