<!-- Generated file — do not edit; regenerated with the SDK. -->

# Actions — operations

Accessor: `client.actions` · Source: `amazon_datazone/apis/actions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.actions.create_environment_action

- **Route**: `POST /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions`
- **Auth**: `sigv4`
- **Signature**: `def create_environment_action(domain_identifier: str, environment_identifier: str, *, body: V2DomainsEnvironmentsActionsRequest | V2DomainsEnvironmentsActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateEnvironmentActionOutput`
- **Returns (raw)**: `ApiResult[CreateEnvironmentActionOutput, CreateEnvironmentActionErrorBody]`
- **Error**: `CreateEnvironmentActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentsActionsRequest` | `amazon_datazone/models/v2_domains_environments_actions_request.py` |
| `V2DomainsEnvironmentsActionsRequestDict` | `amazon_datazone/models/v2_domains_environments_actions_request.py` |
| `CreateEnvironmentActionOutput` | `amazon_datazone/models/create_environment_action_output.py` |
| `CreateEnvironmentActionErrorBody` | `amazon_datazone/errors/create_environment_action_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.actions.delete_environment_action

- **Route**: `DELETE /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_environment_action(domain_identifier: str, environment_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `identifier` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteEnvironmentActionErrorBody]`
- **Error**: `DeleteEnvironmentActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEnvironmentActionErrorBody` | `amazon_datazone/errors/delete_environment_action_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.actions.get_environment_action

- **Route**: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_environment_action(domain_identifier: str, environment_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetEnvironmentActionOutput`
- **Returns (raw)**: `ApiResult[GetEnvironmentActionOutput, GetEnvironmentActionErrorBody]`
- **Error**: `GetEnvironmentActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnvironmentActionOutput` | `amazon_datazone/models/get_environment_action_output.py` |
| `GetEnvironmentActionErrorBody` | `amazon_datazone/errors/get_environment_action_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.actions.list_environment_actions

- **Route**: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions`
- **Auth**: `sigv4`
- **Signature**: `def list_environment_actions(domain_identifier: str, environment_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListEnvironmentActionsOutput`
- **Returns (raw)**: `ApiResult[ListEnvironmentActionsOutput, ListEnvironmentActionsErrorBody]`
- **Error**: `ListEnvironmentActionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEnvironmentActionsOutput` | `amazon_datazone/models/list_environment_actions_output.py` |
| `ListEnvironmentActionsErrorBody` | `amazon_datazone/errors/list_environment_actions_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.actions.update_environment_action

- **Route**: `PATCH /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_environment_action(domain_identifier: str, environment_identifier: str, identifier: str, *, body: V2DomainsEnvironmentsActionsIdentifierRequest | V2DomainsEnvironmentsActionsIdentifierRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateEnvironmentActionOutput`
- **Returns (raw)**: `ApiResult[UpdateEnvironmentActionOutput, UpdateEnvironmentActionErrorBody]`
- **Error**: `UpdateEnvironmentActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentsActionsIdentifierRequest` | `amazon_datazone/models/v2_domains_environments_actions_identifier_request.py` |
| `V2DomainsEnvironmentsActionsIdentifierRequestDict` | `amazon_datazone/models/v2_domains_environments_actions_identifier_request.py` |
| `UpdateEnvironmentActionOutput` | `amazon_datazone/models/update_environment_action_output.py` |
| `UpdateEnvironmentActionErrorBody` | `amazon_datazone/errors/update_environment_action_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

