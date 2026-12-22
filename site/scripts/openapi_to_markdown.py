"""Generate the GitHub-flavoured Markdown API reference from an OpenAPI 3.x file.

Usage, from the repository root:
    python site/scripts/openapi_to_markdown.py docs/api/v1/openapi.json docs/api/v1/README.md
    python site/scripts/openapi_to_markdown.py docs/api/v1/openapi.json docs/api/v1/README.md --check

--check exits with 1 if the README is out of date (CI runs this). Uses the standard library only.
Only versioned paths (/v<n>/...) are documented; the unversioned aliases are mentioned once.
"""

import argparse
import json
import re
import sys
from pathlib import Path

METHOD_ORDER = ["get", "post", "put", "patch", "delete"]
PREFERRED_CONTENT = ["application/json", "application/octet-stream"]
SUPPORT_URL = "https://support.virtualvaults.com/"
LOGIN_URL = "https://login.virtualvaults.com/"


def cell(text):
    return (text or "").replace("|", "&#124;").replace("\n", " ").strip()


def sentence(text):
    text = (text or "").strip()
    return text if not text or text.endswith(".") else text + "."


def type_of(schema):
    if not schema:
        return ""
    if "$ref" in schema:
        name = schema["$ref"].rsplit("/", 1)[-1]
        return f"[{name}](#{name.lower()})"
    kind = schema.get("type")
    if kind == "array":
        return f"Array of {type_of(schema.get('items', {}))}"
    kinds = kind if isinstance(kind, list) else [kind] if kind else []
    names = []
    for k in kinds:
        if k == "null":
            continue
        if schema.get("format") and k in ("string", "integer", "number"):
            k = f"{k} ({schema['format']})"
        names.append(k)
    text = " or ".join(names) or "any"
    return f"{text} or null" if "null" in kinds else text


def pick_content(content):
    if not content:
        return None, None
    for media in PREFERRED_CONTENT:
        if media in content:
            return media, content[media].get("schema")
    media = next(iter(content))
    return media, content[media].get("schema")


def restrictions(schema):
    notes = []
    if schema.get("minLength") is not None:
        notes.append(f"Minimum length {schema['minLength']}.")
    if schema.get("enum"):
        notes.append("One of " + ", ".join(f"`{v}`" for v in schema["enum"]) + ".")
    return " ".join(notes)


def render_operation(path, method, op, lines):
    lines += [f"### {method.upper()} {path}", ""]
    description = sentence(op.get("description") or op.get("summary"))
    if description:
        lines += [description, ""]

    params = op.get("parameters", [])
    if params:
        with_desc = any(p.get("description") for p in params)
        lines += [
            "| Parameter | In | Type | Required |" + (" Description |" if with_desc else ""),
            "| -- | -- | -- | -- |" + (" -- |" if with_desc else ""),
        ]
        for p in params:
            required = "Yes" if p.get("required") else "No"
            row = f"| `{p['name']}` | {p['in']} | {type_of(p.get('schema'))} | {required} |"
            lines.append(row + (f" {cell(p.get('description'))} |" if with_desc else ""))
        lines.append("")

    body = op.get("requestBody")
    if body:
        media, schema = pick_content(body.get("content"))
        required = "required" if body.get("required") else "optional"
        lines += [f"Request body ({required}, `{media}`): {type_of(schema)}", ""]

    lines += ["| Status | Description | Response body |", "| -- | -- | -- |"]
    for status, response in sorted(op.get("responses", {}).items()):
        media, schema = pick_content(response.get("content"))
        if schema:
            payload = f"{type_of(schema)} (`{media}`)"
        elif media == "application/octet-stream":
            payload = f"Binary file (`{media}`)"
        elif media:
            payload = f"`{media}`"
        else:
            payload = "None"
        lines.append(f"| {status} | {cell(response.get('description'))} | {payload} |")
    lines.append("")


def render_schema(name, schema, lines):
    lines += [f"### {name}", ""]
    if schema.get("description"):
        lines += [sentence(schema["description"]), ""]
    props = schema.get("properties", {})
    if not props:
        lines += [f"Type: {type_of(schema)}", ""]
        return
    required = set(schema.get("required", []))
    descriptions = {
        prop: " ".join(filter(None, [sentence(s.get("description")), restrictions(s)])) for prop, s in props.items()
    }
    with_desc = any(descriptions.values())
    lines += [
        "| Property | Type | Required |" + (" Description |" if with_desc else ""),
        "| -- | -- | -- |" + (" -- |" if with_desc else ""),
    ]
    for prop, prop_schema in props.items():
        req = "Yes" if prop in required else "No"
        row = f"| `{prop}` | {type_of(prop_schema)} | {req} |"
        lines.append(row + (f" {cell(descriptions[prop])} |" if with_desc else ""))
    lines.append("")


def render(spec):
    info = spec.get("info", {})
    paths = {p: v for p, v in spec.get("paths", {}).items() if re.match(r"^/v\d+/", p)}
    lines = [
        "<!-- Generated from openapi.json by site/scripts/openapi_to_markdown.py. Do not edit by hand. -->",
        "",
        f"# {info.get('title', 'API reference')} {info.get('version', '')}".rstrip(),
        "",
    ]
    if info.get("description"):
        lines += [sentence(info["description"]), ""]
    lines += [
        f"The machine-readable specification is available as [openapi.json](openapi.json) "
        f"(OpenAPI {spec.get('openapi', '3')}).",
        "",
        "## Base URL",
        "",
        "| Server | Description |",
        "| -- | -- |",
    ]
    for server in spec.get("servers", []):
        lines.append(f"| `{server['url']}` | {cell(server.get('description'))} |")
    lines += [
        "",
        "Every operation is available both with a version prefix (for example `/v1/Tenants`) and without one "
        "(`/Tenants`). Use the versioned paths documented below.",
        "",
        "## Authentication",
        "",
    ]
    for name, scheme in spec.get("components", {}).get("securitySchemes", {}).items():
        if scheme.get("type") == "http" and scheme.get("scheme") == "bearer":
            fmt = f" ({scheme['bearerFormat']})" if scheme.get("bearerFormat") else ""
            lines += [
                f"The API uses HTTP bearer authentication{fmt}. Send an access token issued by "
                f"<{LOGIN_URL}> on every request:",
                "",
                "```http",
                "Authorization: Bearer <access_token>",
                "```",
                "",
            ]
        else:
            lines += [f"Security scheme `{name}`: {scheme.get('type')}.", ""]
    lines += [
        "Tokens are issued to OAuth clients registered by Virtual Vaults. To request access, contact "
        f"[Virtual Vaults support]({SUPPORT_URL}).",
        "",
        "Errors are returned as [ProblemDetails](#problemdetails) objects.",
        "",
    ]

    def method_key(item):
        return METHOD_ORDER.index(item[0]) if item[0] in METHOD_ORDER else len(METHOD_ORDER)

    tags = [t["name"] for t in spec.get("tags", [])]
    for item in paths.values():
        for op in item.values():
            tags += [t for t in op.get("tags", ["Other"]) if t not in tags]
    for tag in tags:
        ops = [
            (path, method, op)
            for path, item in paths.items()
            for method, op in sorted(item.items(), key=method_key)
            if tag in op.get("tags", ["Other"])
        ]
        if ops:
            lines += [f"## {tag}", ""]
            for path, method, op in ops:
                render_operation(path, method, op, lines)

    schemas = spec.get("components", {}).get("schemas", {})
    if schemas:
        lines += ["## Schemas", ""]
        for name, schema in schemas.items():
            render_schema(name, schema, lines)

    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("openapi", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--check", action="store_true", help="fail if the output is out of date")
    args = parser.parse_args()

    text = render(json.loads(args.openapi.read_text(encoding="utf-8")))
    if args.check:
        current = args.output.read_text(encoding="utf-8").replace("\r\n", "\n") if args.output.exists() else ""
        if current != text:
            print(f"{args.output} is out of date; rerun without --check to regenerate it")
            return 1
        print(f"{args.output} is up to date")
        return 0
    args.output.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
