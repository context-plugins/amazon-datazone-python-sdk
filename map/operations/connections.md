<!-- Generated file — do not edit; regenerated with the SDK. -->

# Connections — operations

Accessor: `client.connections` · Source: `amazon_datazone/apis/connections.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connections.create_connection

- **Route**: `POST /v2/domains/{domainIdentifier}/connections`
- **Auth**: `sigv4`
- **Signature**: `def create_connection(domain_identifier: str, *, body: V2DomainsConnectionsRequest | V2DomainsConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateConnectionOutput`
- **Returns (raw)**: `ApiResult[CreateConnectionOutput, CreateConnectionErrorBody]`
- **Error**: `CreateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsConnectionsRequest` | `amazon_datazone/models/v2_domains_connections_request.py` |
| `V2DomainsConnectionsRequestDict` | `amazon_datazone/models/v2_domains_connections_request.py` |
| `CreateConnectionOutput` | `amazon_datazone/models/create_connection_output.py` |
| `CreateConnectionErrorBody` | `amazon_datazone/errors/create_connection_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.connections.delete_connection

- **Route**: `DELETE /v2/domains/{domainIdentifier}/connections/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_connection(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `DeleteConnectionOutput`
- **Returns (raw)**: `ApiResult[DeleteConnectionOutput, DeleteConnectionErrorBody]`
- **Error**: `DeleteConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectionOutput` | `amazon_datazone/models/delete_connection_output.py` |
| `DeleteConnectionErrorBody` | `amazon_datazone/errors/delete_connection_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.connections.get_connection

- **Route**: `GET /v2/domains/{domainIdentifier}/connections/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_connection(domain_identifier: str, identifier: str, *, with_secret: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `with_secret` — query `withSecret`
- **Returns (parsed)**: `GetConnectionOutput`
- **Returns (raw)**: `ApiResult[GetConnectionOutput, GetConnectionErrorBody]`
- **Error**: `GetConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectionOutput` | `amazon_datazone/models/get_connection_output.py` |
| `GetConnectionErrorBody` | `amazon_datazone/errors/get_connection_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.connections.list_connections

- **Route**: `GET /v2/domains/{domainIdentifier}/connections`
- **Auth**: `sigv4`
- **Signature**: `def list_connections(domain_identifier: str, *, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, name: str | None = None, environment_identifier: str | None = None, project_identifier: str | None = None, type_: TypeListConnectionsOrStr | None = None, scope: ScopeListConnectionsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `name` — query · `environment_identifier` — query `environmentIdentifier` · `project_identifier` — query `projectIdentifier` · `type_` — query `type` · `scope` — query
- **Returns (parsed)**: `ListConnectionsOutput`
- **Returns (raw)**: `ApiResult[ListConnectionsOutput, ListConnectionsErrorBody]`
- **Error**: `ListConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `amazon_datazone/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `TypeListConnectionsOrStr` | `amazon_datazone/models/enums/type_list_connections.py` |
| `ScopeListConnectionsOrStr` | `amazon_datazone/models/enums/scope_list_connections.py` |
| `ListConnectionsOutput` | `amazon_datazone/models/list_connections_output.py` |
| `ListConnectionsErrorBody` | `amazon_datazone/errors/list_connections_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.connections.update_connection

- **Route**: `PATCH /v2/domains/{domainIdentifier}/connections/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_connection(domain_identifier: str, identifier: str, *, body: V2DomainsConnectionsRequestUpdateConnection | V2DomainsConnectionsRequestUpdateConnectionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateConnectionOutput`
- **Returns (raw)**: `ApiResult[UpdateConnectionOutput, UpdateConnectionErrorBody]`
- **Error**: `UpdateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsConnectionsRequestUpdateConnection` | `amazon_datazone/models/v2_domains_connections_request_update_connection.py` |
| `V2DomainsConnectionsRequestUpdateConnectionDict` | `amazon_datazone/models/v2_domains_connections_request_update_connection.py` |
| `UpdateConnectionOutput` | `amazon_datazone/models/update_connection_output.py` |
| `UpdateConnectionErrorBody` | `amazon_datazone/errors/update_connection_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

