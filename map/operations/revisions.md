<!-- Generated file — do not edit; regenerated with the SDK. -->

# Revisions — operations

Accessor: `client.revisions` · Source: `amazon_datazone/apis/revisions.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.revisions.create_asset_revision

- **Route**: `POST /v2/domains/{domainIdentifier}/assets/{identifier}/revisions`
- **Auth**: `sigv4`
- **Signature**: `def create_asset_revision(domain_identifier: str, identifier: str, *, body: V2DomainsAssetsRevisionsRequest | V2DomainsAssetsRevisionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `CreateAssetRevisionOutput`
- **Returns (raw)**: `ApiResult[CreateAssetRevisionOutput, CreateAssetRevisionErrorBody]`
- **Error**: `CreateAssetRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsAssetsRevisionsRequest` | `amazon_datazone/models/v2_domains_assets_revisions_request.py` |
| `V2DomainsAssetsRevisionsRequestDict` | `amazon_datazone/models/v2_domains_assets_revisions_request.py` |
| `CreateAssetRevisionOutput` | `amazon_datazone/models/create_asset_revision_output.py` |
| `CreateAssetRevisionErrorBody` | `amazon_datazone/errors/create_asset_revision_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.revisions.create_data_product_revision

- **Route**: `POST /v2/domains/{domainIdentifier}/data-products/{identifier}/revisions`
- **Auth**: `sigv4`
- **Signature**: `def create_data_product_revision(domain_identifier: str, identifier: str, *, body: V2DomainsDataProductsRevisionsRequest | V2DomainsDataProductsRevisionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `CreateDataProductRevisionOutput`
- **Returns (raw)**: `ApiResult[CreateDataProductRevisionOutput, CreateDataProductRevisionErrorBody]`
- **Error**: `CreateDataProductRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDataProductsRevisionsRequest` | `amazon_datazone/models/v2_domains_data_products_revisions_request.py` |
| `V2DomainsDataProductsRevisionsRequestDict` | `amazon_datazone/models/v2_domains_data_products_revisions_request.py` |
| `CreateDataProductRevisionOutput` | `amazon_datazone/models/create_data_product_revision_output.py` |
| `CreateDataProductRevisionErrorBody` | `amazon_datazone/errors/create_data_product_revision_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.revisions.list_asset_revisions

- **Route**: `GET /v2/domains/{domainIdentifier}/assets/{identifier}/revisions`
- **Auth**: `sigv4`
- **Signature**: `def list_asset_revisions(domain_identifier: str, identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAssetRevisionsOutput`
- **Returns (raw)**: `ApiResult[ListAssetRevisionsOutput, ListAssetRevisionsErrorBody]`
- **Error**: `ListAssetRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAssetRevisionsOutput` | `amazon_datazone/models/list_asset_revisions_output.py` |
| `ListAssetRevisionsErrorBody` | `amazon_datazone/errors/list_asset_revisions_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.revisions.list_data_product_revisions

- **Route**: `GET /v2/domains/{domainIdentifier}/data-products/{identifier}/revisions`
- **Auth**: `sigv4`
- **Signature**: `def list_data_product_revisions(domain_identifier: str, identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDataProductRevisionsOutput`
- **Returns (raw)**: `ApiResult[ListDataProductRevisionsOutput, ListDataProductRevisionsErrorBody]`
- **Error**: `ListDataProductRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataProductRevisionsOutput` | `amazon_datazone/models/list_data_product_revisions_output.py` |
| `ListDataProductRevisionsErrorBody` | `amazon_datazone/errors/list_data_product_revisions_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

