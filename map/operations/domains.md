<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domains — operations

Accessor: `client.domains` · Source: `amazon_datazone/apis/domains.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domains.create_domain

- **Route**: `POST /v2/domains`
- **Auth**: `sigv4`
- **Signature**: `def create_domain(*, body: V2DomainsRequest | V2DomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDomainOutput`
- **Returns (raw)**: `ApiResult[CreateDomainOutput, CreateDomainErrorBody]`
- **Error**: `CreateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsRequest` | `amazon_datazone/models/v2_domains_request.py` |
| `V2DomainsRequestDict` | `amazon_datazone/models/v2_domains_request.py` |
| `CreateDomainOutput` | `amazon_datazone/models/create_domain_output.py` |
| `CreateDomainErrorBody` | `amazon_datazone/errors/create_domain_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.domains.delete_domain

- **Route**: `DELETE /v2/domains/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain(identifier: str, *, client_token: str | None = None, skip_deletion_check: bool | None = None, cascade_delete: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path · `client_token` — query `clientToken` · `skip_deletion_check` — query `skipDeletionCheck` · `cascade_delete` — query `cascadeDelete`
- **Returns (parsed)**: `DeleteDomainOutput`
- **Returns (raw)**: `ApiResult[DeleteDomainOutput, DeleteDomainErrorBody]`
- **Error**: `DeleteDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainOutput` | `amazon_datazone/models/delete_domain_output.py` |
| `DeleteDomainErrorBody` | `amazon_datazone/errors/delete_domain_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.domains.get_domain

- **Route**: `GET /v2/domains/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_domain(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path
- **Returns (parsed)**: `GetDomainOutput`
- **Returns (raw)**: `ApiResult[GetDomainOutput, GetDomainErrorBody]`
- **Error**: `GetDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainOutput` | `amazon_datazone/models/get_domain_output.py` |
| `GetDomainErrorBody` | `amazon_datazone/errors/get_domain_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.domains.list_domains

- **Route**: `GET /v2/domains`
- **Auth**: `sigv4`
- **Signature**: `def list_domains(*, status: StatusListDomainsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDomainsOutput`
- **Returns (raw)**: `ApiResult[ListDomainsOutput, ListDomainsErrorBody]`
- **Error**: `ListDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListDomainsOrStr` | `amazon_datazone/models/enums/status_list_domains.py` |
| `ListDomainsOutput` | `amazon_datazone/models/list_domains_output.py` |
| `ListDomainsErrorBody` | `amazon_datazone/errors/list_domains_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.domains.update_domain

- **Route**: `PUT /v2/domains/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_domain(identifier: str, *, client_token: str | None = None, body: V2DomainsRequestUpdateDomain | V2DomainsRequestUpdateDomainDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path · `client_token` — query `clientToken` · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainOutput`
- **Returns (raw)**: `ApiResult[UpdateDomainOutput, UpdateDomainErrorBody]`
- **Error**: `UpdateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsRequestUpdateDomain` | `amazon_datazone/models/v2_domains_request_update_domain.py` |
| `V2DomainsRequestUpdateDomainDict` | `amazon_datazone/models/v2_domains_request_update_domain.py` |
| `UpdateDomainOutput` | `amazon_datazone/models/update_domain_output.py` |
| `UpdateDomainErrorBody` | `amazon_datazone/errors/update_domain_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

