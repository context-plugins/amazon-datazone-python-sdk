<!-- Generated file — do not edit; regenerated with the SDK. -->

# EnvironmentProfiles — operations

Accessor: `client.environment_profiles` · Source: `amazon_datazone/apis/environment_profiles.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.environment_profiles.create_environment_profile

- **Route**: `POST /v2/domains/{domainIdentifier}/environment-profiles`
- **Auth**: `sigv4`
- **Signature**: `def create_environment_profile(domain_identifier: str, *, body: V2DomainsEnvironmentProfilesRequest | V2DomainsEnvironmentProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateEnvironmentProfileOutput`
- **Returns (raw)**: `ApiResult[CreateEnvironmentProfileOutput, CreateEnvironmentProfileErrorBody]`
- **Error**: `CreateEnvironmentProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentProfilesRequest` | `amazon_datazone/models/v2_domains_environment_profiles_request.py` |
| `V2DomainsEnvironmentProfilesRequestDict` | `amazon_datazone/models/v2_domains_environment_profiles_request.py` |
| `CreateEnvironmentProfileOutput` | `amazon_datazone/models/create_environment_profile_output.py` |
| `CreateEnvironmentProfileErrorBody` | `amazon_datazone/errors/create_environment_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_profiles.delete_environment_profile

- **Route**: `DELETE /v2/domains/{domainIdentifier}/environment-profiles/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_environment_profile(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteEnvironmentProfileErrorBody]`
- **Error**: `DeleteEnvironmentProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEnvironmentProfileErrorBody` | `amazon_datazone/errors/delete_environment_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_profiles.get_environment_profile

- **Route**: `GET /v2/domains/{domainIdentifier}/environment-profiles/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_environment_profile(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetEnvironmentProfileOutput`
- **Returns (raw)**: `ApiResult[GetEnvironmentProfileOutput, GetEnvironmentProfileErrorBody]`
- **Error**: `GetEnvironmentProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnvironmentProfileOutput` | `amazon_datazone/models/get_environment_profile_output.py` |
| `GetEnvironmentProfileErrorBody` | `amazon_datazone/errors/get_environment_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_profiles.list_environment_profiles

- **Route**: `GET /v2/domains/{domainIdentifier}/environment-profiles`
- **Auth**: `sigv4`
- **Signature**: `def list_environment_profiles(domain_identifier: str, *, aws_account_id: str | None = None, aws_account_region: str | None = None, environment_blueprint_identifier: str | None = None, project_identifier: str | None = None, name: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `aws_account_id` — query `awsAccountId` · `aws_account_region` — query `awsAccountRegion` · `environment_blueprint_identifier` — query `environmentBlueprintIdentifier` · `project_identifier` — query `projectIdentifier` · `name` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListEnvironmentProfilesOutput`
- **Returns (raw)**: `ApiResult[ListEnvironmentProfilesOutput, ListEnvironmentProfilesErrorBody]`
- **Error**: `ListEnvironmentProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEnvironmentProfilesOutput` | `amazon_datazone/models/list_environment_profiles_output.py` |
| `ListEnvironmentProfilesErrorBody` | `amazon_datazone/errors/list_environment_profiles_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_profiles.update_environment_profile

- **Route**: `PATCH /v2/domains/{domainIdentifier}/environment-profiles/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_environment_profile(domain_identifier: str, identifier: str, *, body: V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile | V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateEnvironmentProfileOutput`
- **Returns (raw)**: `ApiResult[UpdateEnvironmentProfileOutput, UpdateEnvironmentProfileErrorBody]`
- **Error**: `UpdateEnvironmentProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile` | `amazon_datazone/models/v2_domains_environment_profiles_request_update_environment_profile.py` |
| `V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict` | `amazon_datazone/models/v2_domains_environment_profiles_request_update_environment_profile.py` |
| `UpdateEnvironmentProfileOutput` | `amazon_datazone/models/update_environment_profile_output.py` |
| `UpdateEnvironmentProfileErrorBody` | `amazon_datazone/errors/update_environment_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

