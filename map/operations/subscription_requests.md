<!-- Generated file — do not edit; regenerated with the SDK. -->

# SubscriptionRequests — operations

Accessor: `client.subscription_requests` · Source: `amazon_datazone/apis/subscription_requests.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscription_requests.create_subscription_request

- **Route**: `POST /v2/domains/{domainIdentifier}/subscription-requests`
- **Auth**: `sigv4`
- **Signature**: `def create_subscription_request(domain_identifier: str, *, body: V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateSubscriptionRequestOutput`
- **Returns (raw)**: `ApiResult[CreateSubscriptionRequestOutput, CreateSubscriptionRequestErrorBody]`
- **Error**: `CreateSubscriptionRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSubscriptionRequestsRequest` | `amazon_datazone/models/v2_domains_subscription_requests_request.py` |
| `V2DomainsSubscriptionRequestsRequestDict` | `amazon_datazone/models/v2_domains_subscription_requests_request.py` |
| `CreateSubscriptionRequestOutput` | `amazon_datazone/models/create_subscription_request_output.py` |
| `CreateSubscriptionRequestErrorBody` | `amazon_datazone/errors/create_subscription_request_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_requests.delete_subscription_request

- **Route**: `DELETE /v2/domains/{domainIdentifier}/subscription-requests/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_subscription_request(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteSubscriptionRequestErrorBody]`
- **Error**: `DeleteSubscriptionRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSubscriptionRequestErrorBody` | `amazon_datazone/errors/delete_subscription_request_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_requests.get_subscription_request_details

- **Route**: `GET /v2/domains/{domainIdentifier}/subscription-requests/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_subscription_request_details(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetSubscriptionRequestDetailsOutput`
- **Returns (raw)**: `ApiResult[GetSubscriptionRequestDetailsOutput, GetSubscriptionRequestDetailsErrorBody]`
- **Error**: `GetSubscriptionRequestDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSubscriptionRequestDetailsOutput` | `amazon_datazone/models/get_subscription_request_details_output.py` |
| `GetSubscriptionRequestDetailsErrorBody` | `amazon_datazone/errors/get_subscription_request_details_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_requests.list_subscription_requests

- **Route**: `GET /v2/domains/{domainIdentifier}/subscription-requests`
- **Auth**: `sigv4`
- **Signature**: `def list_subscription_requests(domain_identifier: str, *, status: StatusListSubscriptionRequestsOrStr | None = None, subscribed_listing_id: str | None = None, owning_project_id: str | None = None, owning_iam_principal_arn: str | None = None, approver_project_id: str | None = None, owning_user_id: str | None = None, owning_group_id: str | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `status` — query · `subscribed_listing_id` — query `subscribedListingId` · `owning_project_id` — query `owningProjectId` · `owning_iam_principal_arn` — query `owningIamPrincipalArn` · `approver_project_id` — query `approverProjectId` · `owning_user_id` — query `owningUserId` · `owning_group_id` — query `owningGroupId` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSubscriptionRequestsOutput`
- **Returns (raw)**: `ApiResult[ListSubscriptionRequestsOutput, ListSubscriptionRequestsErrorBody]`
- **Error**: `ListSubscriptionRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListSubscriptionRequestsOrStr` | `amazon_datazone/models/enums/status_list_subscription_requests.py` |
| `SortByAmazonDataZoneNotebooksApiOrStr` | `amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListSubscriptionRequestsOutput` | `amazon_datazone/models/list_subscription_requests_output.py` |
| `ListSubscriptionRequestsErrorBody` | `amazon_datazone/errors/list_subscription_requests_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.subscription_requests.update_subscription_request

- **Route**: `PATCH /v2/domains/{domainIdentifier}/subscription-requests/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_subscription_request(domain_identifier: str, identifier: str, *, body: V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest | V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateSubscriptionRequestOutput`
- **Returns (raw)**: `ApiResult[UpdateSubscriptionRequestOutput, UpdateSubscriptionRequestErrorBody]`
- **Error**: `UpdateSubscriptionRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest` | `amazon_datazone/models/v2_domains_subscription_requests_request_update_subscription_request.py` |
| `V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict` | `amazon_datazone/models/v2_domains_subscription_requests_request_update_subscription_request.py` |
| `UpdateSubscriptionRequestOutput` | `amazon_datazone/models/update_subscription_request_output.py` |
| `UpdateSubscriptionRequestErrorBody` | `amazon_datazone/errors/update_subscription_request_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

