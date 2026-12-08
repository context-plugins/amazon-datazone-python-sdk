<!-- Generated file — do not edit; regenerated with the SDK. -->

# NotebookRuns — operations

Accessor: `client.notebook_runs` · Source: `amazon_datazone/apis/notebook_runs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notebook_runs.get_notebook_run

- **Route**: `GET /v2/domains/{domainIdentifier}/notebook-runs/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_notebook_run(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetNotebookRunOutput`
- **Returns (raw)**: `ApiResult[GetNotebookRunOutput, GetNotebookRunErrorBody]`
- **Error**: `GetNotebookRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNotebookRunOutput` | `amazon_datazone/models/get_notebook_run_output.py` |
| `GetNotebookRunErrorBody` | `amazon_datazone/errors/get_notebook_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.notebook_runs.list_notebook_runs

- **Route**: `GET /v2/domains/{domainIdentifier}/notebook-runs`
- **Auth**: `sigv4`
- **Signature**: `def list_notebook_runs(domain_identifier: str, owning_project_identifier: str, *, notebook_identifier: str | None = None, status: StatusListNotebookRunsOrStr | None = None, schedule_identifier: str | None = None, max_results: int | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `owning_project_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `owning_project_identifier` — query `owningProjectIdentifier` · `notebook_identifier` — query `notebookIdentifier` · `status` — query · `schedule_identifier` — query `scheduleIdentifier` · `max_results` — query `maxResults` · `sort_order` — query `sortOrder` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListNotebookRunsOutput`
- **Returns (raw)**: `ApiResult[ListNotebookRunsOutput, ListNotebookRunsErrorBody]`
- **Error**: `ListNotebookRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListNotebookRunsOrStr` | `amazon_datazone/models/enums/status_list_notebook_runs.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListNotebookRunsOutput` | `amazon_datazone/models/list_notebook_runs_output.py` |
| `ListNotebookRunsErrorBody` | `amazon_datazone/errors/list_notebook_runs_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.notebook_runs.start_notebook_run

- **Route**: `POST /v2/domains/{domainIdentifier}/notebook-runs`
- **Auth**: `sigv4`
- **Signature**: `def start_notebook_run(domain_identifier: str, *, body: V2DomainsNotebookRunsRequest | V2DomainsNotebookRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartNotebookRunOutput`
- **Returns (raw)**: `ApiResult[StartNotebookRunOutput, StartNotebookRunErrorBody]`
- **Error**: `StartNotebookRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsNotebookRunsRequest` | `amazon_datazone/models/v2_domains_notebook_runs_request.py` |
| `V2DomainsNotebookRunsRequestDict` | `amazon_datazone/models/v2_domains_notebook_runs_request.py` |
| `StartNotebookRunOutput` | `amazon_datazone/models/start_notebook_run_output.py` |
| `StartNotebookRunErrorBody` | `amazon_datazone/errors/start_notebook_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

