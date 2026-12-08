<!-- Generated file — do not edit; regenerated with the SDK. -->

# TimeSeriesDataPoints — operations

Accessor: `client.time_series_data_points` · Source: `amazon_datazone/apis/time_series_data_points.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.time_series_data_points.delete_time_series_data_points

- **Route**: `DELETE /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points`
- **Auth**: `sigv4`
- **Signature**: `def delete_time_series_data_points(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeVariantEbmuhkOrStr, form_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_identifier`, `entity_type`, `form_name`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_identifier` — path `entityIdentifier` · `entity_type` — path `entityType` · `form_name` — query `formName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTimeSeriesDataPointsErrorBody]`
- **Error**: `DeleteTimeSeriesDataPointsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeVariantEbmuhkOrStr` | `amazon_datazone/models/enums/entity_type_variant_ebmuhk.py` |
| `DeleteTimeSeriesDataPointsErrorBody` | `amazon_datazone/errors/delete_time_series_data_points_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.time_series_data_points.get_time_series_data_point

- **Route**: `GET /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_time_series_data_point(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeVariantEbmuhkOrStr, identifier: str, form_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_identifier`, `entity_type`, `identifier`, `form_name`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_identifier` — path `entityIdentifier` · `entity_type` — path `entityType` · `identifier` — path · `form_name` — query `formName`
- **Returns (parsed)**: `GetTimeSeriesDataPointOutput`
- **Returns (raw)**: `ApiResult[GetTimeSeriesDataPointOutput, GetTimeSeriesDataPointErrorBody]`
- **Error**: `GetTimeSeriesDataPointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeVariantEbmuhkOrStr` | `amazon_datazone/models/enums/entity_type_variant_ebmuhk.py` |
| `GetTimeSeriesDataPointOutput` | `amazon_datazone/models/get_time_series_data_point_output.py` |
| `GetTimeSeriesDataPointErrorBody` | `amazon_datazone/errors/get_time_series_data_point_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.time_series_data_points.list_time_series_data_points

- **Route**: `GET /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points`
- **Auth**: `sigv4`
- **Signature**: `def list_time_series_data_points(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeVariantEbmuhkOrStr, form_name: str, *, started_at: str | None = None, ended_at: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_identifier`, `entity_type`, `form_name`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_identifier` — path `entityIdentifier` · `entity_type` — path `entityType` · `form_name` — query `formName` · `started_at` — query `startedAt` · `ended_at` — query `endedAt` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListTimeSeriesDataPointsOutput`
- **Returns (raw)**: `ApiResult[ListTimeSeriesDataPointsOutput, ListTimeSeriesDataPointsErrorBody]`
- **Error**: `ListTimeSeriesDataPointsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeVariantEbmuhkOrStr` | `amazon_datazone/models/enums/entity_type_variant_ebmuhk.py` |
| `ListTimeSeriesDataPointsOutput` | `amazon_datazone/models/list_time_series_data_points_output.py` |
| `ListTimeSeriesDataPointsErrorBody` | `amazon_datazone/errors/list_time_series_data_points_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.time_series_data_points.post_time_series_data_points

- **Route**: `POST /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points`
- **Auth**: `sigv4`
- **Signature**: `def post_time_series_data_points(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeVariantEbmuhkOrStr, *, body: V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest | V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_identifier`, `entity_type`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_identifier` — path `entityIdentifier` · `entity_type` — path `entityType` · `body` — JSON body
- **Returns (parsed)**: `PostTimeSeriesDataPointsOutput`
- **Returns (raw)**: `ApiResult[PostTimeSeriesDataPointsOutput, PostTimeSeriesDataPointsErrorBody]`
- **Error**: `PostTimeSeriesDataPointsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeVariantEbmuhkOrStr` | `amazon_datazone/models/enums/entity_type_variant_ebmuhk.py` |
| `V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest` | `amazon_datazone/models/v2_domains_entities_entity_identifier_time_series_data_points_request.py` |
| `V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict` | `amazon_datazone/models/v2_domains_entities_entity_identifier_time_series_data_points_request.py` |
| `PostTimeSeriesDataPointsOutput` | `amazon_datazone/models/post_time_series_data_points_output.py` |
| `PostTimeSeriesDataPointsErrorBody` | `amazon_datazone/errors/post_time_series_data_points_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

