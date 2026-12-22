# Virtual Vaults MCP specification

[Download as PDF](virtual-vaults-mcp-specification.pdf)

The connector provides read-only access to documents in Virtual Vaults Workspaces and Data Rooms. It returns document listings, search matches, extracted page text and metadata. It does not download original files or change data.

## Connection and authentication

| Setting | Value |
| -- | -- |
| MCP endpoint | `https://mcp.virtualvaults.com/mcp` |
| Transport | Stateless Streamable HTTP over HTTPS |
| Protected resource metadata | [RFC 9728 metadata](https://mcp.virtualvaults.com/.well-known/oauth-protected-resource/mcp) |
| Authorization server | `https://login.virtualvaults.com/` (Auth0) |
| Authorization server metadata | [RFC 8414 metadata](https://login.virtualvaults.com/.well-known/oauth-authorization-server) |
| OAuth flow | Authorization Code with PKCE (`S256`) |
| OAuth resource and token audience | `https://mcp.virtualvaults.com/mcp` |
| Required OAuth scope | `mcp:tools` |

1. Connect to the MCP endpoint. An unauthenticated request returns `401` with a `WWW-Authenticate` header pointing to the protected resource metadata.
2. Discover the authorization server and use its authorization and token endpoints. The client must be configured for this resource. The authorization server advertises support for OAuth Client ID Metadata Documents (CIMD). The MCP server does not host a client registration or callback endpoint.
3. Use the Authorization Code flow with PKCE. The user signs in to Virtual Vaults and authorizes access. Request the MCP URL as the OAuth `resource` and include `mcp:tools` in `scope`.
4. Send the resulting access token on each MCP request as `Authorization: Bearer <access_token>`. An invalid or expired token returns `401`. A valid token missing `mcp:tools` returns `403` with `insufficient_scope`.

`list_projects` is available after sign-in and does not require consent for a specific Workspace or Data Room. The other tools require the user's role to permit access, MCP access to be enabled for that Workspace or Data Room, and the user's consent for the integration there. If a Data Room requires a disclaimer, the user must accept it in Virtual Vaults first. Existing document permissions still apply.

## Tools

Arguments are sent as a JSON object in `tools/call`. Argument names are case-sensitive.

### `list_projects`

Returns the projects available to the signed-in user, including associated Workspace and Data Room IDs.

| Argument | JSON type | Required | Format and restrictions |
| -- | -- | -- | -- |
| `reason` | String | Yes | Free text explaining why the tool is being called. |

### `list_documents`

Returns the documents and folder structure accessible in one Workspace or Data Room.

| Argument | JSON type | Required | Format and restrictions |
| -- | -- | -- | -- |
| `tenantId` | String | Yes | `dr:<vaultId>` for a Data Room or `ws:<workspaceId>` for a Workspace. The ID suffix must be a positive integer. |
| `reason` | String | Yes | Free text explaining why the tool is being called. |

### `search_documents`

Returns matching documents from a text search in one Workspace or Data Room.

| Argument | JSON type | Required | Format and restrictions |
| -- | -- | -- | -- |
| `tenantId` | String | Yes | `dr:<vaultId>` or `ws:<workspaceId>`, where the ID is a positive integer. |
| `searchTerm` | String | Yes | Nonblank keyword or phrase. This searches document text, not categories. |
| `reason` | String | Yes | Free text explaining why the tool is being called. |
| `maxResults` | Integer or null | No | Integer from `1` to `500`, inclusive. Omit or pass `null` to use the default of `20`. |

### `get_document_content`

Returns extracted text for the specified pages of a document. Original files are not returned.

| Argument | JSON type | Required | Format and restrictions |
| -- | -- | -- | -- |
| `tenantId` | String | Yes | `dr:<vaultId>` or `ws:<workspaceId>`, where the ID is a positive integer. |
| `documentId` | String | Yes | A document ID belonging to the specified tenant. |
| `startPage` | Integer | Yes | Inclusive page number, starting at `1`. Must be no greater than `endPage`. |
| `endPage` | Integer | Yes | Inclusive page number within the document's page count. |
| `reason` | String | Yes | Free text explaining why the tool is being called. |

### `get_document_metadata`

Returns available metadata for specified documents.

| Argument | JSON type | Required | Format and restrictions |
| -- | -- | -- | -- |
| `tenantId` | String | Yes | `dr:<vaultId>` or `ws:<workspaceId>`, where the ID is a positive integer. |
| `documentIds` | Array of strings | Yes | One or more document IDs belonging to the specified tenant. Provide an array, even for one ID. |
| `reason` | String | Yes | Free text explaining why the tool is being called. |
