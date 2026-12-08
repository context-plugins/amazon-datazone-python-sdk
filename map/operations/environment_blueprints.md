<!-- Generated file — do not edit; regenerated with the SDK. -->

# EnvironmentBlueprints — operations

Accessor: `client.environment_blueprints` · Source: `amazon_datazone/apis/environment_blueprints.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.environment_blueprints.create_environment_blueprint

- **Route**: `POST /v2/domains/{domainIdentifier}/environment-blueprints`
- **Auth**: `sigv4`
- **Signature**: `def create_environment_blueprint(domain_identifier: str, *, body: V2DomainsEnvironmentBlueprintsRequest | V2DomainsEnvironmentBlueprintsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateEnvironmentBlueprintOutput`
- **Returns (raw)**: `ApiResult[CreateEnvironmentBlueprintOutput, CreateEnvironmentBlueprintErrorBody]`
- **Error**: `CreateEnvironmentBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentBlueprintsRequest` | `amazon_datazone/models/v2_domains_environment_blueprints_request.py` |
| `V2DomainsEnvironmentBlueprintsRequestDict` | `amazon_datazone/models/v2_domains_environment_blueprints_request.py` |
| `CreateEnvironmentBlueprintOutput` | `amazon_datazone/models/create_environment_blueprint_output.py` |
| `CreateEnvironmentBlueprintErrorBody` | `amazon_datazone/errors/create_environment_blueprint_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_blueprints.delete_environment_blueprint

- **Route**: `DELETE /v2/domains/{domainIdentifier}/environment-blueprints/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_environment_blueprint(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteEnvironmentBlueprintErrorBody]`
- **Error**: `DeleteEnvironmentBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEnvironmentBlueprintErrorBody` | `amazon_datazone/errors/delete_environment_blueprint_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_blueprints.get_environment_blueprint

- **Route**: `GET /v2/domains/{domainIdentifier}/environment-blueprints/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_environment_blueprint(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetEnvironmentBlueprintOutput`
- **Returns (raw)**: `ApiResult[GetEnvironmentBlueprintOutput, GetEnvironmentBlueprintErrorBody]`
- **Error**: `GetEnvironmentBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnvironmentBlueprintOutput` | `amazon_datazone/models/get_environment_blueprint_output.py` |
| `GetEnvironmentBlueprintErrorBody` | `amazon_datazone/errors/get_environment_blueprint_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_blueprints.list_environment_blueprints

- **Route**: `GET /v2/domains/{domainIdentifier}/environment-blueprints`
- **Auth**: `sigv4`
- **Signature**: `def list_environment_blueprints(domain_identifier: str, *, max_results: int | None = None, next_token: str | None = None, name: str | None = None, managed: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `name` — query · `managed` — query
- **Returns (parsed)**: `ListEnvironmentBlueprintsOutput`
- **Returns (raw)**: `ApiResult[ListEnvironmentBlueprintsOutput, ListEnvironmentBlueprintsErrorBody]`
- **Error**: `ListEnvironmentBlueprintsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEnvironmentBlueprintsOutput` | `amazon_datazone/models/list_environment_blueprints_output.py` |
| `ListEnvironmentBlueprintsErrorBody` | `amazon_datazone/errors/list_environment_blueprints_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_blueprints.update_environment_blueprint

- **Route**: `PATCH /v2/domains/{domainIdentifier}/environment-blueprints/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_environment_blueprint(domain_identifier: str, identifier: str, *, body: V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint | V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateEnvironmentBlueprintOutput`
- **Returns (raw)**: `ApiResult[UpdateEnvironmentBlueprintOutput, UpdateEnvironmentBlueprintErrorBody]`
- **Error**: `UpdateEnvironmentBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint` | `amazon_datazone/models/v2_domains_environment_blueprints_request_update_environment_blueprint.py` |
| `V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict` | `amazon_datazone/models/v2_domains_environment_blueprints_request_update_environment_blueprint.py` |
| `UpdateEnvironmentBlueprintOutput` | `amazon_datazone/models/update_environment_blueprint_output.py` |
| `UpdateEnvironmentBlueprintErrorBody` | `amazon_datazone/errors/update_environment_blueprint_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

