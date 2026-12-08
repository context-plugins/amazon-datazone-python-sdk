<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetadataGenerationRuns — operations

Accessor: `client.metadata_generation_runs` · Source: `amazon_datazone/apis/metadata_generation_runs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metadata_generation_runs.get_metadata_generation_run

- **Route**: `GET /v2/domains/{domainIdentifier}/metadata-generation-runs/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_metadata_generation_run(domain_identifier: str, identifier: str, *, type_: TypeVariantVipskwOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `type_` — query `type`
- **Returns (parsed)**: `GetMetadataGenerationRunOutput`
- **Returns (raw)**: `ApiResult[GetMetadataGenerationRunOutput, GetMetadataGenerationRunErrorBody]`
- **Error**: `GetMetadataGenerationRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeVariantVipskwOrStr` | `amazon_datazone/models/enums/type_variant_vipskw.py` |
| `GetMetadataGenerationRunOutput` | `amazon_datazone/models/get_metadata_generation_run_output.py` |
| `GetMetadataGenerationRunErrorBody` | `amazon_datazone/errors/get_metadata_generation_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.metadata_generation_runs.list_metadata_generation_runs

- **Route**: `GET /v2/domains/{domainIdentifier}/metadata-generation-runs`
- **Auth**: `sigv4`
- **Signature**: `def list_metadata_generation_runs(domain_identifier: str, *, status: StatusListMetadataGenerationRunsOrStr | None = None, type_: TypeVariantVipskwOrStr | None = None, next_token: str | None = None, max_results: int | None = None, target_identifier: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `status` — query · `type_` — query `type` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `target_identifier` — query `targetIdentifier`
- **Returns (parsed)**: `ListMetadataGenerationRunsOutput`
- **Returns (raw)**: `ApiResult[ListMetadataGenerationRunsOutput, ListMetadataGenerationRunsErrorBody]`
- **Error**: `ListMetadataGenerationRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListMetadataGenerationRunsOrStr` | `amazon_datazone/models/enums/status_list_metadata_generation_runs.py` |
| `TypeVariantVipskwOrStr` | `amazon_datazone/models/enums/type_variant_vipskw.py` |
| `ListMetadataGenerationRunsOutput` | `amazon_datazone/models/list_metadata_generation_runs_output.py` |
| `ListMetadataGenerationRunsErrorBody` | `amazon_datazone/errors/list_metadata_generation_runs_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.metadata_generation_runs.start_metadata_generation_run

- **Route**: `POST /v2/domains/{domainIdentifier}/metadata-generation-runs`
- **Auth**: `sigv4`
- **Signature**: `def start_metadata_generation_run(domain_identifier: str, *, body: V2DomainsMetadataGenerationRunsRequest | V2DomainsMetadataGenerationRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartMetadataGenerationRunOutput`
- **Returns (raw)**: `ApiResult[StartMetadataGenerationRunOutput, StartMetadataGenerationRunErrorBody]`
- **Error**: `StartMetadataGenerationRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsMetadataGenerationRunsRequest` | `amazon_datazone/models/v2_domains_metadata_generation_runs_request.py` |
| `V2DomainsMetadataGenerationRunsRequestDict` | `amazon_datazone/models/v2_domains_metadata_generation_runs_request.py` |
| `StartMetadataGenerationRunOutput` | `amazon_datazone/models/start_metadata_generation_run_output.py` |
| `StartMetadataGenerationRunErrorBody` | `amazon_datazone/errors/start_metadata_generation_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

