<!-- Generated file — do not edit; regenerated with the SDK. -->

# EnvironmentBlueprintConfigurations — operations

Accessor: `client.environment_blueprint_configurations` · Source: `amazon_datazone/apis/environment_blueprint_configurations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.environment_blueprint_configurations.delete_environment_blueprint_configuration

- **Route**: `DELETE /v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_environment_blueprint_configuration(domain_identifier: str, environment_blueprint_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_blueprint_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_blueprint_identifier` — path `environmentBlueprintIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteEnvironmentBlueprintConfigurationErrorBody]`
- **Error**: `DeleteEnvironmentBlueprintConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEnvironmentBlueprintConfigurationErrorBody` | `amazon_datazone/errors/delete_environment_blueprint_configuration_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_blueprint_configurations.get_environment_blueprint_configuration

- **Route**: `GET /v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_environment_blueprint_configuration(domain_identifier: str, environment_blueprint_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_blueprint_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_blueprint_identifier` — path `environmentBlueprintIdentifier`
- **Returns (parsed)**: `GetEnvironmentBlueprintConfigurationOutput`
- **Returns (raw)**: `ApiResult[GetEnvironmentBlueprintConfigurationOutput, GetEnvironmentBlueprintConfigurationErrorBody]`
- **Error**: `GetEnvironmentBlueprintConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnvironmentBlueprintConfigurationOutput` | `amazon_datazone/models/get_environment_blueprint_configuration_output.py` |
| `GetEnvironmentBlueprintConfigurationErrorBody` | `amazon_datazone/errors/get_environment_blueprint_configuration_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_blueprint_configurations.list_environment_blueprint_configurations

- **Route**: `GET /v2/domains/{domainIdentifier}/environment-blueprint-configurations`
- **Auth**: `sigv4`
- **Signature**: `def list_environment_blueprint_configurations(domain_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEnvironmentBlueprintConfigurationsOutput`
- **Returns (raw)**: `ApiResult[ListEnvironmentBlueprintConfigurationsOutput, ListEnvironmentBlueprintConfigurationsErrorBody]`
- **Error**: `ListEnvironmentBlueprintConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEnvironmentBlueprintConfigurationsOutput` | `amazon_datazone/models/list_environment_blueprint_configurations_output.py` |
| `ListEnvironmentBlueprintConfigurationsErrorBody` | `amazon_datazone/errors/list_environment_blueprint_configurations_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.environment_blueprint_configurations.put_environment_blueprint_configuration

- **Route**: `PUT /v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def put_environment_blueprint_configuration(domain_identifier: str, environment_blueprint_identifier: str, *, body: V2DomainsEnvironmentBlueprintConfigurationsRequest | V2DomainsEnvironmentBlueprintConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_blueprint_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_blueprint_identifier` — path `environmentBlueprintIdentifier` · `body` — JSON body
- **Returns (parsed)**: `PutEnvironmentBlueprintConfigurationOutput`
- **Returns (raw)**: `ApiResult[PutEnvironmentBlueprintConfigurationOutput, PutEnvironmentBlueprintConfigurationErrorBody]`
- **Error**: `PutEnvironmentBlueprintConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsEnvironmentBlueprintConfigurationsRequest` | `amazon_datazone/models/v2_domains_environment_blueprint_configurations_request.py` |
| `V2DomainsEnvironmentBlueprintConfigurationsRequestDict` | `amazon_datazone/models/v2_domains_environment_blueprint_configurations_request.py` |
| `PutEnvironmentBlueprintConfigurationOutput` | `amazon_datazone/models/put_environment_blueprint_configuration_output.py` |
| `PutEnvironmentBlueprintConfigurationErrorBody` | `amazon_datazone/errors/put_environment_blueprint_configuration_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

