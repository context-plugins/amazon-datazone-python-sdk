<!-- Generated file — do not edit; regenerated with the SDK. -->

# GroupProfiles — operations

Accessor: `client.group_profiles` · Source: `amazon_datazone/apis/group_profiles.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.group_profiles.create_group_profile

- **Route**: `POST /v2/domains/{domainIdentifier}/group-profiles`
- **Auth**: `sigv4`
- **Signature**: `def create_group_profile(domain_identifier: str, *, body: V2DomainsGroupProfilesRequest | V2DomainsGroupProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateGroupProfileOutput`
- **Returns (raw)**: `ApiResult[CreateGroupProfileOutput, CreateGroupProfileErrorBody]`
- **Error**: `CreateGroupProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsGroupProfilesRequest` | `amazon_datazone/models/v2_domains_group_profiles_request.py` |
| `V2DomainsGroupProfilesRequestDict` | `amazon_datazone/models/v2_domains_group_profiles_request.py` |
| `CreateGroupProfileOutput` | `amazon_datazone/models/create_group_profile_output.py` |
| `CreateGroupProfileErrorBody` | `amazon_datazone/errors/create_group_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.group_profiles.get_group_profile

- **Route**: `GET /v2/domains/{domainIdentifier}/group-profiles/{groupIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_group_profile(domain_identifier: str, group_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `group_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `group_identifier` — path `groupIdentifier`
- **Returns (parsed)**: `GetGroupProfileOutput`
- **Returns (raw)**: `ApiResult[GetGroupProfileOutput, GetGroupProfileErrorBody]`
- **Error**: `GetGroupProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGroupProfileOutput` | `amazon_datazone/models/get_group_profile_output.py` |
| `GetGroupProfileErrorBody` | `amazon_datazone/errors/get_group_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.group_profiles.update_group_profile

- **Route**: `PUT /v2/domains/{domainIdentifier}/group-profiles/{groupIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_group_profile(domain_identifier: str, group_identifier: str, *, body: V2DomainsGroupProfilesRequestUpdateGroupProfile | V2DomainsGroupProfilesRequestUpdateGroupProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `group_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `group_identifier` — path `groupIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateGroupProfileOutput`
- **Returns (raw)**: `ApiResult[UpdateGroupProfileOutput, UpdateGroupProfileErrorBody]`
- **Error**: `UpdateGroupProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsGroupProfilesRequestUpdateGroupProfile` | `amazon_datazone/models/v2_domains_group_profiles_request_update_group_profile.py` |
| `V2DomainsGroupProfilesRequestUpdateGroupProfileDict` | `amazon_datazone/models/v2_domains_group_profiles_request_update_group_profile.py` |
| `UpdateGroupProfileOutput` | `amazon_datazone/models/update_group_profile_output.py` |
| `UpdateGroupProfileErrorBody` | `amazon_datazone/errors/update_group_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

