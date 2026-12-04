# OpenSEO adapter

**Upstream:** https://github.com/every-app/open-seo (MIT licensed)  
**Skill:** [SKILL.md](SKILL.md)  
**Personal ChatGPT plugin:** https://chatgpt.com/plugins/plugins_6b02654f88148191bb3f365727809bc2

## Use from ChatGPT

Open the personal **Mad Mallard OpenSEO** plugin from the link above. For live data, separately connect the official OpenSEO ChatGPT app or a securely reachable OpenSEO MCP server.

Suggested prompt:

> Use my Mad Mallard OpenSEO workflow to audit my website for technical SEO, keyword opportunities, and competitor gaps. Prioritize fixes by business value, distinguish verified results from estimates, and produce an implementation backlog with acceptance criteria.

## Local Docker setup

The reference installation uses the official standalone Compose file from `every-app/open-seo/deploy/standalone/compose.yaml` and is configured on the authorized Mac at `~/Development/open-seo-local`, port 8032.

```sh
cd ~/Development/open-seo-local
docker compose ps
docker compose logs --tail 100 init runtime storage web
curl -f http://localhost:8032/api/health
```

For a read-only diagnostic, from a checkout of this adapter repository run:

```sh
bash scripts/diagnose-open-seo.sh "$HOME/Development/open-seo-local"
```

You can override the port using `OPENSEO_PORT=8032`. The script checks only this Compose stack, shows the HTTP status and summarizes known error signatures without printing raw logs, API keys, or environment variables. It does not restart, pull, migrate, or delete containers. **A successful health check is not a substitute for verifying administrator login and an actual workflow.**

The last observed deployment had a **startup failure**, with runtime lease self-fencing and no successful health response. Do not mark the deployment ready until the health endpoint returns successfully and login is tested. Preserve all volumes and secrets while troubleshooting.

## Limitations

- This repository is a version-controlled adapter library, not a mechanism that automatically installs GitHub skills in all ChatGPT chats.
- A personal ChatGPT plugin was created separately; editing this repository does **not** automatically update that installed plugin. Publish plugin updates through the supported plugin update workflow.
- `localhost` MCP is only reachable on the host; remote clients require a secure authenticated HTTPS connection.
- Provider keys are required for many live SEO capabilities; store them outside Git.

## White-label readiness (foundation only)

A first portable customer branding contract is in [branding/example.json](branding/example.json).
Run `python3 adapters/open-seo/branding/validate_brand.py adapters/open-seo/branding/example.json`
before provisioning a tenant. Tests cover validation, unsupported keys, HTTPS raster assets,
hostnames and WCAG AA contrast. Do not put secrets or customer personal data in this file.

**Not yet integrated:** this file does not alter the upstream OpenSEO interface, authentication,
email templates or reports. The upstream container is not modified. Before advertising a fully
white-label product, implement customer branding in an owned UI/integration layer (or supported
upstream configuration), test every customer-facing surface, preserve license attribution and
verify settings survive restart and upgrade. Maintain tenant-specific asset storage and avoid
leaking identifiers or branding between accounts.
