# PlaceAuth Technologies A

**Operational policy software for autonomous systems.**

PlaceAuth Technologies is developing software to help facilities express place-specific operating requirements and help autonomous systems evaluate those requirements before acting.

> May an actor perform an action in a space under a given context?

## What we are building

The PlaceAuth Platform is under development. Its planned areas include:

- **Policy evaluation** — evaluate an actor, action, space, and context against versioned requirements, with an inspectable decision.
- **Admission workflows** — organize requirements, evidence, qualification status, and time-bounded operating profiles.
- **Administration and history** — manage policy and review the context behind a decision.
- **Operational integrations** — connect policy decisions to robotics, fleet, and facility systems.

Product scope and availability will be published as development progresses. This README does not claim that the Platform is generally available, certified, or production-ready.

## An open protocol, independently stewarded

The Spatial Policy Protocol (SPP) describes a structured way to express and evaluate place-originated operating requirements. SPP is independently stewarded by **PlaceAuth Foundation**, a separate organization. PlaceAuth Technologies is an independent commercial company; it does not own or control Foundation governance.

SPP's scope is policy semantics. It does not define geometry, maps, localization, route planning, robot identity, physical enforcement, or safety certification. Commercial PlaceAuth software is not required to use SPP.

See the protocol repository for the current specifications, release status, and project boundaries: [PlaceAuth/spatial-policy-protocol](https://github.com/PlaceAuth/spatial-policy-protocol).

## About this repository

This repository contains the public website for PlaceAuth Technologies. The site is a static HTML, CSS, and JavaScript project deployed from GitHub through Cloudflare.

The [integration assessment page](https://placeauth.com/assessment/) describes the introductory fixed-scope engagement; its downloadable prospectus is stored in `assets/PlaceAuth-Assessment-Prospectus.pdf`. The [two-minute walkthrough](https://placeauth.com/#walkthrough) uses a local MP4, poster and English WebVTT captions. The [interactive demo](https://demo.placeauth.com) is a separate fictional diagnostic showcase, not a customer deployment.

To preview locally, open `index.html` in a browser or run a local static file server from the repository root. No package installation or build step is required for the static site.

When changing public copy, preserve the distinction between the commercial company and PlaceAuth Foundation, describe products according to their actual development status, and avoid unsupported claims of adoption, endorsement, certification, or production readiness.

## Links

- Website: [placeauth.com](https://placeauth.com)
- PlaceAuth Foundation: [placeauth.org](https://placeauth.org)
- Spatial Policy Protocol: [GitHub repository](https://github.com/PlaceAuth/spatial-policy-protocol)
- Contact: [Contact](https://placeauth.com/contact/)
