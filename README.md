# I Medical Partners website
Static site. Cloudflare Pages: build command `python3 build.py` (or blank), output directory `public`.
Without Git: Workers & Pages > Create > Pages > Upload assets, then drag in the `public` folder (or the zip of its contents).
Edit wording and contact details in build.py, then run `python3 build.py`.
The inquiry form is not connected yet: it sends and stores nothing. Add a contact channel before launch.
`docs/` is a copy of `public/` for the GitHub Pages design preview.
`scenes.py` draws the illustrations into `public/assets/scenes/`; run it after editing.
