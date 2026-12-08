<!-- Generated file — do not edit; regenerated with the SDK. -->

# Notebooks — operations

Accessor: `client.notebooks` · Source: `amazon_datazone/apis/notebooks.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notebooks.create_notebook

- **Route**: `POST /v2/domains/{domainIdentifier}/notebooks`
- **Auth**: `sigv4`
- **Signature**: `def create_notebook(domain_identifier: str, *, body: V2DomainsNotebooksRequest | V2DomainsNotebooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateNotebookOutput`
- **Returns (raw)**: `ApiResult[CreateNotebookOutput, CreateNotebookErrorBody]`
- **Error**: `CreateNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsNotebooksRequest` | `amazon_datazone/models/v2_domains_notebooks_request.py` |
| `V2DomainsNotebooksRequestDict` | `amazon_datazone/models/v2_domains_notebooks_request.py` |
| `CreateNotebookOutput` | `amazon_datazone/models/create_notebook_output.py` |
| `CreateNotebookErrorBody` | `amazon_datazone/errors/create_notebook_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.notebooks.delete_notebook

- **Route**: `DELETE /v2/domains/{domainIdentifier}/notebooks/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_notebook(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteNotebookErrorBody]`
- **Error**: `DeleteNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteNotebookErrorBody` | `amazon_datazone/errors/delete_notebook_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.notebooks.get_notebook

- **Route**: `GET /v2/domains/{domainIdentifier}/notebooks/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_notebook(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetNotebookOutput`
- **Returns (raw)**: `ApiResult[GetNotebookOutput, GetNotebookErrorBody]`
- **Error**: `GetNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNotebookOutput` | `amazon_datazone/models/get_notebook_output.py` |
| `GetNotebookErrorBody` | `amazon_datazone/errors/get_notebook_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.notebooks.list_notebooks

- **Route**: `GET /v2/domains/{domainIdentifier}/notebooks`
- **Auth**: `sigv4`
- **Signature**: `def list_notebooks(domain_identifier: str, owning_project_identifier: str, *, max_results: int | None = None, sort_order: SortOrderOrStr | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, status: StatusListNotebooksOrStr | None = None, type_: TypeListNotebooksOrStr | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `owning_project_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `owning_project_identifier` — query `owningProjectIdentifier` · `max_results` — query `maxResults` · `sort_order` — query `sortOrder` · `sort_by` — query `sortBy` · `status` — query · `type_` — query `type` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListNotebooksOutput`
- **Returns (raw)**: `ApiResult[ListNotebooksOutput, ListNotebooksErrorBody]`
- **Error**: `ListNotebooksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `SortByAmazonDataZoneNotebooksApiOrStr` | `amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py` |
| `StatusListNotebooksOrStr` | `amazon_datazone/models/enums/status_list_notebooks.py` |
| `TypeListNotebooksOrStr` | `amazon_datazone/models/enums/type_list_notebooks.py` |
| `ListNotebooksOutput` | `amazon_datazone/models/list_notebooks_output.py` |
| `ListNotebooksErrorBody` | `amazon_datazone/errors/list_notebooks_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.notebooks.update_notebook

- **Route**: `PATCH /v2/domains/{domainIdentifier}/notebooks/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_notebook(domain_identifier: str, identifier: str, *, body: V2DomainsNotebooksRequestUpdateNotebook | V2DomainsNotebooksRequestUpdateNotebookDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateNotebookOutput`
- **Returns (raw)**: `ApiResult[UpdateNotebookOutput, UpdateNotebookErrorBody]`
- **Error**: `UpdateNotebookErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsNotebooksRequestUpdateNotebook` | `amazon_datazone/models/v2_domains_notebooks_request_update_notebook.py` |
| `V2DomainsNotebooksRequestUpdateNotebookDict` | `amazon_datazone/models/v2_domains_notebooks_request_update_notebook.py` |
| `UpdateNotebookOutput` | `amazon_datazone/models/update_notebook_output.py` |
| `UpdateNotebookErrorBody` | `amazon_datazone/errors/update_notebook_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

