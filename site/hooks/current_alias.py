"""Generate /<product>/current/ as a build-time copy of the configured version.

Configured in mkdocs.yml under extra.current_versions, e.g. {"mcp": "v1"}.
Never commit files under docs/<product>/current/; they are generated.
"""

from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File


def on_files(files, config):
    for product, version in config.extra.get("current_versions", {}).items():
        version_prefix = f"{product}/{version}/"
        alias_prefix = f"{product}/current/"
        if files.get_file_from_path(f"{version_prefix}README.md") is None:
            raise PluginError(f"current_versions.{product} points to missing {version_prefix}README.md")
        if any(f.src_uri.startswith(alias_prefix) for f in files):
            raise PluginError(f"docs/{alias_prefix} is generated; remove its source files")
        for f in list(files):
            if f.src_uri.startswith(version_prefix):
                alias_uri = alias_prefix + f.src_uri[len(version_prefix):]
                files.append(File.generated(config, alias_uri, content=f.content_bytes))
    return files
