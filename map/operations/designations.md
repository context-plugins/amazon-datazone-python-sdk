<!-- Generated file — do not edit; regenerated with the SDK. -->

# Designations — operations

Accessor: `client.designations` · Source: `amazon_datazone/apis/designations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.designations.create_designation

- **Route**: `POST /v2/domains/{domainIdentifier}/designations`
- **Auth**: `sigv4`
- **Signature**: `def create_designation(domain_identifier: str, *, body: V2DomainsDesignationsRequest | V2DomainsDesignationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateDesignationOutput`
- **Returns (raw)**: `ApiResult[CreateDesignationOutput, CreateDesignationErrorBody]`
- **Error**: `CreateDesignationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDesignationsRequest` | `amazon_datazone/models/v2_domains_designations_request.py` |
| `V2DomainsDesignationsRequestDict` | `amazon_datazone/models/v2_domains_designations_request.py` |
| `CreateDesignationOutput` | `amazon_datazone/models/create_designation_output.py` |
| `CreateDesignationErrorBody` | `amazon_datazone/errors/create_designation_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.designations.delete_designation

- **Route**: `DELETE /v2/domains/{domainIdentifier}/designations/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_designation(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDesignationErrorBody]`
- **Error**: `DeleteDesignationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDesignationErrorBody` | `amazon_datazone/errors/delete_designation_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.designations.get_designation

- **Route**: `GET /v2/domains/{domainIdentifier}/designations/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_designation(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetDesignationOutput`
- **Returns (raw)**: `ApiResult[GetDesignationOutput, GetDesignationErrorBody]`
- **Error**: `GetDesignationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDesignationOutput` | `amazon_datazone/models/get_designation_output.py` |
| `GetDesignationErrorBody` | `amazon_datazone/errors/get_designation_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.designations.list_designations

- **Route**: `GET /v2/domains/{domainIdentifier}/designations`
- **Auth**: `sigv4`
- **Signature**: `def list_designations(domain_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDesignationsOutput`
- **Returns (raw)**: `ApiResult[ListDesignationsOutput, ListDesignationsErrorBody]`
- **Error**: `ListDesignationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDesignationsOutput` | `amazon_datazone/models/list_designations_output.py` |
| `ListDesignationsErrorBody` | `amazon_datazone/errors/list_designations_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.designations.update_designation

- **Route**: `PATCH /v2/domains/{domainIdentifier}/designations/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_designation(domain_identifier: str, identifier: str, *, body: V2DomainsDesignationsRequestUpdateDesignation | V2DomainsDesignationsRequestUpdateDesignationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateDesignationOutput`
- **Returns (raw)**: `ApiResult[UpdateDesignationOutput, UpdateDesignationErrorBody]`
- **Error**: `UpdateDesignationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDesignationsRequestUpdateDesignation` | `amazon_datazone/models/v2_domains_designations_request_update_designation.py` |
| `V2DomainsDesignationsRequestUpdateDesignationDict` | `amazon_datazone/models/v2_domains_designations_request_update_designation.py` |
| `UpdateDesignationOutput` | `amazon_datazone/models/update_designation_output.py` |
| `UpdateDesignationErrorBody` | `amazon_datazone/errors/update_designation_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

