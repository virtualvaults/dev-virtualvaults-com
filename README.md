# Virtual Vaults developer documentation

Source for the public developer documentation site, built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/)
and deployed to GitHub Pages by `.github/workflows/pages.yml` on every push to `main`.

- Site: <https://dev.virtualvaults.com/>
- This repo holds published documentation only. Product code lives in the private product repositories.

## Local build

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\mkdocs serve          # preview at http://127.0.0.1:8000/
.venv\Scripts\mkdocs build --strict # same check as CI
```

## Structure and URL scheme

```text
docs/
  index.md                     Home
  mcp/                         MCP connector
    index.md                   Overview and version table
    changelog.md
    v1/                        One folder per major version (v1, v2, ...); never rename or delete
      index.md                 Specification (Markdown source of truth)
      virtual-vaults-mcp-specification.pdf
  api/                         Public API reference (future, e.g. api/v1/openapi.json)
  integrations/                Third-party guides: authentication, getting started (future)
  platform/                    Platform technical docs (future)
  assets/branding/             Logos and favicon
```

Rules:

- Paths are lowercase kebab-case, no spaces. Product folders are short slugs (`mcp`, `api`).
- Every versioned product has `/<product>/v<major>/` folders. Published versions are permanent: fix typos in place,
  but never remove or rename a version folder or file.
- `/<product>/current/` is **generated at build time** by `hooks/current_alias.py` as a copy of the version set in
  `mkdocs.yml` under `extra.current_versions`. Do not commit files under `docs/<product>/current/`.
- File names stay the same across versions, so swapping `current` for `v1` (or back) in a URL always works.

Stable URLs:

| What | URL |
| -- | -- |
| MCP spec PDF, latest (give this to partners) | `https://dev.virtualvaults.com/mcp/current/virtual-vaults-mcp-specification.pdf` |
| MCP spec PDF, v1 | `https://dev.virtualvaults.com/mcp/v1/virtual-vaults-mcp-specification.pdf` |
| MCP spec web page, latest | `https://dev.virtualvaults.com/mcp/current/` |
| MCP spec web page, v1 | `https://dev.virtualvaults.com/mcp/v1/` |

## Publishing a new version

1. Copy `docs/<product>/v<n>/` to `docs/<product>/v<n+1>/` and update it.
2. Regenerate the PDF from the updated `index.md` and keep the same file name.
3. Set `extra.current_versions.<product>` to `v<n+1>` in `mkdocs.yml`, add the version to `nav`, and update
   `docs/<product>/index.md` and `changelog.md`.
4. After merging, create a GitHub Release tagged `<product>-v<major>.<minor>` (e.g. `mcp-v2.0`). Subscribers follow
   <https://github.com/virtualvaults/dev-virtualvaults-com/releases.atom>.

Generated specs from product repositories (e.g. OpenAPI JSON) should be committed by their CI into the matching
version folder, e.g. `docs/api/v1/openapi.json`.

## Custom domain

The site is served at `dev.virtualvaults.com`. The domain is configured in this repo's Settings > Pages, not in a
`CNAME` file: with the GitHub Actions source, GitHub ignores `CNAME` files, so do not add one. The github.io URL
(`https://virtualvaults.github.io/dev-virtualvaults-com/`) redirects to the custom domain.

Setup, for reference:

1. `virtualvaults.com` verified for the `virtualvaults` organization (Organization settings > Pages) via the TXT
   record `_github-pages-challenge-virtualvaults.virtualvaults.com`.
2. DNS record `CNAME dev -> virtualvaults.github.io`.
3. Custom domain `dev.virtualvaults.com` set in this repo's Settings > Pages, with **Enforce HTTPS** enabled once
   the certificate is issued.
4. `site_url` in `mkdocs.yml` set to `https://dev.virtualvaults.com/`. Internal links are relative, so changing the
   domain only requires updating `site_url` and the repo setting.
