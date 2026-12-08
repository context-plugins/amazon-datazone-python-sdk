<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataExportConfiguration — operations

Accessor: `client.data_export_configuration` · Source: `amazon_datazone/apis/data_export_configuration.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_export_configuration.delete_data_export_configuration

- **Route**: `DELETE /v2/domains/{domainIdentifier}/data-export-configuration`
- **Auth**: `sigv4`
- **Signature**: `def delete_data_export_configuration(domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDataExportConfigurationErrorBody]`
- **Error**: `DeleteDataExportConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataExportConfigurationErrorBody` | `amazon_datazone/errors/delete_data_export_configuration_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.data_export_configuration.get_data_export_configuration

- **Route**: `GET /v2/domains/{domainIdentifier}/data-export-configuration`
- **Auth**: `sigv4`
- **Signature**: `def get_data_export_configuration(domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier`
- **Returns (parsed)**: `GetDataExportConfigurationOutput`
- **Returns (raw)**: `ApiResult[GetDataExportConfigurationOutput, GetDataExportConfigurationErrorBody]`
- **Error**: `GetDataExportConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataExportConfigurationOutput` | `amazon_datazone/models/get_data_export_configuration_output.py` |
| `GetDataExportConfigurationErrorBody` | `amazon_datazone/errors/get_data_export_configuration_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.data_export_configuration.put_data_export_configuration

- **Route**: `PUT /v2/domains/{domainIdentifier}/data-export-configuration`
- **Auth**: `sigv4`
- **Signature**: `def put_data_export_configuration(domain_identifier: str, *, body: V2DomainsDataExportConfigurationRequest | V2DomainsDataExportConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutDataExportConfigurationErrorBody]`
- **Error**: `PutDataExportConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsDataExportConfigurationRequest` | `amazon_datazone/models/v2_domains_data_export_configuration_request.py` |
| `V2DomainsDataExportConfigurationRequestDict` | `amazon_datazone/models/v2_domains_data_export_configuration_request.py` |
| `PutDataExportConfigurationErrorBody` | `amazon_datazone/errors/put_data_export_configuration_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

