# TM Management villa maintenance approval log

A distinct, local-only owner resource for **https://villa-care.kpgvacationvillas.com/**. Hosting is pending until the Surge account is authenticated, the publication succeeds and DNS is configured. The source does not establish a live deployment.

## What the page does

The static page records property context and up to 12 maintenance items, including quotations, approval decisions, status and follow-up references. It prepares a copyable and printable record. It does not store browser data, send forms, request work, process payments or contact anyone. JavaScript and CSS are inline, with no external libraries or fonts.

## Manual deployment through GitHub Actions

The workflow runs **only** when a repository collaborator chooses **Actions → Publish villa maintenance log to Surge → Run workflow**. Commits, pull requests and schedules do not trigger publication. It uses only `contents: read` GitHub permissions and deploys only the three public files staged in `.publish/`.

Before the first run:

1. In your own trusted terminal, sign in to your existing Surge account and verify its email if required. Do not send your password or token in a chat.
2. Create a token scoped to this approved domain:

   ```bash
   surge tokens add --domain villa-care.kpgvacationvillas.com -m "TM maintenance resource deployment"
   ```

3. In this repository, open **Settings → Secrets and variables → Actions → New repository secret**. Name the secret `SURGE_TOKEN` and enter the scoped token there. The workflow never prints it. Do not add the token to source files, issues, comments or this README.
4. Review the committed static content and choose **Run workflow** when ready to publish it.
5. After the approved domain has been successfully claimed by the Surge account, configure the authorized DNS record using Surge's current custom-domain instructions. Verify public HTTPS before calling the site live. Do not point DNS at an unclaimed host.

The workflow target is fixed to `villa-care.kpgvacationvillas.com`; no repository domain variable is required. The staging helper replaces any `__SITE_URL__` token and verifies the canonical, robots sitemap reference and sitemap location before deployment. The ordinary checked-in files are already configured for the approved domain.

The workflow uses the official Surge CLI with `surge@latest`, and official GitHub `checkout` / `setup-node` actions. It does not enable a paid plan, buy a domain, modify DNS or request expanded account permissions.

Official references:

- https://surge.sh/docs/agents
- https://surge.sh/docs/cli/automation
- https://surge.sh/docs/custom-domains
- https://surge.sh/terms

## Content source

TM Management operates Koh Phangan Vacation Villas and describes its relationship with sister company TM Developers on https://kpgvacationvillas.com/villa-owners/ . The resource provides practical recordkeeping guidance; it makes no availability, income, response-time or ranking guarantees.
