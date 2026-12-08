<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataSources — operations

Accessor: `client.data_sources` · Source: `amazon_datazone/apis/data_sources.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_sources.create_data_source

- **Route**: `POST /v2/domains/{domainIdentifier}/data-sources`
- **Auth**: `sigv4`
- **Signature**: `def create_data_source(domain_identifier: str, *, body: V2DomainsDataSourcesRequest | V2DomainsDataSourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateDataSourceOutput`
- **Returns (raw)**: `ApiResult[CreateDataSourceOutput, CreateDataSourceErrorBody]`
- **Error**: `CreateDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDataSourcesRequest` | `amazon_datazone/models/v2_domains_data_sources_request.py` |
| `V2DomainsDataSourcesRequestDict` | `amazon_datazone/models/v2_domains_data_sources_request.py` |
| `CreateDataSourceOutput` | `amazon_datazone/models/create_data_source_output.py` |
| `CreateDataSourceErrorBody` | `amazon_datazone/errors/create_data_source_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.data_sources.delete_data_source

- **Route**: `DELETE /v2/domains/{domainIdentifier}/data-sources/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_data_source(domain_identifier: str, identifier: str, *, client_token: str | None = None, retain_permissions_on_revoke_failure: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `client_token` — query `clientToken` · `retain_permissions_on_revoke_failure` — query `retainPermissionsOnRevokeFailure`
- **Returns (parsed)**: `DeleteDataSourceOutput`
- **Returns (raw)**: `ApiResult[DeleteDataSourceOutput, DeleteDataSourceErrorBody]`
- **Error**: `DeleteDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataSourceOutput` | `amazon_datazone/models/delete_data_source_output.py` |
| `DeleteDataSourceErrorBody` | `amazon_datazone/errors/delete_data_source_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.data_sources.get_data_source

- **Route**: `GET /v2/domains/{domainIdentifier}/data-sources/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_data_source(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetDataSourceOutput`
- **Returns (raw)**: `ApiResult[GetDataSourceOutput, GetDataSourceErrorBody]`
- **Error**: `GetDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataSourceOutput` | `amazon_datazone/models/get_data_source_output.py` |
| `GetDataSourceErrorBody` | `amazon_datazone/errors/get_data_source_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.data_sources.list_data_sources

- **Route**: `GET /v2/domains/{domainIdentifier}/data-sources`
- **Auth**: `sigv4`
- **Signature**: `def list_data_sources(domain_identifier: str, project_identifier: str, *, environment_identifier: str | None = None, connection_identifier: str | None = None, type_: str | None = None, status: StatusListDataSourcesOrStr | None = None, name: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `project_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `project_identifier` — query `projectIdentifier` · `environment_identifier` — query `environmentIdentifier` · `connection_identifier` — query `connectionIdentifier` · `type_` — query `type` · `status` — query · `name` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDataSourcesOutput`
- **Returns (raw)**: `ApiResult[ListDataSourcesOutput, ListDataSourcesErrorBody]`
- **Error**: `ListDataSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListDataSourcesOrStr` | `amazon_datazone/models/enums/status_list_data_sources.py` |
| `ListDataSourcesOutput` | `amazon_datazone/models/list_data_sources_output.py` |
| `ListDataSourcesErrorBody` | `amazon_datazone/errors/list_data_sources_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.data_sources.update_data_source

- **Route**: `PATCH /v2/domains/{domainIdentifier}/data-sources/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_data_source(domain_identifier: str, identifier: str, *, body: V2DomainsDataSourcesRequestUpdateDataSource | V2DomainsDataSourcesRequestUpdateDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateDataSourceOutput`
- **Returns (raw)**: `ApiResult[UpdateDataSourceOutput, UpdateDataSourceErrorBody]`
- **Error**: `UpdateDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDataSourcesRequestUpdateDataSource` | `amazon_datazone/models/v2_domains_data_sources_request_update_data_source.py` |
| `V2DomainsDataSourcesRequestUpdateDataSourceDict` | `amazon_datazone/models/v2_domains_data_sources_request_update_data_source.py` |
| `UpdateDataSourceOutput` | `amazon_datazone/models/update_data_source_output.py` |
| `UpdateDataSourceErrorBody` | `amazon_datazone/errors/update_data_source_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

