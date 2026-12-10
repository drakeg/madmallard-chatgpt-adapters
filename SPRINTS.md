# Sprints

## Sprint 1 — Core adapter library (initial implementation)
- [x] Create public adapter repository and baseline documentation.
- [x] Add Scroll Craft integration instructions for ChatGPT and local coding agents.
- [x] Add repeatable local install script and non-destructive install behavior.
- [x] Add validation workflow.
- [ ] Verify local installer and Scroll Craft doctor on the connected computer.
- [ ] Validate a real landing-page implementation in an owned project.

## Sprint 2 — Adapter catalog
- [ ] Define adapter metadata schema and compatibility matrix.
- [ ] Add source update/version verification and license audit.
- [ ] Add one additional requested adapter after source review.
- [ ] Verify ChatGPT instructions against a full target app workflow.

## Sprint 2 — HyperFrames adapter
- [x] Add reproducible HyperFrames installer and ChatGPT usage instructions.
- [x] Install and verify nine upstream skills on connected macOS host.
- [ ] Validate a real HyperFrames render in a project.

## Sprint 3 — OpenSEO adapter
- [x] Add a source-attributed reusable OpenSEO skill and ChatGPT usage guide.
- [x] Document personal plugin link, local Docker configuration, limitations, and credential hygiene.
- [x] Add read-only local Docker diagnostics without exposing credentials or modifying volumes.
- [x] Restart existing OpenSEO Compose stack and verify runtime/storage health plus HTTP 200 (December 10, 2026 UTC).
- [ ] Verify administrator login, service stability after restart, and a real SEO workflow.
- [ ] Validate actual OpenSEO research from an authorized site with connected provider access.

## Sprint 4 — Mobbin design research adapter
- [x] Document official Mobbin ChatGPT integration and upstream skills.
- [x] Add original reusable design research workflow for Mad Mallard SMB projects.
- [ ] Verify OAuth-enabled search against a real product design task.

## Sprint 5 — Unified design toolkit
- [x] Keep this repository as the canonical GitHub Actions and adapter library
- [x] Add five reusable setup actions and a cross-platform installer
- [x] Add source pinning, setup docs, and platform tests
- [ ] Validate real installations and agent handshakes on supported machines
- [ ] Merge after all checks pass and tag first tested release

- [x] Diagnose and correct Design Scope MCP 2.x incompatibility; test initialize on local Mac.
- [ ] Confirm all three MCP initialize handshakes in GitHub Actions and merge validated fix.

## Sprint 6 — Skill Creator for ChatGPT (2026-11-23)
- [x] Review Anthropic Skill Creator workflow and existing ChatGPT creator capability.
- [x] Add original ChatGPT-specific skill, adapter documentation and evaluation fixtures.
- [x] Add static validation tests.
- [ ] Verify CI and run representative live ChatGPT triggering/evaluation sessions.
- [x] Publish private ChatGPT plugin v0.1.0 (creation confirmed by plugin service).
- [ ] Validate independent skill triggering and verify availability in a fresh ChatGPT session.

## Sprint 7 — MengTo Design skill adapter (2026-11-23)
- [x] Inspect upstream repository and MIT license.
- [x] Package ChatGPT-specific routing skill with source links.
- [x] Create private ChatGPT plugin v0.1.0.
- [x] Add evaluation fixtures and adapter documentation.
- [ ] Run live skill-trigger and design-workflow verification.

## Sprint 8 — Taste Design adapter (2026-11-23)
- [x] Inspect upstream Taste Skill v2.5.1, runtime constraints and MIT license.
- [x] Draft an original ChatGPT-friendly frontend design skill with supported-tool boundaries.
- [x] Add adapter guidance, evaluation fixtures, plugin manifests and static tests.
- [x] Create private ChatGPT plugin v0.1.0 and record resulting link.
- [ ] Verify CI and run fresh-session plugin invocation.
- [ ] Run live trigger/non-trigger and an actual responsive design verification against an owned website.

## Sprint 9 — ChatGPT PR Review Toolkit (2026-11-23)
- [x] Inspect upstream six review agents, command orchestration and license discrepancy.
- [x] Implement original ChatGPT review skill, adapter docs, usage guide and evaluation fixtures.
- [ ] Verify GitHub Actions validation and live review of an authorized sample PR.
- [x] Publish private ChatGPT plugin v0.1.0 (creation confirmed by plugin service).
- [ ] Verify installed plugin in a fresh session and test actual triggering.

## Terraform skill adapter (2026-11-24)
- [x] Review upstream skill and license; implement ChatGPT adaptation and evaluation fixtures.
- [x] Add static checks and catalog documentation.
- [ ] Verify CI, private plugin installation and live triggering.

## Owl Designer integration (2026-11-24)
- [x] Review Owl-Listener UX skill collection, license, and potential overlap.
- [x] Publish a standalone Owl Designer plugin and Creative Studio 0.2.0 update.
- [x] Add design-stage routes, conflict precedence, eval fixtures and attribution.
- [ ] Run actual ChatGPT triggering, browser accessibility, and usability validation.

## Scroll Craft as a standalone and Creative Studio specialist (2026-11-24)
- [x] Inspect upstream scroll-craft and installed Creative Studio routes.
- [x] Assess enhancement, collision, precedence and operational constraints.
- [x] Draft standalone Skill Creator package and opt-in integrated routing.
- [x] Add trigger/non-trigger evaluation fixtures and static checks.
- [x] Confirm private standalone ChatGPT plugin v0.1.0 creation and Creative Studio update to v0.3.0.
- [ ] Merge PR after CI and run independent real ChatGPT triggering / browser tests.

- [x] Integrate Awwwards, Screenshots, Design Scope and Flowscope as optional Creative Studio reference sources with documented access and conflict boundaries.

## Unified Terraform & OpenTofu adapter
- [x] Review HashiCorp Terraform catalog and MPL-2.0 license; map all 16 Terraform skills.
- [x] Extend existing adapter and static tests; preserve operational safety and exclude Packer.
- [ ] Verify CI and independent ChatGPT triggering; install or update private plugin.

## Creative Studio — Adaptive Design Discovery (2026-11-24)
- [x] Add project-intake rules with eight optional topics and clear skip logic.
- [x] Add "Use your judgment" delegation, reusing known constraints and minimal questions.
- [x] Document trigger/skip paths and evaluation fixtures.
- [ ] Observe real ChatGPT question/skip behavior on separate test scenarios.

## Creative Studio — Product identity and generated assets (2026-11-25)
- [x] Define anti-repetition and brand preservation principles for unrelated products.
- [x] Define three-direction logo generation and first-class visual asset workflow.
- [x] Document repository brand assets, favicons, accessibility and approval status.
- [x] Add brand regression scenarios and plugin packaging.
- [ ] Verify live generation/selection, web accessibility and brand asset use on a real project.

## Ant Design — optional UI implementation (2026-11-26)
- [x] Inspect official Ant Design and Ant Design skill sources and MIT license.
- [x] Document standalone Ant Design ChatGPT routing and evaluation cases.
- [x] Add conditional Creative Studio selection/branding rules and regression fixtures.
- [ ] Verify actual component API lookup, lint, accessibility and UI workflows on a representative React project.

## Component-library selection — HeroUI, daisyUI, AlignUI (2026-11-26)
- [x] Review HeroUI framework constraints, daisyUI v5 and AlignUI Base/Pro licensing.
- [x] Create standalone adapters and competing-library decision matrix in Creative Studio.
- [x] Add documentation, conflict/brand safeguards and evaluation prompts.
- [ ] Execute real installed-skill triggering and browser tests for each selection route.

## Skill Creator and Creative Studio — coss/AlignUI sources (2026-11-27)
- [x] Confirm existing AlignUI integration to avoid duplicate skills.
- [x] Review coss ui official skill, Base UI design, modern vs Origin components and MIT source license.
- [x] Add vetted library intake guidance to Skill Creator and conditional routing to Creative Studio.
- [x] Add positive/negative evaluation fixtures and documentation.
- [ ] Test real skill triggering and a Base UI component workflow in a React app.
## AutoSwagger skill adapter — 2026-11-28
- [x] Review upstream tool, scope, license and risky flags.
- [x] Create focused ChatGPT plugin skill and evaluation fixtures.
- [ ] Run real ChatGPT trigger evaluations and an authorized offline API fixture.


## Avoid AI Design — 2026-12-06
- Adapter, MIT notice, evaluation fixtures and private plugin v0.1.0 prepared. Independent trigger and visual tests pending.


## Design Craft — 2026-12-06
- Implement standalone workflow, Creative Studio routing, fixtures and static validation. Independent trigger and rendered comparison tests pending.

## FilmCraft editor v0.5.0 — 2026-12-09
- [x] Synchronize production, audio/transition and collaborative reconciliation instructions and evaluation fixtures.
- [x] Add static validation to CI.
- [ ] Verify CI, private plugin parity and real manual-edit/refinement session.
