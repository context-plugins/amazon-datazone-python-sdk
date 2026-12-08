<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProjectProfiles — operations

Accessor: `client.project_profiles` · Source: `amazon_datazone/apis/project_profiles.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.project_profiles.create_project_profile

- **Route**: `POST /v2/domains/{domainIdentifier}/project-profiles`
- **Auth**: `sigv4`
- **Signature**: `def create_project_profile(domain_identifier: str, *, body: V2DomainsProjectProfilesRequest | V2DomainsProjectProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateProjectProfileOutput`
- **Returns (raw)**: `ApiResult[CreateProjectProfileOutput, CreateProjectProfileErrorBody]`
- **Error**: `CreateProjectProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsProjectProfilesRequest` | `amazon_datazone/models/v2_domains_project_profiles_request.py` |
| `V2DomainsProjectProfilesRequestDict` | `amazon_datazone/models/v2_domains_project_profiles_request.py` |
| `CreateProjectProfileOutput` | `amazon_datazone/models/create_project_profile_output.py` |
| `CreateProjectProfileErrorBody` | `amazon_datazone/errors/create_project_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.project_profiles.delete_project_profile

- **Route**: `DELETE /v2/domains/{domainIdentifier}/project-profiles/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_project_profile(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteProjectProfileErrorBody]`
- **Error**: `DeleteProjectProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProjectProfileErrorBody` | `amazon_datazone/errors/delete_project_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.project_profiles.get_project_profile

- **Route**: `GET /v2/domains/{domainIdentifier}/project-profiles/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_project_profile(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetProjectProfileOutput`
- **Returns (raw)**: `ApiResult[GetProjectProfileOutput, GetProjectProfileErrorBody]`
- **Error**: `GetProjectProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProjectProfileOutput` | `amazon_datazone/models/get_project_profile_output.py` |
| `GetProjectProfileErrorBody` | `amazon_datazone/errors/get_project_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.project_profiles.list_project_profiles

- **Route**: `GET /v2/domains/{domainIdentifier}/project-profiles`
- **Auth**: `sigv4`
- **Signature**: `def list_project_profiles(domain_identifier: str, *, name: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `name` — query · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListProjectProfilesOutput`
- **Returns (raw)**: `ApiResult[ListProjectProfilesOutput, ListProjectProfilesErrorBody]`
- **Error**: `ListProjectProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `amazon_datazone/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListProjectProfilesOutput` | `amazon_datazone/models/list_project_profiles_output.py` |
| `ListProjectProfilesErrorBody` | `amazon_datazone/errors/list_project_profiles_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.project_profiles.update_project_profile

- **Route**: `PATCH /v2/domains/{domainIdentifier}/project-profiles/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_project_profile(domain_identifier: str, identifier: str, *, body: V2DomainsProjectProfilesRequestUpdateProjectProfile | V2DomainsProjectProfilesRequestUpdateProjectProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateProjectProfileOutput`
- **Returns (raw)**: `ApiResult[UpdateProjectProfileOutput, UpdateProjectProfileErrorBody]`
- **Error**: `UpdateProjectProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsProjectProfilesRequestUpdateProjectProfile` | `amazon_datazone/models/v2_domains_project_profiles_request_update_project_profile.py` |
| `V2DomainsProjectProfilesRequestUpdateProjectProfileDict` | `amazon_datazone/models/v2_domains_project_profiles_request_update_project_profile.py` |
| `UpdateProjectProfileOutput` | `amazon_datazone/models/update_project_profile_output.py` |
| `UpdateProjectProfileErrorBody` | `amazon_datazone/errors/update_project_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

