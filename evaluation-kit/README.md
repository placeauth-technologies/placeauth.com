# PlaceAuth technical evaluation kit

Run a read-only, synthetic exercise against the separate public demo. Python 3.11+ and the standard library are sufficient; there are no dependencies, credentials, policy uploads or equipment connections.

```sh
python review_demo.py --out my-review.json
```

The public demo may still be serving an earlier edition; the report records its declared version. The kit uses the existing evaluation and comparison endpoints, not the newly added guided UI. For a local public-showcase service:

```sh
python review_demo.py --origin http://127.0.0.1:8790 --out my-local-review.json
```

The runner checks five fixed cases, a staff-rule sandbox comparison and an unchanged baseline. It retains returned explanations, requirements, revisions and timestamps. It refuses redirects, oversized responses and responses that do not preserve the diagnostic no-grant boundary. It retries HTTP 429 at most twice and records an incomplete report on service/transport errors. Existing output files are never overwritten.

Exit 0 means the declared checks matched; exit 1 means failed/incomplete. A passed report is a narrow software observation, not comprehensive SPP conformance, security review, operational authorization, production readiness or buyer validation. Outcomes come from the server. The client does not implement or hardcode a policy evaluator.

## A participant-specific controlled evaluation

Use `scenario-intake.csv` and `success-criteria.md` to describe one workflow and agree scope with PlaceAuth before sharing customer data or attempting an integration. The public runner accepts only the public demo or localhost and cannot model customer policies. Customer-hosted access and integration work require separate scope and agreement.

Inspect and retain the resulting JSON locally. Sharing is optional: review it first, then email a summary to contact@placeauth.com with subject "PlaceAuth Technical Evaluation Results". Nothing is uploaded or emailed automatically. Do not include credentials or confidential facility data.

The kit is supplied for technical evaluation. Software access, engineering services, pricing and acceptance obligations are determined by a separate written agreement. The kit creates no production permission or commitment.
