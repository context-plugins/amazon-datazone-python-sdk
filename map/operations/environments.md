<!-- Generated file — do not edit; regenerated with the SDK. -->

# Environments — operations

Accessor: `client.environments` · Source: `amazon_datazone/apis/environments.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.environments.create_environment

- **Route**: `POST /v2/domains/{domainIdentifier}/environments`
- **Auth**: `sigv4`
- **Signature**: `def create_environment(domain_identifier: str, *, body: V2DomainsEnvironmentsRequest | V2DomainsEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateEnvironmentOutput`
- **Returns (raw)**: `ApiResult[CreateEnvironmentOutput, CreateEnvironmentErrorBody]`
- **Error**: `CreateEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentsRequest` | `amazon_datazone/models/v2_domains_environments_request.py` |
| `V2DomainsEnvironmentsRequestDict` | `amazon_datazone/models/v2_domains_environments_request.py` |
| `CreateEnvironmentOutput` | `amazon_datazone/models/create_environment_output.py` |
| `CreateEnvironmentErrorBody` | `amazon_datazone/errors/create_environment_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environments.delete_environment

- **Route**: `DELETE /v2/domains/{domainIdentifier}/environments/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_environment(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteEnvironmentErrorBody]`
- **Error**: `DeleteEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEnvironmentErrorBody` | `amazon_datazone/errors/delete_environment_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environments.get_environment

- **Route**: `GET /v2/domains/{domainIdentifier}/environments/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_environment(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetEnvironmentOutput`
- **Returns (raw)**: `ApiResult[GetEnvironmentOutput, GetEnvironmentErrorBody]`
- **Error**: `GetEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnvironmentOutput` | `amazon_datazone/models/get_environment_output.py` |
| `GetEnvironmentErrorBody` | `amazon_datazone/errors/get_environment_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environments.list_environments

- **Route**: `GET /v2/domains/{domainIdentifier}/environments`
- **Auth**: `sigv4`
- **Signature**: `def list_environments(domain_identifier: str, project_identifier: str, *, aws_account_id: str | None = None, status: StatusListEnvironmentsOrStr | None = None, aws_account_region: str | None = None, environment_profile_identifier: str | None = None, environment_blueprint_identifier: str | None = None, provider: str | None = None, name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `project_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `project_identifier` — query `projectIdentifier` · `aws_account_id` — query `awsAccountId` · `status` — query · `aws_account_region` — query `awsAccountRegion` · `environment_profile_identifier` — query `environmentProfileIdentifier` · `environment_blueprint_identifier` — query `environmentBlueprintIdentifier` · `provider` — query · `name` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEnvironmentsOutput`
- **Returns (raw)**: `ApiResult[ListEnvironmentsOutput, ListEnvironmentsErrorBody]`
- **Error**: `ListEnvironmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListEnvironmentsOrStr` | `amazon_datazone/models/enums/status_list_environments.py` |
| `ListEnvironmentsOutput` | `amazon_datazone/models/list_environments_output.py` |
| `ListEnvironmentsErrorBody` | `amazon_datazone/errors/list_environments_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environments.update_environment

- **Route**: `PATCH /v2/domains/{domainIdentifier}/environments/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_environment(domain_identifier: str, identifier: str, *, body: V2DomainsEnvironmentsRequestUpdateEnvironment | V2DomainsEnvironmentsRequestUpdateEnvironmentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateEnvironmentOutput`
- **Returns (raw)**: `ApiResult[UpdateEnvironmentOutput, UpdateEnvironmentErrorBody]`
- **Error**: `UpdateEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentsRequestUpdateEnvironment` | `amazon_datazone/models/v2_domains_environments_request_update_environment.py` |
| `V2DomainsEnvironmentsRequestUpdateEnvironmentDict` | `amazon_datazone/models/v2_domains_environments_request_update_environment.py` |
| `UpdateEnvironmentOutput` | `amazon_datazone/models/update_environment_output.py` |
| `UpdateEnvironmentErrorBody` | `amazon_datazone/errors/update_environment_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

