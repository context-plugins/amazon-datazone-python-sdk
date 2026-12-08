<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataProducts — operations

Accessor: `client.data_products` · Source: `amazon_datazone/apis/data_products.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_products.create_data_product

- **Route**: `POST /v2/domains/{domainIdentifier}/data-products`
- **Auth**: `sigv4`
- **Signature**: `def create_data_product(domain_identifier: str, *, body: V2DomainsDataProductsRequest | V2DomainsDataProductsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateDataProductOutput`
- **Returns (raw)**: `ApiResult[CreateDataProductOutput, CreateDataProductErrorBody]`
- **Error**: `CreateDataProductErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDataProductsRequest` | `amazon_datazone/models/v2_domains_data_products_request.py` |
| `V2DomainsDataProductsRequestDict` | `amazon_datazone/models/v2_domains_data_products_request.py` |
| `CreateDataProductOutput` | `amazon_datazone/models/create_data_product_output.py` |
| `CreateDataProductErrorBody` | `amazon_datazone/errors/create_data_product_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.data_products.delete_data_product

- **Route**: `DELETE /v2/domains/{domainIdentifier}/data-products/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_data_product(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDataProductErrorBody]`
- **Error**: `DeleteDataProductErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataProductErrorBody` | `amazon_datazone/errors/delete_data_product_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.data_products.get_data_product

- **Route**: `GET /v2/domains/{domainIdentifier}/data-products/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_data_product(domain_identifier: str, identifier: str, *, revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `revision` — query
- **Returns (parsed)**: `GetDataProductOutput`
- **Returns (raw)**: `ApiResult[GetDataProductOutput, GetDataProductErrorBody]`
- **Error**: `GetDataProductErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataProductOutput` | `amazon_datazone/models/get_data_product_output.py` |
| `GetDataProductErrorBody` | `amazon_datazone/errors/get_data_product_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

