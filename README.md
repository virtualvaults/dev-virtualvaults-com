# Virtual Vaults developer documentation

Technical documentation for developers and third parties integrating with [Virtual Vaults](https://www.virtualvaults.com/).
You can read it here on GitHub or on the documentation site at <https://dev.virtualvaults.com/>.

> **Looking for product information?**
> - **MCP connector**: setup and help for end users at <https://www.virtualvaults.com/mcp>
> - **Virtual Vaults API**: product information at <https://www.virtualvaults.com/api>
>
> This repository contains the technical specifications for developers and integration partners.

## Available documentation

| Product | Description | Documentation |
| -- | -- | -- |
| MCP connector | Read-only access to documents in Virtual Vaults Workspaces and Data Rooms for AI clients, using the Model Context Protocol. | [Overview](docs/mcp/README.md) |
| Public API | REST API for integration partners: tenants, document trees and files, and Q&A questions. | [Overview](docs/api/README.md) |

### MCP connector

- Setting up or using the connector as an end user: <https://www.virtualvaults.com/mcp>. The connector is
  available in Microsoft 365 Copilot, ChatGPT and Claude.
- Current specification (v1): [read on GitHub](docs/mcp/v1/README.md) or [download the PDF](docs/mcp/v1/virtual-vaults-mcp-specification.pdf)
- Stable links that always point to the latest version:
  - Web page: <https://dev.virtualvaults.com/mcp/current/>
  - PDF: <https://dev.virtualvaults.com/mcp/current/virtual-vaults-mcp-specification.pdf>
- [Versions and changelog](docs/mcp/changelog.md)
- Building a custom MCP client? Contact [Virtual Vaults support](https://support.virtualvaults.com/) to arrange
  access. We prefer OAuth Client ID Metadata Documents (CIMD) for client registration.

### Public API

- Product information: <https://www.virtualvaults.com/api>
- Current reference (v1): [read on GitHub](docs/api/v1/README.md) or [download the OpenAPI specification](docs/api/v1/openapi.json)
- Stable links that always point to the latest version:
  - Web page: <https://dev.virtualvaults.com/api/current/>
  - OpenAPI: <https://dev.virtualvaults.com/api/current/openapi.json>
- [Versions and changelog](docs/api/changelog.md)
- API access requires an OAuth client issued by Virtual Vaults. To build a custom integration, contact
  [Virtual Vaults support](https://support.virtualvaults.com/) to request access.

## Updates

New versions are announced as [GitHub Releases](https://github.com/virtualvaults/dev-virtualvaults-com/releases).
Subscribe to the [release feed](https://github.com/virtualvaults/dev-virtualvaults-com/releases.atom) to be notified.

## Support

This repository is maintained by Virtual Vaults. Pull requests are not accepted. For questions about this
documentation or about integrating with Virtual Vaults, contact [Virtual Vaults support](https://support.virtualvaults.com/).

## Licence

The documentation content in this repository is licensed under the
[Creative Commons Attribution 4.0 International licence (CC BY 4.0)](LICENSE).
Virtual Vaults names and logos are trademarks of Virtual Vaults and are not covered by this licence.
