<!-- Generated file — do not edit; regenerated with the SDK. -->

# DomainUnits — operations

Accessor: `client.domain_units` · Source: `amazon_datazone/apis/domain_units.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domain_units.create_domain_unit

- **Route**: `POST /v2/domains/{domainIdentifier}/domain-units`
- **Auth**: `sigv4`
- **Signature**: `def create_domain_unit(domain_identifier: str, *, body: V2DomainsDomainUnitsRequest | V2DomainsDomainUnitsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateDomainUnitOutput`
- **Returns (raw)**: `ApiResult[CreateDomainUnitOutput, CreateDomainUnitErrorBody]`
- **Error**: `CreateDomainUnitErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDomainUnitsRequest` | `amazon_datazone/models/v2_domains_domain_units_request.py` |
| `V2DomainsDomainUnitsRequestDict` | `amazon_datazone/models/v2_domains_domain_units_request.py` |
| `CreateDomainUnitOutput` | `amazon_datazone/models/create_domain_unit_output.py` |
| `CreateDomainUnitErrorBody` | `amazon_datazone/errors/create_domain_unit_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.domain_units.delete_domain_unit

- **Route**: `DELETE /v2/domains/{domainIdentifier}/domain-units/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_domain_unit(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDomainUnitErrorBody]`
- **Error**: `DeleteDomainUnitErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainUnitErrorBody` | `amazon_datazone/errors/delete_domain_unit_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.domain_units.get_domain_unit

- **Route**: `GET /v2/domains/{domainIdentifier}/domain-units/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_domain_unit(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetDomainUnitOutput`
- **Returns (raw)**: `ApiResult[GetDomainUnitOutput, GetDomainUnitErrorBody]`
- **Error**: `GetDomainUnitErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainUnitOutput` | `amazon_datazone/models/get_domain_unit_output.py` |
| `GetDomainUnitErrorBody` | `amazon_datazone/errors/get_domain_unit_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.domain_units.list_domain_units_for_parent

- **Route**: `GET /v2/domains/{domainIdentifier}/domain-units`
- **Auth**: `sigv4`
- **Signature**: `def list_domain_units_for_parent(domain_identifier: str, parent_domain_unit_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `parent_domain_unit_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `parent_domain_unit_identifier` — query `parentDomainUnitIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDomainUnitsForParentOutput`
- **Returns (raw)**: `ApiResult[ListDomainUnitsForParentOutput, ListDomainUnitsForParentErrorBody]`
- **Error**: `ListDomainUnitsForParentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDomainUnitsForParentOutput` | `amazon_datazone/models/list_domain_units_for_parent_output.py` |
| `ListDomainUnitsForParentErrorBody` | `amazon_datazone/errors/list_domain_units_for_parent_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.domain_units.update_domain_unit

- **Route**: `PUT /v2/domains/{domainIdentifier}/domain-units/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_domain_unit(domain_identifier: str, identifier: str, *, body: V2DomainsDomainUnitsRequestUpdateDomainUnit | V2DomainsDomainUnitsRequestUpdateDomainUnitDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainUnitOutput`
- **Returns (raw)**: `ApiResult[UpdateDomainUnitOutput, UpdateDomainUnitErrorBody]`
- **Error**: `UpdateDomainUnitErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDomainUnitsRequestUpdateDomainUnit` | `amazon_datazone/models/v2_domains_domain_units_request_update_domain_unit.py` |
| `V2DomainsDomainUnitsRequestUpdateDomainUnitDict` | `amazon_datazone/models/v2_domains_domain_units_request_update_domain_unit.py` |
| `UpdateDomainUnitOutput` | `amazon_datazone/models/update_domain_unit_output.py` |
| `UpdateDomainUnitErrorBody` | `amazon_datazone/errors/update_domain_unit_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

