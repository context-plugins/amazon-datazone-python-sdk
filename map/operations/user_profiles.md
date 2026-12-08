<!-- Generated file — do not edit; regenerated with the SDK. -->

# UserProfiles — operations

Accessor: `client.user_profiles` · Source: `amazon_datazone/apis/user_profiles.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user_profiles.create_user_profile

- **Route**: `POST /v2/domains/{domainIdentifier}/user-profiles`
- **Auth**: `sigv4`
- **Signature**: `def create_user_profile(domain_identifier: str, *, body: V2DomainsUserProfilesRequest | V2DomainsUserProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateUserProfileOutput`
- **Returns (raw)**: `ApiResult[CreateUserProfileOutput, CreateUserProfileErrorBody]`
- **Error**: `CreateUserProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsUserProfilesRequest` | `amazon_datazone/models/v2_domains_user_profiles_request.py` |
| `V2DomainsUserProfilesRequestDict` | `amazon_datazone/models/v2_domains_user_profiles_request.py` |
| `CreateUserProfileOutput` | `amazon_datazone/models/create_user_profile_output.py` |
| `CreateUserProfileErrorBody` | `amazon_datazone/errors/create_user_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.user_profiles.get_user_profile

- **Route**: `GET /v2/domains/{domainIdentifier}/user-profiles/{userIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_user_profile(domain_identifier: str, user_identifier: str, *, type_: TypeGetUserProfileOrStr | None = None, session_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `user_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `user_identifier` — path `userIdentifier` · `type_` — query `type` · `session_name` — query `sessionName`
- **Returns (parsed)**: `GetUserProfileOutput`
- **Returns (raw)**: `ApiResult[GetUserProfileOutput, GetUserProfileErrorBody]`
- **Error**: `GetUserProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeGetUserProfileOrStr` | `amazon_datazone/models/enums/type_get_user_profile.py` |
| `GetUserProfileOutput` | `amazon_datazone/models/get_user_profile_output.py` |
| `GetUserProfileErrorBody` | `amazon_datazone/errors/get_user_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.user_profiles.update_user_profile

- **Route**: `PUT /v2/domains/{domainIdentifier}/user-profiles/{userIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_user_profile(domain_identifier: str, user_identifier: str, *, body: V2DomainsUserProfilesRequestUpdateUserProfile | V2DomainsUserProfilesRequestUpdateUserProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `user_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `user_identifier` — path `userIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateUserProfileOutput`
- **Returns (raw)**: `ApiResult[UpdateUserProfileOutput, UpdateUserProfileErrorBody]`
- **Error**: `UpdateUserProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsUserProfilesRequestUpdateUserProfile` | `amazon_datazone/models/v2_domains_user_profiles_request_update_user_profile.py` |
| `V2DomainsUserProfilesRequestUpdateUserProfileDict` | `amazon_datazone/models/v2_domains_user_profiles_request_update_user_profile.py` |
| `UpdateUserProfileOutput` | `amazon_datazone/models/update_user_profile_output.py` |
| `UpdateUserProfileErrorBody` | `amazon_datazone/errors/update_user_profile_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

