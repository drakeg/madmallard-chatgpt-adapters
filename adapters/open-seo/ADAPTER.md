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

**Verified local status (December 10, 2026, UTC):** After restarting the existing Compose stack with `docker compose up -d`, the init service reported `OpenSEO initialized and ready.`, the runtime and storage both reported healthy, and `http://127.0.0.1:8032/api/health` returned HTTP 200. The earlier startup failure, which involved runtime lease self-fencing, did not recur during this restart. **Administrator login, ongoing stability, and a real SEO data workflow are not yet verified.** Preserve all volumes and secrets when troubleshooting.

## Limitations

- This repository is a version-controlled adapter library, not a mechanism that automatically installs GitHub skills in all ChatGPT chats.
- A personal ChatGPT plugin was created separately; editing this repository does **not** automatically update that installed plugin. Publish plugin updates through the supported plugin update workflow.
- `localhost` MCP is only reachable on the host; remote clients require a secure authenticated HTTPS connection.
- Provider keys are required for many live SEO capabilities; store them outside Git.

## Application development boundary

OpenSEO application branding, tenant settings, dashboards, report rendering and customer-facing code belong in the independent application repository [Mad Mallard OpenSEO](https://github.com/drakeg/madmallard-openseo), **not** this ChatGPT adapter library. Keep only ChatGPT integration skill instructions and read-only local diagnostic helpers here.
