<!-- Generated file — do not edit; regenerated with the SDK. -->

# Runs — operations

Accessor: `client.runs` · Source: `amazon_datazone/apis/runs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.runs.list_data_source_runs

- **Route**: `GET /v2/domains/{domainIdentifier}/data-sources/{dataSourceIdentifier}/runs`
- **Auth**: `sigv4`
- **Signature**: `def list_data_source_runs(domain_identifier: str, data_source_identifier: str, *, status: StatusListDataSourceRunsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `data_source_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `data_source_identifier` — path `dataSourceIdentifier` · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDataSourceRunsOutput`
- **Returns (raw)**: `ApiResult[ListDataSourceRunsOutput, ListDataSourceRunsErrorBody]`
- **Error**: `ListDataSourceRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListDataSourceRunsOrStr` | `amazon_datazone/models/enums/status_list_data_source_runs.py` |
| `ListDataSourceRunsOutput` | `amazon_datazone/models/list_data_source_runs_output.py` |
| `ListDataSourceRunsErrorBody` | `amazon_datazone/errors/list_data_source_runs_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.runs.list_job_runs

- **Route**: `GET /v2/domains/{domainIdentifier}/jobs/{jobIdentifier}/runs`
- **Auth**: `sigv4`
- **Signature**: `def list_job_runs(domain_identifier: str, job_identifier: str, *, status: StatusListJobRunsOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `job_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `job_identifier` — path `jobIdentifier` · `status` — query · `sort_order` — query `sortOrder` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListJobRunsOutput`
- **Returns (raw)**: `ApiResult[ListJobRunsOutput, ListJobRunsErrorBody]`
- **Error**: `ListJobRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListJobRunsOrStr` | `amazon_datazone/models/enums/status_list_job_runs.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListJobRunsOutput` | `amazon_datazone/models/list_job_runs_output.py` |
| `ListJobRunsErrorBody` | `amazon_datazone/errors/list_job_runs_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.runs.start_data_source_run

- **Route**: `POST /v2/domains/{domainIdentifier}/data-sources/{dataSourceIdentifier}/runs`
- **Auth**: `sigv4`
- **Signature**: `def start_data_source_run(domain_identifier: str, data_source_identifier: str, *, body: V2DomainsDataSourcesRunsRequest | V2DomainsDataSourcesRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `data_source_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `data_source_identifier` — path `dataSourceIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartDataSourceRunOutput`
- **Returns (raw)**: `ApiResult[StartDataSourceRunOutput, StartDataSourceRunErrorBody]`
- **Error**: `StartDataSourceRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDataSourcesRunsRequest` | `amazon_datazone/models/v2_domains_data_sources_runs_request.py` |
| `V2DomainsDataSourcesRunsRequestDict` | `amazon_datazone/models/v2_domains_data_sources_runs_request.py` |
| `StartDataSourceRunOutput` | `amazon_datazone/models/start_data_source_run_output.py` |
| `StartDataSourceRunErrorBody` | `amazon_datazone/errors/start_data_source_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

