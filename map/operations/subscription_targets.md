<!-- Generated file — do not edit; regenerated with the SDK. -->

# SubscriptionTargets — operations

Accessor: `client.subscription_targets` · Source: `amazon_datazone/apis/subscription_targets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscription_targets.create_subscription_target

- **Route**: `POST /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets`
- **Auth**: `sigv4`
- **Signature**: `def create_subscription_target(domain_identifier: str, environment_identifier: str, *, body: V2DomainsEnvironmentsSubscriptionTargetsRequest | V2DomainsEnvironmentsSubscriptionTargetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateSubscriptionTargetOutput`
- **Returns (raw)**: `ApiResult[CreateSubscriptionTargetOutput, CreateSubscriptionTargetErrorBody]`
- **Error**: `CreateSubscriptionTargetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentsSubscriptionTargetsRequest` | `amazon_datazone/models/v2_domains_environments_subscription_targets_request.py` |
| `V2DomainsEnvironmentsSubscriptionTargetsRequestDict` | `amazon_datazone/models/v2_domains_environments_subscription_targets_request.py` |
| `CreateSubscriptionTargetOutput` | `amazon_datazone/models/create_subscription_target_output.py` |
| `CreateSubscriptionTargetErrorBody` | `amazon_datazone/errors/create_subscription_target_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_targets.delete_subscription_target

- **Route**: `DELETE /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_subscription_target(domain_identifier: str, environment_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `identifier` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteSubscriptionTargetErrorBody]`
- **Error**: `DeleteSubscriptionTargetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSubscriptionTargetErrorBody` | `amazon_datazone/errors/delete_subscription_target_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_targets.get_subscription_target

- **Route**: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_subscription_target(domain_identifier: str, environment_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetSubscriptionTargetOutput`
- **Returns (raw)**: `ApiResult[GetSubscriptionTargetOutput, GetSubscriptionTargetErrorBody]`
- **Error**: `GetSubscriptionTargetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSubscriptionTargetOutput` | `amazon_datazone/models/get_subscription_target_output.py` |
| `GetSubscriptionTargetErrorBody` | `amazon_datazone/errors/get_subscription_target_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_targets.list_subscription_targets

- **Route**: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets`
- **Auth**: `sigv4`
- **Signature**: `def list_subscription_targets(domain_identifier: str, environment_identifier: str, *, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSubscriptionTargetsOutput`
- **Returns (raw)**: `ApiResult[ListSubscriptionTargetsOutput, ListSubscriptionTargetsErrorBody]`
- **Error**: `ListSubscriptionTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByAmazonDataZoneNotebooksApiOrStr` | `amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListSubscriptionTargetsOutput` | `amazon_datazone/models/list_subscription_targets_output.py` |
| `ListSubscriptionTargetsErrorBody` | `amazon_datazone/errors/list_subscription_targets_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_targets.update_subscription_target

- **Route**: `PATCH /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_subscription_target(domain_identifier: str, environment_identifier: str, identifier: str, *, body: V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest | V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateSubscriptionTargetOutput`
- **Returns (raw)**: `ApiResult[UpdateSubscriptionTargetOutput, UpdateSubscriptionTargetErrorBody]`
- **Error**: `UpdateSubscriptionTargetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest` | `amazon_datazone/models/v2_domains_environments_subscription_targets_identifier_request.py` |
| `V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict` | `amazon_datazone/models/v2_domains_environments_subscription_targets_identifier_request.py` |
| `UpdateSubscriptionTargetOutput` | `amazon_datazone/models/update_subscription_target_output.py` |
| `UpdateSubscriptionTargetErrorBody` | `amazon_datazone/errors/update_subscription_target_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

