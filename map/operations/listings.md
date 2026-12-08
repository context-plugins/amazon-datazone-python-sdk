<!-- Generated file — do not edit; regenerated with the SDK. -->

# Listings — operations

Accessor: `client.listings` · Source: `amazon_datazone/apis/listings.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listings.create_listing_change_set

- **Route**: `POST /v2/domains/{domainIdentifier}/listings/change-set`
- **Auth**: `sigv4`
- **Signature**: `def create_listing_change_set(domain_identifier: str, *, body: V2DomainsListingsChangeSetRequest | V2DomainsListingsChangeSetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateListingChangeSetOutput`
- **Returns (raw)**: `ApiResult[CreateListingChangeSetOutput, CreateListingChangeSetErrorBody]`
- **Error**: `CreateListingChangeSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsListingsChangeSetRequest` | `amazon_datazone/models/v2_domains_listings_change_set_request.py` |
| `V2DomainsListingsChangeSetRequestDict` | `amazon_datazone/models/v2_domains_listings_change_set_request.py` |
| `CreateListingChangeSetOutput` | `amazon_datazone/models/create_listing_change_set_output.py` |
| `CreateListingChangeSetErrorBody` | `amazon_datazone/errors/create_listing_change_set_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.listings.delete_listing

- **Route**: `DELETE /v2/domains/{domainIdentifier}/listings/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_listing(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteListingErrorBody]`
- **Error**: `DeleteListingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteListingErrorBody` | `amazon_datazone/errors/delete_listing_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.listings.get_listing

- **Route**: `GET /v2/domains/{domainIdentifier}/listings/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_listing(domain_identifier: str, identifier: str, *, listing_revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `listing_revision` — query `listingRevision`
- **Returns (parsed)**: `GetListingOutput`
- **Returns (raw)**: `ApiResult[GetListingOutput, GetListingErrorBody]`
- **Error**: `GetListingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetListingOutput` | `amazon_datazone/models/get_listing_output.py` |
| `GetListingErrorBody` | `amazon_datazone/errors/get_listing_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.listings.search_listings

- **Route**: `POST /v2/domains/{domainIdentifier}/listings/search`
- **Auth**: `sigv4`
- **Signature**: `def search_listings(domain_identifier: str, *, body: V2DomainsListingsSearchRequest | V2DomainsListingsSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `SearchListingsOutput`
- **Returns (raw)**: `ApiResult[SearchListingsOutput, SearchListingsErrorBody]`
- **Error**: `SearchListingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsListingsSearchRequest` | `amazon_datazone/models/v2_domains_listings_search_request.py` |
| `V2DomainsListingsSearchRequestDict` | `amazon_datazone/models/v2_domains_listings_search_request.py` |
| `SearchListingsOutput` | `amazon_datazone/models/search_listings_output.py` |
| `SearchListingsErrorBody` | `amazon_datazone/errors/search_listings_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

