"""Render the site home page with overrides/home.html (hero and cards).

docs/README.md stays plain Markdown for github.com; no front matter is needed there.
"""


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "README.md":
        page.meta["template"] = "home.html"
        page.meta["hide"] = ["navigation", "toc"]
    return markdown
