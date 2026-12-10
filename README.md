# PlaceAuth Technologies

The authorization layer for physical AI. This repository serves the static commercial site for **PlaceAuth Technologies, Inc.** through the existing GitHub / Cloudflare Pages project. It does not deploy the separate public demo or commercial platform.

The working pre-1.0 implementation is available for controlled technical evaluation. See [public evidence](https://placeauth.com/evidence/) for the distinction between the current development branch, the bounded qualified package, and the public showcase edition. Production acceptance and operational admission remain outside that qualification.

## Editing and verification

- Edit page sources in `templates/`, shared navigation in `scripts/build_site.py`, and existing CSS in `styles.css`.
- Product status is centralized in `data/product-status.json`. Its identifiers refer to the reviewed private qualification source. Update it only after reviewing the corresponding version, source artifact and qualification scope; changing `VERSION` alone does not qualify a release. Keep the separate qualified package and public-demo fields.
- `data/qualification-summary.json` is a deliberately scoped public extract, not the complete private qualification archive. `data/diagnostic-result.json` is the captured synthetic SDK observation, a subset of the machine endpoint response.
- Run `python3 scripts/build_site.py` and commit the generated pages. Cloudflare continues serving repository-root static output without a framework, application server or required build command.
- Run `python3 scripts/check_content.py` to check output drift, local links, anchors, metadata, inquiry paths and evidence consistency.
- Run `npm ci`, `npx playwright install chromium`, then `npm run test:browser` for Chromium checks at 1440, 768, 390 and 320 pixels. `CHROMIUM_PATH` can select an installed compatible browser. The workflow runs these checks on pushes and pull requests.

Preview with `python3 -m http.server 8080` from this directory. No package installation is needed to serve the site. The MP4 walkthrough, captions, official logo and assessment prospectus are retained.

## Inquiry handling

The existing mailbox is `contact@placeauth.com`. Technical, design-partner, assessment and investor CTAs use distinct subjects. The design-partner CTA prefills only the requested contact and workflow fields in the visitor's email client. No form endpoint, tracking or automated submission is introduced. Sending and delivery depend on the visitor's mail client and existing mailbox; browser checks validate the links rather than sending test messages.

## Commercial and institutional boundaries

The $1,500 assessment retains one facility, one workflow, up to five spaces and ten cases, $750 booking / $750 after review, a target of five business days after prerequisites, one handover and one correction round. Scope and terms must be confirmed in writing. Integration, pilot and recurring licensing stages are proposed separately, not published subscriptions or current revenue.

PlaceAuth Foundation independently stewards SPP. The commercial product is optional for protocol use; contributors are not represented as endorsers or commercial partners. This change does not alter normative SPP, Foundation repositories or evaluator semantics. Public copy makes no patent ownership or granted patent claims. Ownership, assignments and applicable licensing arrangements require verified records before adding claims.

## Deployment review

The implementation branch is for review. Merge and production rollout are separate. Preserve `wrangler.toml`, existing assets and functional URLs. After deployment, verify all seven routes, original homepage anchors, mail links, video/captions, generated metadata and the separately deployed demo. Do not assume a website merge updates `demo.placeauth.com`.

## Second investor review pass

The homepage now has ten sections, with a single buyer CTA and separate investor path. Actual commercial console screenshots come from a fresh synthetic local PostgreSQL run; provenance and the synthetic assessment export are in `data/`. This observation is separate from the December 5 package qualification and does not qualify production deployment.

The proposed recurring licensing unit is a customer-controlled installation, with facilities and integration scope agreed. This is a buyer-validation hypothesis, not an approved rate card or license grant. The integration page distinguishes implemented diagnostics from controlled caller evaluation, future operational integration and production acceptance gates.

`evaluation-kit/` contains the public standard-library reviewer client and participation templates. `scripts/build_evaluation_kit.py` creates the deterministic downloadable ZIP; the site builder includes it automatically. It calls the existing public endpoints and records actual results, rather than implementing a policy engine. Run `python3 scripts/check_evaluation_kit.py` with the matching platform source alongside this repository to exercise it against the real local evaluator. A founder run must remain labeled internal; independent validation requires a separate reviewer.

## Visual hierarchy refresh

`visual.css` supplies the blue/teal brand treatment across all seven routes: a split hero with a clearly labeled synthetic policy illustration, stronger section contrast, larger product screenshots, emphasized assessment pricing, and more readable typography. The original stylesheet and deployment architecture remain intact. Section numbers are generated from template order. The illustration links to the actual demo and is not presented as a live evaluation result. Desktop/mobile layout checks and local stylesheet destination checks cover the refresh.
