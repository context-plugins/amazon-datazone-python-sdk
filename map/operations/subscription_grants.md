<!-- Generated file — do not edit; regenerated with the SDK. -->

# SubscriptionGrants — operations

Accessor: `client.subscription_grants` · Source: `amazon_datazone/apis/subscription_grants.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscription_grants.create_subscription_grant

- **Route**: `POST /v2/domains/{domainIdentifier}/subscription-grants`
- **Auth**: `sigv4`
- **Signature**: `def create_subscription_grant(domain_identifier: str, *, body: V2DomainsSubscriptionGrantsRequest | V2DomainsSubscriptionGrantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateSubscriptionGrantOutput`
- **Returns (raw)**: `ApiResult[CreateSubscriptionGrantOutput, CreateSubscriptionGrantErrorBody]`
- **Error**: `CreateSubscriptionGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSubscriptionGrantsRequest` | `amazon_datazone/models/v2_domains_subscription_grants_request.py` |
| `V2DomainsSubscriptionGrantsRequestDict` | `amazon_datazone/models/v2_domains_subscription_grants_request.py` |
| `CreateSubscriptionGrantOutput` | `amazon_datazone/models/create_subscription_grant_output.py` |
| `CreateSubscriptionGrantErrorBody` | `amazon_datazone/errors/create_subscription_grant_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_grants.delete_subscription_grant

- **Route**: `DELETE /v2/domains/{domainIdentifier}/subscription-grants/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_subscription_grant(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `DeleteSubscriptionGrantOutput`
- **Returns (raw)**: `ApiResult[DeleteSubscriptionGrantOutput, DeleteSubscriptionGrantErrorBody]`
- **Error**: `DeleteSubscriptionGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSubscriptionGrantOutput` | `amazon_datazone/models/delete_subscription_grant_output.py` |
| `DeleteSubscriptionGrantErrorBody` | `amazon_datazone/errors/delete_subscription_grant_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_grants.get_subscription_grant

- **Route**: `GET /v2/domains/{domainIdentifier}/subscription-grants/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_subscription_grant(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetSubscriptionGrantOutput`
- **Returns (raw)**: `ApiResult[GetSubscriptionGrantOutput, GetSubscriptionGrantErrorBody]`
- **Error**: `GetSubscriptionGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSubscriptionGrantOutput` | `amazon_datazone/models/get_subscription_grant_output.py` |
| `GetSubscriptionGrantErrorBody` | `amazon_datazone/errors/get_subscription_grant_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_grants.list_subscription_grants

- **Route**: `GET /v2/domains/{domainIdentifier}/subscription-grants`
- **Auth**: `sigv4`
- **Signature**: `def list_subscription_grants(domain_identifier: str, *, environment_id: str | None = None, subscription_target_id: str | None = None, subscribed_listing_id: str | None = None, subscription_id: str | None = None, owning_project_id: str | None = None, owning_iam_principal_arn: str | None = None, owning_user_id: str | None = None, owning_group_id: str | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_id` — query `environmentId` · `subscription_target_id` — query `subscriptionTargetId` · `subscribed_listing_id` — query `subscribedListingId` · `subscription_id` — query `subscriptionId` · `owning_project_id` — query `owningProjectId` · `owning_iam_principal_arn` — query `owningIamPrincipalArn` · `owning_user_id` — query `owningUserId` · `owning_group_id` — query `owningGroupId` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSubscriptionGrantsOutput`
- **Returns (raw)**: `ApiResult[ListSubscriptionGrantsOutput, ListSubscriptionGrantsErrorBody]`
- **Error**: `ListSubscriptionGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByAmazonDataZoneNotebooksApiOrStr` | `amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListSubscriptionGrantsOutput` | `amazon_datazone/models/list_subscription_grants_output.py` |
| `ListSubscriptionGrantsErrorBody` | `amazon_datazone/errors/list_subscription_grants_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

