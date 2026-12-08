<!-- Generated file — do not edit; regenerated with the SDK. -->

# FormTypes — operations

Accessor: `client.form_types` · Source: `amazon_datazone/apis/form_types.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.form_types.create_form_type

- **Route**: `POST /v2/domains/{domainIdentifier}/form-types`
- **Auth**: `sigv4`
- **Signature**: `def create_form_type(domain_identifier: str, *, body: V2DomainsFormTypesRequest | V2DomainsFormTypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateFormTypeOutput`
- **Returns (raw)**: `ApiResult[CreateFormTypeOutput, CreateFormTypeErrorBody]`
- **Error**: `CreateFormTypeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsFormTypesRequest` | `amazon_datazone/models/v2_domains_form_types_request.py` |
| `V2DomainsFormTypesRequestDict` | `amazon_datazone/models/v2_domains_form_types_request.py` |
| `CreateFormTypeOutput` | `amazon_datazone/models/create_form_type_output.py` |
| `CreateFormTypeErrorBody` | `amazon_datazone/errors/create_form_type_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.form_types.delete_form_type

- **Route**: `DELETE /v2/domains/{domainIdentifier}/form-types/{formTypeIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_form_type(domain_identifier: str, form_type_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `form_type_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `form_type_identifier` — path `formTypeIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFormTypeErrorBody]`
- **Error**: `DeleteFormTypeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFormTypeErrorBody` | `amazon_datazone/errors/delete_form_type_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.form_types.get_form_type

- **Route**: `GET /v2/domains/{domainIdentifier}/form-types/{formTypeIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_form_type(domain_identifier: str, form_type_identifier: str, *, revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `form_type_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `form_type_identifier` — path `formTypeIdentifier` · `revision` — query
- **Returns (parsed)**: `GetFormTypeOutput`
- **Returns (raw)**: `ApiResult[GetFormTypeOutput, GetFormTypeErrorBody]`
- **Error**: `GetFormTypeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFormTypeOutput` | `amazon_datazone/models/get_form_type_output.py` |
| `GetFormTypeErrorBody` | `amazon_datazone/errors/get_form_type_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

