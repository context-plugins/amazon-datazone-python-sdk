<!-- Generated file — do not edit; regenerated with the SDK. -->

# Filters — operations

Accessor: `client.filters` · Source: `amazon_datazone/apis/filters.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.filters.create_asset_filter

- **Route**: `POST /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters`
- **Auth**: `sigv4`
- **Signature**: `def create_asset_filter(domain_identifier: str, asset_identifier: str, *, body: V2DomainsAssetsFiltersRequest | V2DomainsAssetsFiltersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `asset_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `asset_identifier` — path `assetIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateAssetFilterOutput`
- **Returns (raw)**: `ApiResult[CreateAssetFilterOutput, CreateAssetFilterErrorBody]`
- **Error**: `CreateAssetFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsAssetsFiltersRequest` | `amazon_datazone/models/v2_domains_assets_filters_request.py` |
| `V2DomainsAssetsFiltersRequestDict` | `amazon_datazone/models/v2_domains_assets_filters_request.py` |
| `CreateAssetFilterOutput` | `amazon_datazone/models/create_asset_filter_output.py` |
| `CreateAssetFilterErrorBody` | `amazon_datazone/errors/create_asset_filter_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.filters.delete_asset_filter

- **Route**: `DELETE /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_asset_filter(domain_identifier: str, asset_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `asset_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `asset_identifier` — path `assetIdentifier` · `identifier` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteAssetFilterErrorBody]`
- **Error**: `DeleteAssetFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAssetFilterErrorBody` | `amazon_datazone/errors/delete_asset_filter_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.filters.get_asset_filter

- **Route**: `GET /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_asset_filter(domain_identifier: str, asset_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `asset_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `asset_identifier` — path `assetIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetAssetFilterOutput`
- **Returns (raw)**: `ApiResult[GetAssetFilterOutput, GetAssetFilterErrorBody]`
- **Error**: `GetAssetFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAssetFilterOutput` | `amazon_datazone/models/get_asset_filter_output.py` |
| `GetAssetFilterErrorBody` | `amazon_datazone/errors/get_asset_filter_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.filters.list_asset_filters

- **Route**: `GET /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters`
- **Auth**: `sigv4`
- **Signature**: `def list_asset_filters(domain_identifier: str, asset_identifier: str, *, status: StatusListAssetFiltersOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `asset_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `asset_identifier` — path `assetIdentifier` · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAssetFiltersOutput`
- **Returns (raw)**: `ApiResult[ListAssetFiltersOutput, ListAssetFiltersErrorBody]`
- **Error**: `ListAssetFiltersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListAssetFiltersOrStr` | `amazon_datazone/models/enums/status_list_asset_filters.py` |
| `ListAssetFiltersOutput` | `amazon_datazone/models/list_asset_filters_output.py` |
| `ListAssetFiltersErrorBody` | `amazon_datazone/errors/list_asset_filters_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.filters.update_asset_filter

- **Route**: `PATCH /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_asset_filter(domain_identifier: str, asset_identifier: str, identifier: str, *, body: V2DomainsAssetsFiltersIdentifierRequest | V2DomainsAssetsFiltersIdentifierRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `asset_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `asset_identifier` — path `assetIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateAssetFilterOutput`
- **Returns (raw)**: `ApiResult[UpdateAssetFilterOutput, UpdateAssetFilterErrorBody]`
- **Error**: `UpdateAssetFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsAssetsFiltersIdentifierRequest` | `amazon_datazone/models/v2_domains_assets_filters_identifier_request.py` |
| `V2DomainsAssetsFiltersIdentifierRequestDict` | `amazon_datazone/models/v2_domains_assets_filters_identifier_request.py` |
| `UpdateAssetFilterOutput` | `amazon_datazone/models/update_asset_filter_output.py` |
| `UpdateAssetFilterErrorBody` | `amazon_datazone/errors/update_asset_filter_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

