<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccountPools — operations

Accessor: `client.account_pools` · Source: `amazon_datazone/apis/account_pools.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account_pools.create_account_pool

- **Route**: `POST /v2/domains/{domainIdentifier}/account-pools`
- **Auth**: `sigv4`
- **Signature**: `def create_account_pool(domain_identifier: str, *, body: V2DomainsAccountPoolsRequest | V2DomainsAccountPoolsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateAccountPoolOutput`
- **Returns (raw)**: `ApiResult[CreateAccountPoolOutput, CreateAccountPoolErrorBody]`
- **Error**: `CreateAccountPoolErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsAccountPoolsRequest` | `amazon_datazone/models/v2_domains_account_pools_request.py` |
| `V2DomainsAccountPoolsRequestDict` | `amazon_datazone/models/v2_domains_account_pools_request.py` |
| `CreateAccountPoolOutput` | `amazon_datazone/models/create_account_pool_output.py` |
| `CreateAccountPoolErrorBody` | `amazon_datazone/errors/create_account_pool_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.account_pools.delete_account_pool

- **Route**: `DELETE /v2/domains/{domainIdentifier}/account-pools/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_account_pool(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAccountPoolErrorBody]`
- **Error**: `DeleteAccountPoolErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccountPoolErrorBody` | `amazon_datazone/errors/delete_account_pool_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.account_pools.get_account_pool

- **Route**: `GET /v2/domains/{domainIdentifier}/account-pools/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_account_pool(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetAccountPoolOutput`
- **Returns (raw)**: `ApiResult[GetAccountPoolOutput, GetAccountPoolErrorBody]`
- **Error**: `GetAccountPoolErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAccountPoolOutput` | `amazon_datazone/models/get_account_pool_output.py` |
| `GetAccountPoolErrorBody` | `amazon_datazone/errors/get_account_pool_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.account_pools.list_account_pools

- **Route**: `GET /v2/domains/{domainIdentifier}/account-pools`
- **Auth**: `sigv4`
- **Signature**: `def list_account_pools(domain_identifier: str, *, name: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `name` — query · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAccountPoolsOutput`
- **Returns (raw)**: `ApiResult[ListAccountPoolsOutput, ListAccountPoolsErrorBody]`
- **Error**: `ListAccountPoolsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `amazon_datazone/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListAccountPoolsOutput` | `amazon_datazone/models/list_account_pools_output.py` |
| `ListAccountPoolsErrorBody` | `amazon_datazone/errors/list_account_pools_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.account_pools.update_account_pool

- **Route**: `PATCH /v2/domains/{domainIdentifier}/account-pools/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_account_pool(domain_identifier: str, identifier: str, *, body: V2DomainsAccountPoolsRequestUpdateAccountPool | V2DomainsAccountPoolsRequestUpdateAccountPoolDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateAccountPoolOutput`
- **Returns (raw)**: `ApiResult[UpdateAccountPoolOutput, UpdateAccountPoolErrorBody]`
- **Error**: `UpdateAccountPoolErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsAccountPoolsRequestUpdateAccountPool` | `amazon_datazone/models/v2_domains_account_pools_request_update_account_pool.py` |
| `V2DomainsAccountPoolsRequestUpdateAccountPoolDict` | `amazon_datazone/models/v2_domains_account_pools_request_update_account_pool.py` |
| `UpdateAccountPoolOutput` | `amazon_datazone/models/update_account_pool_output.py` |
| `UpdateAccountPoolErrorBody` | `amazon_datazone/errors/update_account_pool_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

