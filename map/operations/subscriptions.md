<!-- Generated file — do not edit; regenerated with the SDK. -->

# Subscriptions — operations

Accessor: `client.subscriptions` · Source: `amazon_datazone/apis/subscriptions.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscriptions.create_subscription_request2

- **Route**: `POST /v2/domains/{domainIdentifier}/subscription-requests`
- **Auth**: `sigv4`
- **Signature**: `def create_subscription_request2(domain_identifier: str, *, body: V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateSubscriptionRequestOutput`
- **Returns (raw)**: `ApiResult[CreateSubscriptionRequestOutput, CreateSubscriptionRequest2ErrorBody]`
- **Error**: `CreateSubscriptionRequest2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSubscriptionRequestsRequest` | `amazon_datazone/models/v2_domains_subscription_requests_request.py` |
| `V2DomainsSubscriptionRequestsRequestDict` | `amazon_datazone/models/v2_domains_subscription_requests_request.py` |
| `CreateSubscriptionRequestOutput` | `amazon_datazone/models/create_subscription_request_output.py` |
| `CreateSubscriptionRequest2ErrorBody` | `amazon_datazone/errors/create_subscription_request2_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscriptions.get_subscription

- **Route**: `GET /v2/domains/{domainIdentifier}/subscriptions/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_subscription(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetSubscriptionOutput`
- **Returns (raw)**: `ApiResult[GetSubscriptionOutput, GetSubscriptionErrorBody]`
- **Error**: `GetSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSubscriptionOutput` | `amazon_datazone/models/get_subscription_output.py` |
| `GetSubscriptionErrorBody` | `amazon_datazone/errors/get_subscription_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscriptions.list_subscription_requests2

- **Route**: `GET /v2/domains/{domainIdentifier}/subscription-requests`
- **Auth**: `sigv4`
- **Signature**: `def list_subscription_requests2(domain_identifier: str, *, status: StatusListSubscriptionRequestsOrStr | None = None, subscribed_listing_id: str | None = None, owning_project_id: str | None = None, owning_iam_principal_arn: str | None = None, approver_project_id: str | None = None, owning_user_id: str | None = None, owning_group_id: str | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `status` — query · `subscribed_listing_id` — query `subscribedListingId` · `owning_project_id` — query `owningProjectId` · `owning_iam_principal_arn` — query `owningIamPrincipalArn` · `approver_project_id` — query `approverProjectId` · `owning_user_id` — query `owningUserId` · `owning_group_id` — query `owningGroupId` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSubscriptionRequestsOutput`
- **Returns (raw)**: `ApiResult[ListSubscriptionRequestsOutput, ListSubscriptionRequests2ErrorBody]`
- **Error**: `ListSubscriptionRequests2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListSubscriptionRequestsOrStr` | `amazon_datazone/models/enums/status_list_subscription_requests.py` |
| `SortByAmazonDataZoneNotebooksApiOrStr` | `amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListSubscriptionRequestsOutput` | `amazon_datazone/models/list_subscription_requests_output.py` |
| `ListSubscriptionRequests2ErrorBody` | `amazon_datazone/errors/list_subscription_requests2_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscriptions.list_subscriptions

- **Route**: `GET /v2/domains/{domainIdentifier}/subscriptions`
- **Auth**: `sigv4`
- **Signature**: `def list_subscriptions(domain_identifier: str, *, subscription_request_identifier: str | None = None, status: StatusListSubscriptionsOrStr | None = None, subscribed_listing_id: str | None = None, owning_project_id: str | None = None, owning_iam_principal_arn: str | None = None, owning_user_id: str | None = None, owning_group_id: str | None = None, approver_project_id: str | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `subscription_request_identifier` — query `subscriptionRequestIdentifier` · `status` — query · `subscribed_listing_id` — query `subscribedListingId` · `owning_project_id` — query `owningProjectId` · `owning_iam_principal_arn` — query `owningIamPrincipalArn` · `owning_user_id` — query `owningUserId` · `owning_group_id` — query `owningGroupId` · `approver_project_id` — query `approverProjectId` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSubscriptionsOutput`
- **Returns (raw)**: `ApiResult[ListSubscriptionsOutput, ListSubscriptionsErrorBody]`
- **Error**: `ListSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListSubscriptionsOrStr` | `amazon_datazone/models/enums/status_list_subscriptions.py` |
| `SortByAmazonDataZoneNotebooksApiOrStr` | `amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListSubscriptionsOutput` | `amazon_datazone/models/list_subscriptions_output.py` |
| `ListSubscriptionsErrorBody` | `amazon_datazone/errors/list_subscriptions_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

