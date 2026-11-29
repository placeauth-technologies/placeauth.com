# PlaceAuth Technologies website — static Cloudflare Pages version

This folder is a standalone static-site version of the design review. It follows the flat structure shown for the existing Cloudflare Pages repository: `index.html`, `styles.css`, `app.js`, and `placeauth-emblem.svg`.

## Wrangler configuration

`wrangler.toml` and `wrangler.jsonc` are alternative formats for the same Pages configuration. Use **one file only**; do not keep both in the deployed repository. The configuration points `pages_build_output_dir` to the repository root (`.`), where these static files are located.

Before deploying, verify that `name = "placeauth-com"` matches the exact Pages project name in Cloudflare. Cloudflare recommends downloading the current Pages configuration from the dashboard with `npx wrangler pages download config <PROJECT_NAME>` and reviewing it before treating a Wrangler file as the production source of truth. Preserve any existing bindings and project-specific settings when merging configuration.

Copy the static site files into the repository root and merge the emblem asset. Keep existing project files such as `site-config.js`, `robots.txt`, and `sitemap.xml` when needed, and update their canonical URLs/content for placeauth.com. The page's product-status language and separation between PlaceAuth Technologies and PlaceAuth Foundation are preserved.

The hero city illustration is built from CSS and JavaScript geometry. It is decorative and does not represent a real facility or map. Confirm `contact@placeauth.com` is an active mailbox before publishing.