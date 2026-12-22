# Site tooling (maintainers)

Internal notes for Virtual Vaults maintainers. The documentation content lives in [`../docs`](../docs) and is
written in GitHub-flavoured Markdown, so it reads well on github.com. This folder holds the
[MkDocs Material](https://squidfunk.github.io/mkdocs-material/) configuration that renders the same content at
<https://dev.virtualvaults.com/>. `.github/workflows/pages.yml` builds the site on pull requests and deploys it to
GitHub Pages on every push to `main`.

```text
site/
  mkdocs.yml               Site config: docs_dir ../docs, output in site/build/, nav, current versions
  requirements.txt         Pinned MkDocs versions
  hooks/current_alias.py   Generates /<product>/current/ at build time
  hooks/home_template.py   Renders the home page with overrides/home.html
  scripts/openapi_to_markdown.py  Generates docs/api/v<n>/README.md from openapi.json
  overrides/               Theme overrides:
    main.html              Touch icons (favicon-180/192/512.png)
    home.html              Site-only landing page (hero and cards); docs/README.md is the GitHub version
    stylesheets/brand.css  Brand colours (dark and light schemes), rounded tables and code blocks
    assets/branding/       Wordmark (white for the navy header, navy for light backgrounds) and favicons
```

## Branding

The look follows www.virtualvaults.com: navy `#15184F` / `#0D0F31`, accent blue `#2828D7`, beige `#F9F8F7` /
`#F2EEEB` / `#ECE6E1`. Light mode (beige) is the default for every reader, regardless of OS setting; dark mode is
available via the toggle in the header, and the browser remembers the choice. The website font (Söhne) is licensed
and must not be shipped; the site uses Inter and JetBrains Mono instead. The header shows the white wordmark at all
widths (on narrow screens after the menu button) instead of the site title. If you change the home page cards in
`overrides/home.html`, update the links in `docs/README.md` too.

## Local preview and build

Run from the repository root:

```powershell
python -m venv .venv
.venv\Scripts\pip install -r site\requirements.txt
.venv\Scripts\mkdocs serve -f site\mkdocs.yml          # preview at http://127.0.0.1:8000/
.venv\Scripts\mkdocs build --strict -f site\mkdocs.yml # same check as CI, output in site\build\
```

## Writing pages

- Each folder's page is `README.md` (no `index.md`). GitHub shows it when browsing the folder, and MkDocs renders it
  as the folder's `index.html`.
- Use GitHub-flavoured Markdown only: headings, tables, lists, fenced code blocks, links. Don't use MkDocs-only syntax
  (admonitions, tabs, attribute lists) or GitHub alerts (`> [!NOTE]`); neither renders on both.
- Link between pages with relative links to the `.md` file, e.g. link to `v1/README.md` from `docs/mcp/README.md`. These work on GitHub and on
  the site.
- `current/` folders exist only on the site, so link to them with absolute URLs
  (`https://dev.virtualvaults.com/mcp/current/`). On GitHub, link to the current version folder directly.

## Structure and URL scheme

```text
docs/
  README.md                    Home
  mcp/                         MCP connector
    README.md                  Overview: current version, versions table, stable links
    changelog.md
    v1/                        One folder per major version (v1, v2, ...); never rename or delete
      README.md                Specification (Markdown source of truth)
      virtual-vaults-mcp-specification.pdf
  api/                         Public API
    README.md                  Overview: current version, access, versions table, stable links
    changelog.md
    v1/
      openapi.json             OpenAPI specification (source of truth)
      README.md                Reference generated from openapi.json; don't edit by hand
```

Rules:

- Paths are lowercase kebab-case, no spaces. Product folders are short slugs (`mcp`, `api`).
- Every versioned product has `/<product>/v<major>/` folders. Published versions are permanent: fix typos in place,
  but never remove or rename a version folder or file.
- `/<product>/current/` is generated at build time by `hooks/current_alias.py` as a copy of the version set in
  `mkdocs.yml` under `extra.current_versions`. Don't commit files under `docs/<product>/current/`; the build fails if
  you do.
- File names stay the same across versions, so swapping `current` for `v1` (or back) in a URL always works.

Stable URLs:

| What | URL |
| -- | -- |
| MCP spec PDF, latest (give this to partners) | `https://dev.virtualvaults.com/mcp/current/virtual-vaults-mcp-specification.pdf` |
| MCP spec PDF, v1 | `https://dev.virtualvaults.com/mcp/v1/virtual-vaults-mcp-specification.pdf` |
| MCP spec web page, latest | `https://dev.virtualvaults.com/mcp/current/` |
| MCP spec web page, v1 | `https://dev.virtualvaults.com/mcp/v1/` |
| API reference, latest | `https://dev.virtualvaults.com/api/current/` |
| OpenAPI specification, latest | `https://dev.virtualvaults.com/api/current/openapi.json` |
| OpenAPI specification, v1 | `https://dev.virtualvaults.com/api/v1/openapi.json` |

## Public API reference

`docs/api/v<n>/openapi.json` is the source of truth. `docs/api/v<n>/README.md` is generated from it, so it reads
well on GitHub and on the site. After changing `openapi.json`, regenerate the reference from the repository root:

```powershell
python site\scripts\openapi_to_markdown.py docs\api\v1\openapi.json docs\api\v1\README.md
```

CI runs the same command with `--check` and fails if the committed reference is out of date. The script documents
only the versioned paths (`/v1/...`); the unversioned aliases are mentioned once. Never publish internal hosts: the
`servers` entry must be `https://api.virtualvaults.com`.

## Publishing a new version

1. Copy `docs/<product>/v<n>/` to `docs/<product>/v<n+1>/` and update it.
2. MCP: regenerate the PDF from the updated `README.md` and keep the same file name. API: replace `openapi.json`
   and regenerate `README.md` with the script above (also add the new version to the `--check` step in
   `.github/workflows/pages.yml`).
3. In `site/mkdocs.yml`, set `extra.current_versions.<product>` to `v<n+1>` and add the version to `nav`.
4. Update `docs/<product>/README.md` (current version, versions table), `docs/<product>/changelog.md` and the root
   `README.md`.
5. After merging, create a GitHub Release tagged `<product>-v<major>.<minor>` (e.g. `mcp-v2.0`, `api-v2.0`).
   Subscribers follow <https://github.com/virtualvaults/dev-virtualvaults-com/releases.atom>.

Generated specs from product repositories (e.g. OpenAPI JSON) should be committed by their CI into the matching
version folder, e.g. `docs/api/v1/openapi.json`, together with the regenerated `README.md`.

## Custom domain

The site is served at `dev.virtualvaults.com`. The domain is configured in this repo's Settings > Pages, not in a
`CNAME` file: with the GitHub Actions source, GitHub ignores `CNAME` files, so don't add one. The github.io URL
(`https://virtualvaults.github.io/dev-virtualvaults-com/`) redirects to the custom domain.

Setup, for reference:

1. `virtualvaults.com` verified for the `virtualvaults` organization (Organization settings > Pages) via the TXT
   record `_github-pages-challenge-virtualvaults.virtualvaults.com`.
2. DNS record `CNAME dev -> virtualvaults.github.io`.
3. Custom domain `dev.virtualvaults.com` set in this repo's Settings > Pages, with **Enforce HTTPS** enabled once
   the certificate is issued.
4. `site_url` in `site/mkdocs.yml` set to `https://dev.virtualvaults.com/`. Internal links are relative, so
   changing the domain only requires updating `site_url` and the repo setting.
