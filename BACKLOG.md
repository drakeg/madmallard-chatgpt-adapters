# Backlog

1. P0: Repair any failing validation checks, incorrect installation paths, or unsafe overwrite behavior.
2. P1: Execute a Scroll Craft proof of concept on an owned demo or landing page, preserving working controls and accessibility.
3. P1: Build a machine-readable adapter catalog and upstream revision tracking.
4. P2: Provide per-agent installation guidance for additional supported agents.
5. P2: Add adapter packaging checks and source-code licensing checks.
6. P2: Explore official ChatGPT app integration patterns if the product exposes a supported installation interface.
7. P3: Improve discoverability, examples, and release notes as the library grows.

- [ ] Add automated HyperFrames sample render smoke test (only if dependencies available in CI).
- [ ] Review upstream HyperFrames releases and update pinned version when tested.

- [ ] OpenSEO: resolve local standalone runtime lease/storage startup failure, verify account creation and `/api/health`.
- [ ] OpenSEO: connect and verify the ChatGPT app or authenticated HTTPS MCP endpoint; validate a limited real SEO workflow with provider credentials only when authorized.
- [ ] OpenSEO: keep personal plugin releases synchronized with this version-controlled skill.

- [ ] Mobbin: validate authorized connection from ChatGPT and reference research across screens, flows, and sections.
- [ ] Mobbin: add practical design-reference acceptance checks to a real Mad Mallard UI implementation.

- P0: Verify three supported MCP server startup handshakes; fix any CI and platform issues
- P1: Add non-destructive installation registration for local Codex/Claude/Cursor clients
- P1: Document vendor-media and use-restriction considerations per source

- P1: Skill Creator — execute live trigger/non-trigger evaluation prompts and record observed behavior.
- P1: Skill Creator — package and publish as a private ChatGPT plugin using supported Plugin Creator functionality; verify installed availability.
- P2: Skill Creator — add measured baseline comparisons and iteration reports without using Claude-only tools.

- P1: MengTo Design — run live triggering/non-triggering evaluation and capture actual evidence.
- P2: MengTo Design — validate and extend route mapping as upstream skills change.

- P1: Taste Design — verify CI and private plugin packaging, then test actual ChatGPT triggering.
- P1: Taste Design — inspect and improve a real Mad Mallard landing page, record desktop/mobile accessibility and browser results.
- P2: Taste Design — assess upstream updates and optional reviewed integration with its Node/Chromium checker.

## PR review toolkit
- [ ] Test all six review modes on an authorized real PR and compare findings against a manual baseline.
- [ ] Confirm private ChatGPT plugin installation and fresh-session triggering, including negative cases.
- [ ] Review upstream LICENSE/README license inconsistency before redistributing source.

- [ ] Terraform adapter: verify private plugin installation, fresh-session triggering and a representative authorized Terraform workflow.

- P1: Owl Designer: run real skill-trigger and non-trigger checks using evaluation fixtures and record actual behavior.
- P1: Creative Studio 0.2: verify accessible quote form and design QA against a representative running SMB app; do not claim this without execution.
- P2: Maintain comparative skill quality rubric and route mapping as upstream collections change.

- P1: Verify standalone Scroll Craft skill invocation in a new ChatGPT chat, using a representative marketing brief.
- P1: Verify Creative Studio chooses Scroll Craft only when an immersive visitor journey is warranted; regression-test dashboard and form requests.

- [ ] Unified Terraform skill: exercise provider development, policy and import routes in isolated authorized environments; verify plugin packaging and live triggering.

- P1: Creative Studio Design Discovery — evaluate real ask/skip behavior with complete and incomplete briefs, verify that maintenance tasks bypass discovery.

- P1: Creative Studio — run new-product brand discovery on an authorized project, generate three truly different logos, obtain a direction, and verify repo asset exports.
- P1: Creative Studio — compare unrelated project brand portfolios for color/font/logo/layout repetition and run keyboard/contrast/responsive verification.
- P2: Creative Studio — add lightweight CI checks for required brand source/metadata and optimization where each product has a documented brand contract.

- P1: Ant Design adapter — verify live ChatGPT trigger cases and component API checks against a real React application.
- P1: Creative Studio — test that non-React/approved design systems bypass Ant Design selection, and that Ant Design theme tokens preserve distinct product brands.

- P1: Run real React 19/Tailwind 4 HeroUI and AlignUI baseline workflow tests and record license/attribution choices.
- P1: Test daisyUI v5 on an existing Tailwind 4 application, including accessible theme and keyboard interactions.
- P1: Verify Creative Studio chooses one UI library without rewriting existing working systems.

- P1: Validate coss ui vs AlignUI selection on existing React projects; check Base UI render vs Radix asChild migration, licensing, accessibility and build tests.
- [ ] Run independent positive/negative trigger evaluations for AutoSwagger ChatGPT plugin.
- [ ] Build self-contained OpenAPI local fixture to test findings with no live external targets.

## OpenSEO white-label integration (2026-12-03)
- [x] Add reusable customer branding contract and stdlib validator with unit tests.
- [ ] P0: Verify runtime stays healthy; test browser login and persistent storage.
- [ ] P1: Identify upstream theming/API capabilities and implement a real branded customer UI; do not confuse config validation with runtime branding.
- [ ] P1: Verify customer-specific login, reports, emails, PDF/CSV exports, and favicon/domain without cross-tenant leakage.
- [ ] P1: Add end-to-end screenshot and upgrade-persistence tests; preserve MIT attribution and notices.
- [ ] P2: GUI branding editor with file upload, previews, contrast checks and rollback.
