<!-- Generated file — do not edit; regenerated with the SDK. -->

# AssetTypes — operations

Accessor: `client.asset_types` · Source: `amazon_datazone/apis/asset_types.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.asset_types.create_asset_type

- **Route**: `POST /v2/domains/{domainIdentifier}/asset-types`
- **Auth**: `sigv4`
- **Signature**: `def create_asset_type(domain_identifier: str, *, body: V2DomainsAssetTypesRequest | V2DomainsAssetTypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateAssetTypeOutput`
- **Returns (raw)**: `ApiResult[CreateAssetTypeOutput, CreateAssetTypeErrorBody]`
- **Error**: `CreateAssetTypeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsAssetTypesRequest` | `amazon_datazone/models/v2_domains_asset_types_request.py` |
| `V2DomainsAssetTypesRequestDict` | `amazon_datazone/models/v2_domains_asset_types_request.py` |
| `CreateAssetTypeOutput` | `amazon_datazone/models/create_asset_type_output.py` |
| `CreateAssetTypeErrorBody` | `amazon_datazone/errors/create_asset_type_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.asset_types.delete_asset_type

- **Route**: `DELETE /v2/domains/{domainIdentifier}/asset-types/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_asset_type(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAssetTypeErrorBody]`
- **Error**: `DeleteAssetTypeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAssetTypeErrorBody` | `amazon_datazone/errors/delete_asset_type_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.asset_types.get_asset_type

- **Route**: `GET /v2/domains/{domainIdentifier}/asset-types/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_asset_type(domain_identifier: str, identifier: str, *, revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `revision` — query
- **Returns (parsed)**: `GetAssetTypeOutput`
- **Returns (raw)**: `ApiResult[GetAssetTypeOutput, GetAssetTypeErrorBody]`
- **Error**: `GetAssetTypeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAssetTypeOutput` | `amazon_datazone/models/get_asset_type_output.py` |
| `GetAssetTypeErrorBody` | `amazon_datazone/errors/get_asset_type_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

