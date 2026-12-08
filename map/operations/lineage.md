<!-- Generated file — do not edit; regenerated with the SDK. -->

# Lineage — operations

Accessor: `client.lineage` · Source: `amazon_datazone/apis/lineage.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lineage.delete_lineage_event

- **Route**: `DELETE /v2/domains/{domainIdentifier}/lineage/events/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_lineage_event(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `DeleteLineageEventOutput`
- **Returns (raw)**: `ApiResult[DeleteLineageEventOutput, DeleteLineageEventErrorBody]`
- **Error**: `DeleteLineageEventErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLineageEventOutput` | `amazon_datazone/models/delete_lineage_event_output.py` |
| `DeleteLineageEventErrorBody` | `amazon_datazone/errors/delete_lineage_event_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.lineage.get_lineage_event

- **Route**: `GET /v2/domains/{domainIdentifier}/lineage/events/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_lineage_event(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetLineageEventOutput`
- **Returns (raw)**: `ApiResult[GetLineageEventOutput, GetLineageEventErrorBody]`
- **Error**: `GetLineageEventErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLineageEventOutput` | `amazon_datazone/models/get_lineage_event_output.py` |
| `GetLineageEventErrorBody` | `amazon_datazone/errors/get_lineage_event_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.lineage.get_lineage_node

- **Route**: `GET /v2/domains/{domainIdentifier}/lineage/nodes/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_lineage_node(domain_identifier: str, identifier: str, *, timestamp: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `timestamp` — query
- **Returns (parsed)**: `GetLineageNodeOutput`
- **Returns (raw)**: `ApiResult[GetLineageNodeOutput, GetLineageNodeErrorBody]`
- **Error**: `GetLineageNodeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLineageNodeOutput` | `amazon_datazone/models/get_lineage_node_output.py` |
| `GetLineageNodeErrorBody` | `amazon_datazone/errors/get_lineage_node_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.lineage.list_lineage_events

- **Route**: `GET /v2/domains/{domainIdentifier}/lineage/events`
- **Auth**: `sigv4`
- **Signature**: `def list_lineage_events(domain_identifier: str, *, max_results: int | None = None, timestamp_after: str | None = None, timestamp_before: str | None = None, processing_status: ProcessingStatusListLineageEventsOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `max_results` — query `maxResults` · `timestamp_after` — query `timestampAfter` · `timestamp_before` — query `timestampBefore` · `processing_status` — query `processingStatus` · `sort_order` — query `sortOrder` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListLineageEventsOutput`
- **Returns (raw)**: `ApiResult[ListLineageEventsOutput, ListLineageEventsErrorBody]`
- **Error**: `ListLineageEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProcessingStatusListLineageEventsOrStr` | `amazon_datazone/models/enums/processing_status_list_lineage_events.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListLineageEventsOutput` | `amazon_datazone/models/list_lineage_events_output.py` |
| `ListLineageEventsErrorBody` | `amazon_datazone/errors/list_lineage_events_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.lineage.post_lineage_event

- **Route**: `POST /v2/domains/{domainIdentifier}/lineage/events`
- **Auth**: `sigv4`
- **Signature**: `def post_lineage_event(domain_identifier: str, *, client_token: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `client_token` — header `Client-Token` · `body` — JSON body
- **Returns (parsed)**: `PostLineageEventOutput`
- **Returns (raw)**: `ApiResult[PostLineageEventOutput, PostLineageEventErrorBody]`
- **Error**: `PostLineageEventErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostLineageEventOutput` | `amazon_datazone/models/post_lineage_event_output.py` |
| `PostLineageEventErrorBody` | `amazon_datazone/errors/post_lineage_event_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

