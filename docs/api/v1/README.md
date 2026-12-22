<!-- Generated from openapi.json by site/scripts/openapi_to_markdown.py. Do not edit by hand. -->

# Virtual Vaults Public API v1

API for integration partners.

The machine-readable specification is available as [openapi.json](openapi.json) (OpenAPI 3.2.0).

## Base URL

| Server | Description |
| -- | -- |
| `https://api.virtualvaults.com` | Virtual Vaults Public API |

Every operation is available both with a version prefix (for example `/v1/Tenants`) and without one (`/Tenants`). Use the versioned paths documented below.

## Authentication

The API uses HTTP bearer authentication (Json Web Token). Send an access token issued by <https://login.virtualvaults.com/> on every request:

```http
Authorization: Bearer <access_token>
```

Tokens are issued to OAuth clients registered by Virtual Vaults. To request access, contact [Virtual Vaults support](https://support.virtualvaults.com/).

Errors are returned as [ProblemDetails](#problemdetails) objects.

## Documents

### GET /v1/Tenants/{tenantId}/Documents

Returns the directories and documents as tree.

| Parameter | In | Type | Required |
| -- | -- | -- | -- |
| `tenantId` | path | string | Yes |

| Status | Description | Response body |
| -- | -- | -- |
| 200 | OK | Array of [DirectoryModel](#directorymodel) (`application/json`) |
| 400 | Bad Request | [ProblemDetails](#problemdetails) (`application/json`) |
| 403 | Forbidden | [ProblemDetails](#problemdetails) (`application/json`) |

### GET /v1/Tenants/{tenantId}/Documents/{documentId}/File

Returns the binary of a document.

| Parameter | In | Type | Required |
| -- | -- | -- | -- |
| `tenantId` | path | string | Yes |
| `documentId` | path | string | Yes |

| Status | Description | Response body |
| -- | -- | -- |
| 200 | OK | Binary file (`application/octet-stream`) |
| 400 | Bad Request | [ProblemDetails](#problemdetails) (`application/octet-stream`) |
| 403 | Forbidden | [ProblemDetails](#problemdetails) (`application/octet-stream`) |

## Questions

### GET /v1/Tenants/{tenantId}/Questions

Gets all questions in the data room's Q&A module for given user.

| Parameter | In | Type | Required |
| -- | -- | -- | -- |
| `tenantId` | path | string | Yes |

| Status | Description | Response body |
| -- | -- | -- |
| 200 | OK | Array of [QuestionListItem](#questionlistitem) (`application/json`) |
| 400 | Bad Request | [ProblemDetails](#problemdetails) (`application/json`) |
| 401 | Unauthorized | [ProblemDetails](#problemdetails) (`application/json`) |
| 403 | Forbidden | [ProblemDetails](#problemdetails) (`application/json`) |
| 404 | Not Found | [ProblemDetails](#problemdetails) (`application/json`) |

### POST /v1/Tenants/{tenantId}/Questions

Drafts a single question into the data room's Q&A module.

| Parameter | In | Type | Required |
| -- | -- | -- | -- |
| `tenantId` | path | string | Yes |
| `Idempotency-Key` | header | string | No |

Request body (required, `application/json`): [CreateDraftQuestionRequest](#createdraftquestionrequest)

| Status | Description | Response body |
| -- | -- | -- |
| 201 | Created | [CreateDraftQuestionResponse](#createdraftquestionresponse) (`application/json`) |
| 400 | Bad Request | [ProblemDetails](#problemdetails) (`application/json`) |
| 401 | Unauthorized | [ProblemDetails](#problemdetails) (`application/json`) |
| 403 | Forbidden | [ProblemDetails](#problemdetails) (`application/json`) |
| 404 | Not Found | [ProblemDetails](#problemdetails) (`application/json`) |
| 409 | Conflict | [ProblemDetails](#problemdetails) (`application/json`) |

## Tenants

### GET /v1/Tenants

Returns the tenants the user has access to.

| Status | Description | Response body |
| -- | -- | -- |
| 200 | OK | Array of [TenantModel](#tenantmodel) (`application/json`) |
| 401 | Unauthorized | [ProblemDetails](#problemdetails) (`application/json`) |

### POST /v1/Tenants/{tenantId}/Link

Adds a tenant, sendConfirmationEmail will be defaulted to false when not provided.

| Parameter | In | Type | Required |
| -- | -- | -- | -- |
| `tenantId` | path | string | Yes |

Request body (optional, `application/json`): any

| Status | Description | Response body |
| -- | -- | -- |
| 201 | Created | [LinkModel](#linkmodel) (`application/json`) |
| 400 | Bad Request | [ProblemDetails](#problemdetails) (`application/json`) |
| 401 | Unauthorized | [ProblemDetails](#problemdetails) (`application/json`) |
| 403 | Forbidden | [ProblemDetails](#problemdetails) (`application/json`) |

### GET /v1/Tenants/{tenantId}/Features

Returns the features enabled for the tenant.

| Parameter | In | Type | Required |
| -- | -- | -- | -- |
| `tenantId` | path | string | Yes |

| Status | Description | Response body |
| -- | -- | -- |
| 200 | OK | [TenantFeatureModel](#tenantfeaturemodel) (`application/json`) |
| 401 | Unauthorized | [ProblemDetails](#problemdetails) (`application/json`) |

## Schemas

### AddLinkRequestModel

| Property | Type | Required |
| -- | -- | -- |
| `sendConfirmationEmail` | boolean | No |

### CreateDraftQuestionRequest

| Property | Type | Required | Description |
| -- | -- | -- | -- |
| `questionReference` | string | Yes | Reference to the question, must be a node reference. |
| `text` | string | Yes | Minimum length 1. |
| `emailAddress` | string or null | No | Email address of the user asking the question, optional. If provided, system will attempt to set this as question asker. If not provided, question asker will be the user who made the connection. |
| `priority` | string or null | No | Priority of the question, optional. Can be 'Medium', or 'High'. |

### CreateDraftQuestionResponse

| Property | Type | Required |
| -- | -- | -- |
| `questionId` | string | Yes |
| `status` | string | Yes |
| `drafterEmailAddress` | string | Yes |
| `createdAt` | string (date-time) | Yes |
| `priority` | string | Yes |
| `questionText` | string | Yes |
| `questionReference` | string or null | No |

### DirectoryModel

| Property | Type | Required |
| -- | -- | -- |
| `id` | string | Yes |
| `name` | string | Yes |
| `index` | string or null | No |
| `description` | string or null | No |
| `documents` | Array of [DocumentModel](#documentmodel) | No |
| `directories` | Array of [DirectoryModel](#directorymodel) | No |

### DocumentModel

| Property | Type | Required |
| -- | -- | -- |
| `id` | string | Yes |
| `name` | string | Yes |
| `fileExtension` | string | Yes |
| `size` | integer (int64) or string (int64) or null | No |
| `index` | string or null | No |
| `canDownload` | boolean | Yes |
| `lastModifiedAt` | string (date-time) | Yes |
| `description` | string or null | No |

### LinkModel

| Property | Type | Required |
| -- | -- | -- |
| `id` | string | Yes |
| `isLinked` | boolean | Yes |
| `optInUrl` | string | Yes |

### ProblemDetails

| Property | Type | Required |
| -- | -- | -- |
| `type` | string or null | No |
| `title` | string or null | No |
| `status` | integer (int32) or string (int32) or null | No |
| `detail` | string or null | No |
| `instance` | string or null | No |

### QuestionListItem

| Property | Type | Required |
| -- | -- | -- |
| `questionId` | string | Yes |
| `status` | string | Yes |
| `drafterEmailAddress` | string | Yes |
| `createdAt` | string (date-time) | Yes |
| `priority` | string | Yes |
| `questionText` | string | Yes |
| `questionReference` | string or null | No |
| `messageNumber` | string or null | No |

### TenantFeatureModel

| Property | Type | Required |
| -- | -- | -- |
| `draftQuestionEnabled` | boolean | Yes |
| `listQuestionsEnabled` | boolean | Yes |

### TenantModel

| Property | Type | Required |
| -- | -- | -- |
| `id` | string | Yes |
| `name` | string | Yes |
| `type` | string | Yes |
| `isLinked` | boolean | Yes |
| `isLinkingAllowed` | boolean | Yes |
