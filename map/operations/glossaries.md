<!-- Generated file — do not edit; regenerated with the SDK. -->

# Glossaries — operations

Accessor: `client.glossaries` · Source: `amazon_datazone/apis/glossaries.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.glossaries.create_glossary

- **Route**: `POST /v2/domains/{domainIdentifier}/glossaries`
- **Auth**: `sigv4`
- **Signature**: `def create_glossary(domain_identifier: str, *, body: V2DomainsGlossariesRequest | V2DomainsGlossariesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateGlossaryOutput`
- **Returns (raw)**: `ApiResult[CreateGlossaryOutput, CreateGlossaryErrorBody]`
- **Error**: `CreateGlossaryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsGlossariesRequest` | `amazon_datazone/models/v2_domains_glossaries_request.py` |
| `V2DomainsGlossariesRequestDict` | `amazon_datazone/models/v2_domains_glossaries_request.py` |
| `CreateGlossaryOutput` | `amazon_datazone/models/create_glossary_output.py` |
| `CreateGlossaryErrorBody` | `amazon_datazone/errors/create_glossary_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.glossaries.delete_glossary

- **Route**: `DELETE /v2/domains/{domainIdentifier}/glossaries/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_glossary(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteGlossaryErrorBody]`
- **Error**: `DeleteGlossaryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGlossaryErrorBody` | `amazon_datazone/errors/delete_glossary_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.glossaries.get_glossary

- **Route**: `GET /v2/domains/{domainIdentifier}/glossaries/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_glossary(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetGlossaryOutput`
- **Returns (raw)**: `ApiResult[GetGlossaryOutput, GetGlossaryErrorBody]`
- **Error**: `GetGlossaryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGlossaryOutput` | `amazon_datazone/models/get_glossary_output.py` |
| `GetGlossaryErrorBody` | `amazon_datazone/errors/get_glossary_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.glossaries.update_glossary

- **Route**: `PATCH /v2/domains/{domainIdentifier}/glossaries/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_glossary(domain_identifier: str, identifier: str, *, body: V2DomainsGlossariesRequestUpdateGlossary | V2DomainsGlossariesRequestUpdateGlossaryDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateGlossaryOutput`
- **Returns (raw)**: `ApiResult[UpdateGlossaryOutput, UpdateGlossaryErrorBody]`
- **Error**: `UpdateGlossaryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsGlossariesRequestUpdateGlossary` | `amazon_datazone/models/v2_domains_glossaries_request_update_glossary.py` |
| `V2DomainsGlossariesRequestUpdateGlossaryDict` | `amazon_datazone/models/v2_domains_glossaries_request_update_glossary.py` |
| `UpdateGlossaryOutput` | `amazon_datazone/models/update_glossary_output.py` |
| `UpdateGlossaryErrorBody` | `amazon_datazone/errors/update_glossary_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

