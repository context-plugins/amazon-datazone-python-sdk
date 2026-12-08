<!-- Generated file — do not edit; regenerated with the SDK. -->

# GlossaryTerms — operations

Accessor: `client.glossary_terms` · Source: `amazon_datazone/apis/glossary_terms.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.glossary_terms.create_glossary_term

- **Route**: `POST /v2/domains/{domainIdentifier}/glossary-terms`
- **Auth**: `sigv4`
- **Signature**: `def create_glossary_term(domain_identifier: str, *, body: V2DomainsGlossaryTermsRequest | V2DomainsGlossaryTermsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateGlossaryTermOutput`
- **Returns (raw)**: `ApiResult[CreateGlossaryTermOutput, CreateGlossaryTermErrorBody]`
- **Error**: `CreateGlossaryTermErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsGlossaryTermsRequest` | `amazon_datazone/models/v2_domains_glossary_terms_request.py` |
| `V2DomainsGlossaryTermsRequestDict` | `amazon_datazone/models/v2_domains_glossary_terms_request.py` |
| `CreateGlossaryTermOutput` | `amazon_datazone/models/create_glossary_term_output.py` |
| `CreateGlossaryTermErrorBody` | `amazon_datazone/errors/create_glossary_term_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.glossary_terms.delete_glossary_term

- **Route**: `DELETE /v2/domains/{domainIdentifier}/glossary-terms/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_glossary_term(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteGlossaryTermErrorBody]`
- **Error**: `DeleteGlossaryTermErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGlossaryTermErrorBody` | `amazon_datazone/errors/delete_glossary_term_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.glossary_terms.get_glossary_term

- **Route**: `GET /v2/domains/{domainIdentifier}/glossary-terms/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_glossary_term(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetGlossaryTermOutput`
- **Returns (raw)**: `ApiResult[GetGlossaryTermOutput, GetGlossaryTermErrorBody]`
- **Error**: `GetGlossaryTermErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGlossaryTermOutput` | `amazon_datazone/models/get_glossary_term_output.py` |
| `GetGlossaryTermErrorBody` | `amazon_datazone/errors/get_glossary_term_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.glossary_terms.update_glossary_term

- **Route**: `PATCH /v2/domains/{domainIdentifier}/glossary-terms/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_glossary_term(domain_identifier: str, identifier: str, *, body: V2DomainsGlossaryTermsRequestUpdateGlossaryTerm | V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateGlossaryTermOutput`
- **Returns (raw)**: `ApiResult[UpdateGlossaryTermOutput, UpdateGlossaryTermErrorBody]`
- **Error**: `UpdateGlossaryTermErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsGlossaryTermsRequestUpdateGlossaryTerm` | `amazon_datazone/models/v2_domains_glossary_terms_request_update_glossary_term.py` |
| `V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict` | `amazon_datazone/models/v2_domains_glossary_terms_request_update_glossary_term.py` |
| `UpdateGlossaryTermOutput` | `amazon_datazone/models/update_glossary_term_output.py` |
| `UpdateGlossaryTermErrorBody` | `amazon_datazone/errors/update_glossary_term_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

