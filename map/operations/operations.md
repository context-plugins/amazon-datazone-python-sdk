<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_datazone/apis/operations.py` · 43 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.accept_predictions

- **Route**: `PUT /v2/domains/{domainIdentifier}/assets/{identifier}/accept-predictions`
- **Auth**: `sigv4`
- **Signature**: `def accept_predictions(domain_identifier: str, identifier: str, *, revision: str | None = None, body: V2DomainsAssetsAcceptPredictionsRequest | V2DomainsAssetsAcceptPredictionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `revision` — query · `body` — JSON body
- **Returns (parsed)**: `AcceptPredictionsOutput`
- **Returns (raw)**: `ApiResult[AcceptPredictionsOutput, AcceptPredictionsErrorBody]`
- **Error**: `AcceptPredictionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsAssetsAcceptPredictionsRequest` | `amazon_datazone/models/v2_domains_assets_accept_predictions_request.py` |
| `V2DomainsAssetsAcceptPredictionsRequestDict` | `amazon_datazone/models/v2_domains_assets_accept_predictions_request.py` |
| `AcceptPredictionsOutput` | `amazon_datazone/models/accept_predictions_output.py` |
| `AcceptPredictionsErrorBody` | `amazon_datazone/errors/accept_predictions_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.accept_subscription_request

- **Route**: `PUT /v2/domains/{domainIdentifier}/subscription-requests/{identifier}/accept`
- **Auth**: `sigv4`
- **Signature**: `def accept_subscription_request(domain_identifier: str, identifier: str, *, body: V2DomainsSubscriptionRequestsAcceptRequest | V2DomainsSubscriptionRequestsAcceptRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `AcceptSubscriptionRequestOutput`
- **Returns (raw)**: `ApiResult[AcceptSubscriptionRequestOutput, AcceptSubscriptionRequestErrorBody]`
- **Error**: `AcceptSubscriptionRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSubscriptionRequestsAcceptRequest` | `amazon_datazone/models/v2_domains_subscription_requests_accept_request.py` |
| `V2DomainsSubscriptionRequestsAcceptRequestDict` | `amazon_datazone/models/v2_domains_subscription_requests_accept_request.py` |
| `AcceptSubscriptionRequestOutput` | `amazon_datazone/models/accept_subscription_request_output.py` |
| `AcceptSubscriptionRequestErrorBody` | `amazon_datazone/errors/accept_subscription_request_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.add_entity_owner

- **Route**: `POST /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/addOwner`
- **Auth**: `sigv4`
- **Signature**: `def add_entity_owner(domain_identifier: str, entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr, entity_identifier: str, *, body: V2DomainsEntitiesEntityIdentifierAddOwnerRequest | V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_type`, `entity_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_type` — path `entityType` · `entity_identifier` — path `entityIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AddEntityOwnerErrorBody]`
- **Error**: `AddEntityOwnerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeAmazonDataZoneOperationsApiOrStr` | `amazon_datazone/models/enums/entity_type_amazon_data_zone_operations_api.py` |
| `V2DomainsEntitiesEntityIdentifierAddOwnerRequest` | `amazon_datazone/models/v2_domains_entities_entity_identifier_add_owner_request.py` |
| `V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict` | `amazon_datazone/models/v2_domains_entities_entity_identifier_add_owner_request.py` |
| `AddEntityOwnerErrorBody` | `amazon_datazone/errors/add_entity_owner_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.add_policy_grant

- **Route**: `POST /v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/addGrant`
- **Auth**: `sigv4`
- **Signature**: `def add_policy_grant(domain_identifier: str, entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr, entity_identifier: str, *, body: V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest | V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_type`, `entity_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_type` — path `entityType` · `entity_identifier` — path `entityIdentifier` · `body` — JSON body
- **Returns (parsed)**: `AddPolicyGrantOutput`
- **Returns (raw)**: `ApiResult[AddPolicyGrantOutput, AddPolicyGrantErrorBody]`
- **Error**: `AddPolicyGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeEnvironmentblueprintconfigurationOrStr` | `amazon_datazone/models/enums/entity_type_environmentblueprintconfiguration.py` |
| `V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest` | `amazon_datazone/models/v2_domains_policies_managed_entity_identifier_add_grant_request.py` |
| `V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict` | `amazon_datazone/models/v2_domains_policies_managed_entity_identifier_add_grant_request.py` |
| `AddPolicyGrantOutput` | `amazon_datazone/models/add_policy_grant_output.py` |
| `AddPolicyGrantErrorBody` | `amazon_datazone/errors/add_policy_grant_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.associate_environment_role

- **Route**: `PUT /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/roles/{environmentRoleArn}`
- **Auth**: `sigv4`
- **Signature**: `def associate_environment_role(domain_identifier: str, environment_identifier: str, environment_role_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`, `environment_role_arn`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `environment_role_arn` — path `environmentRoleArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateEnvironmentRoleErrorBody]`
- **Error**: `AssociateEnvironmentRoleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociateEnvironmentRoleErrorBody` | `amazon_datazone/errors/associate_environment_role_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.associate_governed_terms

- **Route**: `PATCH /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/associate-governed-terms`
- **Auth**: `sigv4`
- **Signature**: `def associate_governed_terms(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeAssetOrStr, *, body: V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest | V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_identifier`, `entity_type`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_identifier` — path `entityIdentifier` · `entity_type` — path `entityType` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateGovernedTermsErrorBody]`
- **Error**: `AssociateGovernedTermsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeAssetOrStr` | `amazon_datazone/models/enums/entity_type_asset.py` |
| `V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest` | `amazon_datazone/models/v2_domains_entities_entity_identifier_associate_governed_terms_request.py` |
| `V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict` | `amazon_datazone/models/v2_domains_entities_entity_identifier_associate_governed_terms_request.py` |
| `AssociateGovernedTermsErrorBody` | `amazon_datazone/errors/associate_governed_terms_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.batch_get_attributes_metadata

- **Route**: `GET /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/attributes-metadata`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_attributes_metadata(domain_identifier: str, entity_type: EntityTypeAssetListingOrStr, entity_identifier: str, attribute_identifier: list[str], *, entity_revision: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_type`, `entity_identifier`, `attribute_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_type` — path `entityType` · `entity_identifier` — path `entityIdentifier` · `attribute_identifier` — query `attributeIdentifier` · `entity_revision` — query `entityRevision`
- **Returns (parsed)**: `BatchGetAttributesMetadataOutput`
- **Returns (raw)**: `ApiResult[BatchGetAttributesMetadataOutput, BatchGetAttributesMetadataErrorBody]`
- **Error**: `BatchGetAttributesMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeAssetListingOrStr` | `amazon_datazone/models/enums/entity_type_asset_listing.py` |
| `BatchGetAttributesMetadataOutput` | `amazon_datazone/models/batch_get_attributes_metadata_output.py` |
| `BatchGetAttributesMetadataErrorBody` | `amazon_datazone/errors/batch_get_attributes_metadata_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.batch_put_attributes_metadata

- **Route**: `PUT /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/attributes-metadata`
- **Auth**: `sigv4`
- **Signature**: `def batch_put_attributes_metadata(domain_identifier: str, entity_type: EntityTypeAssetListingOrStr, entity_identifier: str, *, body: V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest | V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_type`, `entity_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_type` — path `entityType` · `entity_identifier` — path `entityIdentifier` · `body` — JSON body
- **Returns (parsed)**: `BatchPutAttributesMetadataOutput`
- **Returns (raw)**: `ApiResult[BatchPutAttributesMetadataOutput, BatchPutAttributesMetadataErrorBody]`
- **Error**: `BatchPutAttributesMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeAssetListingOrStr` | `amazon_datazone/models/enums/entity_type_asset_listing.py` |
| `V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest` | `amazon_datazone/models/v2_domains_entities_entity_identifier_attributes_metadata_request.py` |
| `V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict` | `amazon_datazone/models/v2_domains_entities_entity_identifier_attributes_metadata_request.py` |
| `BatchPutAttributesMetadataOutput` | `amazon_datazone/models/batch_put_attributes_metadata_output.py` |
| `BatchPutAttributesMetadataErrorBody` | `amazon_datazone/errors/batch_put_attributes_metadata_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.cancel_metadata_generation_run

- **Route**: `POST /v2/domains/{domainIdentifier}/metadata-generation-runs/{identifier}/cancel`
- **Auth**: `sigv4`
- **Signature**: `def cancel_metadata_generation_run(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelMetadataGenerationRunErrorBody]`
- **Error**: `CancelMetadataGenerationRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelMetadataGenerationRunErrorBody` | `amazon_datazone/errors/cancel_metadata_generation_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.cancel_subscription

- **Route**: `PUT /v2/domains/{domainIdentifier}/subscriptions/{identifier}/cancel`
- **Auth**: `sigv4`
- **Signature**: `def cancel_subscription(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `CancelSubscriptionOutput`
- **Returns (raw)**: `ApiResult[CancelSubscriptionOutput, CancelSubscriptionErrorBody]`
- **Error**: `CancelSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelSubscriptionOutput` | `amazon_datazone/models/cancel_subscription_output.py` |
| `CancelSubscriptionErrorBody` | `amazon_datazone/errors/cancel_subscription_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.create_project_membership

- **Route**: `POST /v2/domains/{domainIdentifier}/projects/{projectIdentifier}/createMembership`
- **Auth**: `sigv4`
- **Signature**: `def create_project_membership(domain_identifier: str, project_identifier: str, *, body: V2DomainsProjectsCreateMembershipRequest | V2DomainsProjectsCreateMembershipRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `project_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `project_identifier` — path `projectIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateProjectMembershipErrorBody]`
- **Error**: `CreateProjectMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsProjectsCreateMembershipRequest` | `amazon_datazone/models/v2_domains_projects_create_membership_request.py` |
| `V2DomainsProjectsCreateMembershipRequestDict` | `amazon_datazone/models/v2_domains_projects_create_membership_request.py` |
| `CreateProjectMembershipErrorBody` | `amazon_datazone/errors/create_project_membership_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.delete_project_membership

- **Route**: `POST /v2/domains/{domainIdentifier}/projects/{projectIdentifier}/deleteMembership`
- **Auth**: `sigv4`
- **Signature**: `def delete_project_membership(domain_identifier: str, project_identifier: str, *, body: V2DomainsProjectsDeleteMembershipRequest | V2DomainsProjectsDeleteMembershipRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `project_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `project_identifier` — path `projectIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteProjectMembershipErrorBody]`
- **Error**: `DeleteProjectMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsProjectsDeleteMembershipRequest` | `amazon_datazone/models/v2_domains_projects_delete_membership_request.py` |
| `V2DomainsProjectsDeleteMembershipRequestDict` | `amazon_datazone/models/v2_domains_projects_delete_membership_request.py` |
| `DeleteProjectMembershipErrorBody` | `amazon_datazone/errors/delete_project_membership_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.disassociate_environment_role

- **Route**: `DELETE /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/roles/{environmentRoleArn}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_environment_role(domain_identifier: str, environment_identifier: str, environment_role_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`, `environment_role_arn`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier` · `environment_role_arn` — path `environmentRoleArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateEnvironmentRoleErrorBody]`
- **Error**: `DisassociateEnvironmentRoleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateEnvironmentRoleErrorBody` | `amazon_datazone/errors/disassociate_environment_role_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.disassociate_governed_terms

- **Route**: `PATCH /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/disassociate-governed-terms`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_governed_terms(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeAssetOrStr, *, body: V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest | V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_identifier`, `entity_type`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_identifier` — path `entityIdentifier` · `entity_type` — path `entityType` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateGovernedTermsErrorBody]`
- **Error**: `DisassociateGovernedTermsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeAssetOrStr` | `amazon_datazone/models/enums/entity_type_asset.py` |
| `V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest` | `amazon_datazone/models/v2_domains_entities_entity_identifier_disassociate_governed_terms_request.py` |
| `V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict` | `amazon_datazone/models/v2_domains_entities_entity_identifier_disassociate_governed_terms_request.py` |
| `DisassociateGovernedTermsErrorBody` | `amazon_datazone/errors/disassociate_governed_terms_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.get_data_source_run

- **Route**: `GET /v2/domains/{domainIdentifier}/data-source-runs/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_data_source_run(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetDataSourceRunOutput`
- **Returns (raw)**: `ApiResult[GetDataSourceRunOutput, GetDataSourceRunErrorBody]`
- **Error**: `GetDataSourceRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataSourceRunOutput` | `amazon_datazone/models/get_data_source_run_output.py` |
| `GetDataSourceRunErrorBody` | `amazon_datazone/errors/get_data_source_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.get_environment_credentials

- **Route**: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/credentials`
- **Auth**: `sigv4`
- **Signature**: `def get_environment_credentials(domain_identifier: str, environment_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `environment_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `environment_identifier` — path `environmentIdentifier`
- **Returns (parsed)**: `GetEnvironmentCredentialsOutput`
- **Returns (raw)**: `ApiResult[GetEnvironmentCredentialsOutput, GetEnvironmentCredentialsErrorBody]`
- **Error**: `GetEnvironmentCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnvironmentCredentialsOutput` | `amazon_datazone/models/get_environment_credentials_output.py` |
| `GetEnvironmentCredentialsErrorBody` | `amazon_datazone/errors/get_environment_credentials_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.get_iam_portal_login_url

- **Route**: `POST /v2/domains/{domainIdentifier}/get-portal-login-url`
- **Auth**: `sigv4`
- **Signature**: `def get_iam_portal_login_url(domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier`
- **Returns (parsed)**: `GetIamPortalLoginUrlOutput`
- **Returns (raw)**: `ApiResult[GetIamPortalLoginUrlOutput, GetIamPortalLoginUrlErrorBody]`
- **Error**: `GetIamPortalLoginUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIamPortalLoginUrlOutput` | `amazon_datazone/models/get_iam_portal_login_url_output.py` |
| `GetIamPortalLoginUrlErrorBody` | `amazon_datazone/errors/get_iam_portal_login_url_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.get_job_run

- **Route**: `GET /v2/domains/{domainIdentifier}/jobRuns/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_job_run(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetJobRunOutput`
- **Returns (raw)**: `ApiResult[GetJobRunOutput, GetJobRunErrorBody]`
- **Error**: `GetJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobRunOutput` | `amazon_datazone/models/get_job_run_output.py` |
| `GetJobRunErrorBody` | `amazon_datazone/errors/get_job_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.get_notebook_export

- **Route**: `GET /v2/domains/{domainIdentifier}/notebook-exports/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_notebook_export(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path
- **Returns (parsed)**: `GetNotebookExportOutput`
- **Returns (raw)**: `ApiResult[GetNotebookExportOutput, GetNotebookExportErrorBody]`
- **Error**: `GetNotebookExportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNotebookExportOutput` | `amazon_datazone/models/get_notebook_export_output.py` |
| `GetNotebookExportErrorBody` | `amazon_datazone/errors/get_notebook_export_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.list_accounts_in_account_pool

- **Route**: `GET /v2/domains/{domainIdentifier}/account-pools/{identifier}/accounts`
- **Auth**: `sigv4`
- **Signature**: `def list_accounts_in_account_pool(domain_identifier: str, identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAccountsInAccountPoolOutput`
- **Returns (raw)**: `ApiResult[ListAccountsInAccountPoolOutput, ListAccountsInAccountPoolErrorBody]`
- **Error**: `ListAccountsInAccountPoolErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAccountsInAccountPoolOutput` | `amazon_datazone/models/list_accounts_in_account_pool_output.py` |
| `ListAccountsInAccountPoolErrorBody` | `amazon_datazone/errors/list_accounts_in_account_pool_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.list_data_source_run_activities

- **Route**: `GET /v2/domains/{domainIdentifier}/data-source-runs/{identifier}/activities`
- **Auth**: `sigv4`
- **Signature**: `def list_data_source_run_activities(domain_identifier: str, identifier: str, *, status: StatusListDataSourceRunActivitiesOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDataSourceRunActivitiesOutput`
- **Returns (raw)**: `ApiResult[ListDataSourceRunActivitiesOutput, ListDataSourceRunActivitiesErrorBody]`
- **Error**: `ListDataSourceRunActivitiesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListDataSourceRunActivitiesOrStr` | `amazon_datazone/models/enums/status_list_data_source_run_activities.py` |
| `ListDataSourceRunActivitiesOutput` | `amazon_datazone/models/list_data_source_run_activities_output.py` |
| `ListDataSourceRunActivitiesErrorBody` | `amazon_datazone/errors/list_data_source_run_activities_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.list_entity_owners

- **Route**: `GET /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/owners`
- **Auth**: `sigv4`
- **Signature**: `def list_entity_owners(domain_identifier: str, entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr, entity_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_type`, `entity_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_type` — path `entityType` · `entity_identifier` — path `entityIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEntityOwnersOutput`
- **Returns (raw)**: `ApiResult[ListEntityOwnersOutput, ListEntityOwnersErrorBody]`
- **Error**: `ListEntityOwnersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeAmazonDataZoneOperationsApiOrStr` | `amazon_datazone/models/enums/entity_type_amazon_data_zone_operations_api.py` |
| `ListEntityOwnersOutput` | `amazon_datazone/models/list_entity_owners_output.py` |
| `ListEntityOwnersErrorBody` | `amazon_datazone/errors/list_entity_owners_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.list_lineage_node_history

- **Route**: `GET /v2/domains/{domainIdentifier}/lineage/nodes/{identifier}/history`
- **Auth**: `sigv4`
- **Signature**: `def list_lineage_node_history(domain_identifier: str, identifier: str, *, max_results: int | None = None, next_token: str | None = None, direction: DirectionOrStr | None = None, timestamp_gte: str | None = None, timestamp_lte: str | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `direction` — query · `timestamp_gte` — query `timestampGTE` · `timestamp_lte` — query `timestampLTE` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListLineageNodeHistoryOutput`
- **Returns (raw)**: `ApiResult[ListLineageNodeHistoryOutput, ListLineageNodeHistoryErrorBody]`
- **Error**: `ListLineageNodeHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DirectionOrStr` | `amazon_datazone/models/enums/direction.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListLineageNodeHistoryOutput` | `amazon_datazone/models/list_lineage_node_history_output.py` |
| `ListLineageNodeHistoryErrorBody` | `amazon_datazone/errors/list_lineage_node_history_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.list_notifications

- **Route**: `GET /v2/domains/{domainIdentifier}/notifications`
- **Auth**: `sigv4`
- **Signature**: `def list_notifications(domain_identifier: str, type_: TypeListNotificationsOrStr, *, after_timestamp: str | None = None, before_timestamp: str | None = None, subjects: list[str] | None = None, task_status: TaskStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `type_`
- **Params**: `domain_identifier` — path `domainIdentifier` · `type_` — query `type` · `after_timestamp` — query `afterTimestamp` · `before_timestamp` — query `beforeTimestamp` · `subjects` — query · `task_status` — query `taskStatus` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListNotificationsOutput`
- **Returns (raw)**: `ApiResult[ListNotificationsOutput, ListNotificationsErrorBody]`
- **Error**: `ListNotificationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListNotificationsOrStr` | `amazon_datazone/models/enums/type_list_notifications.py` |
| `TaskStatusOrStr` | `amazon_datazone/models/enums/task_status.py` |
| `ListNotificationsOutput` | `amazon_datazone/models/list_notifications_output.py` |
| `ListNotificationsErrorBody` | `amazon_datazone/errors/list_notifications_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.list_policy_grants

- **Route**: `GET /v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/grants`
- **Auth**: `sigv4`
- **Signature**: `def list_policy_grants(domain_identifier: str, entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr, entity_identifier: str, policy_type: PolicyTypeListPolicyGrantsOrStr, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_type`, `entity_identifier`, `policy_type`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_type` — path `entityType` · `entity_identifier` — path `entityIdentifier` · `policy_type` — query `policyType` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPolicyGrantsOutput`
- **Returns (raw)**: `ApiResult[ListPolicyGrantsOutput, ListPolicyGrantsErrorBody]`
- **Error**: `ListPolicyGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeEnvironmentblueprintconfigurationOrStr` | `amazon_datazone/models/enums/entity_type_environmentblueprintconfiguration.py` |
| `PolicyTypeListPolicyGrantsOrStr` | `amazon_datazone/models/enums/policy_type_list_policy_grants.py` |
| `ListPolicyGrantsOutput` | `amazon_datazone/models/list_policy_grants_output.py` |
| `ListPolicyGrantsErrorBody` | `amazon_datazone/errors/list_policy_grants_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.list_project_memberships

- **Route**: `GET /v2/domains/{domainIdentifier}/projects/{projectIdentifier}/memberships`
- **Auth**: `sigv4`
- **Signature**: `def list_project_memberships(domain_identifier: str, project_identifier: str, *, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `project_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `project_identifier` — path `projectIdentifier` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListProjectMembershipsOutput`
- **Returns (raw)**: `ApiResult[ListProjectMembershipsOutput, ListProjectMembershipsErrorBody]`
- **Error**: `ListProjectMembershipsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `amazon_datazone/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_datazone/models/enums/sort_order.py` |
| `ListProjectMembershipsOutput` | `amazon_datazone/models/list_project_memberships_output.py` |
| `ListProjectMembershipsErrorBody` | `amazon_datazone/errors/list_project_memberships_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.list_rules

- **Route**: `GET /v2/domains/{domainIdentifier}/list-rules/{targetType}/{targetIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def list_rules(domain_identifier: str, target_type: TargetTypeListRulesOrStr, target_identifier: str, *, rule_type: RuleTypeListRulesOrStr | None = None, rule_action: RuleActionOrStr | None = None, project_ids: list[str] | None = None, asset_types: list[str] | None = None, data_product: bool | None = None, include_cascaded: bool | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `target_type`, `target_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `target_type` — path `targetType` · `target_identifier` — path `targetIdentifier` · `rule_type` — query `ruleType` · `rule_action` — query `ruleAction` · `project_ids` — query `projectIds` · `asset_types` — query `assetTypes` · `data_product` — query `dataProduct` · `include_cascaded` — query `includeCascaded` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRulesOutput`
- **Returns (raw)**: `ApiResult[ListRulesOutput, ListRulesErrorBody]`
- **Error**: `ListRulesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetTypeListRulesOrStr` | `amazon_datazone/models/enums/target_type_list_rules.py` |
| `RuleTypeListRulesOrStr` | `amazon_datazone/models/enums/rule_type_list_rules.py` |
| `RuleActionOrStr` | `amazon_datazone/models/enums/rule_action.py` |
| `ListRulesOutput` | `amazon_datazone/models/list_rules_output.py` |
| `ListRulesErrorBody` | `amazon_datazone/errors/list_rules_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.query_graph

- **Route**: `POST /v2/domains/{domainIdentifier}/graph/query`
- **Auth**: `sigv4`
- **Signature**: `def query_graph(domain_identifier: str, *, max_results: int | None = None, next_token: str | None = None, body: V2DomainsGraphQueryRequest | V2DomainsGraphQueryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `QueryGraphOutput`
- **Returns (raw)**: `ApiResult[QueryGraphOutput, QueryGraphErrorBody]`
- **Error**: `QueryGraphErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsGraphQueryRequest` | `amazon_datazone/models/v2_domains_graph_query_request.py` |
| `V2DomainsGraphQueryRequestDict` | `amazon_datazone/models/v2_domains_graph_query_request.py` |
| `QueryGraphOutput` | `amazon_datazone/models/query_graph_output.py` |
| `QueryGraphErrorBody` | `amazon_datazone/errors/query_graph_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.reject_predictions

- **Route**: `PUT /v2/domains/{domainIdentifier}/assets/{identifier}/reject-predictions`
- **Auth**: `sigv4`
- **Signature**: `def reject_predictions(domain_identifier: str, identifier: str, *, revision: str | None = None, body: V2DomainsAssetsRejectPredictionsRequest | V2DomainsAssetsRejectPredictionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `revision` — query · `body` — JSON body
- **Returns (parsed)**: `RejectPredictionsOutput`
- **Returns (raw)**: `ApiResult[RejectPredictionsOutput, RejectPredictionsErrorBody]`
- **Error**: `RejectPredictionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsAssetsRejectPredictionsRequest` | `amazon_datazone/models/v2_domains_assets_reject_predictions_request.py` |
| `V2DomainsAssetsRejectPredictionsRequestDict` | `amazon_datazone/models/v2_domains_assets_reject_predictions_request.py` |
| `RejectPredictionsOutput` | `amazon_datazone/models/reject_predictions_output.py` |
| `RejectPredictionsErrorBody` | `amazon_datazone/errors/reject_predictions_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.reject_subscription_request

- **Route**: `PUT /v2/domains/{domainIdentifier}/subscription-requests/{identifier}/reject`
- **Auth**: `sigv4`
- **Signature**: `def reject_subscription_request(domain_identifier: str, identifier: str, *, body: V2DomainsSubscriptionRequestsRejectRequest | V2DomainsSubscriptionRequestsRejectRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `RejectSubscriptionRequestOutput`
- **Returns (raw)**: `ApiResult[RejectSubscriptionRequestOutput, RejectSubscriptionRequestErrorBody]`
- **Error**: `RejectSubscriptionRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSubscriptionRequestsRejectRequest` | `amazon_datazone/models/v2_domains_subscription_requests_reject_request.py` |
| `V2DomainsSubscriptionRequestsRejectRequestDict` | `amazon_datazone/models/v2_domains_subscription_requests_reject_request.py` |
| `RejectSubscriptionRequestOutput` | `amazon_datazone/models/reject_subscription_request_output.py` |
| `RejectSubscriptionRequestErrorBody` | `amazon_datazone/errors/reject_subscription_request_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.remove_entity_owner

- **Route**: `POST /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/removeOwner`
- **Auth**: `sigv4`
- **Signature**: `def remove_entity_owner(domain_identifier: str, entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr, entity_identifier: str, *, body: V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest | V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_type`, `entity_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_type` — path `entityType` · `entity_identifier` — path `entityIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveEntityOwnerErrorBody]`
- **Error**: `RemoveEntityOwnerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeAmazonDataZoneOperationsApiOrStr` | `amazon_datazone/models/enums/entity_type_amazon_data_zone_operations_api.py` |
| `V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest` | `amazon_datazone/models/v2_domains_entities_entity_identifier_remove_owner_request.py` |
| `V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict` | `amazon_datazone/models/v2_domains_entities_entity_identifier_remove_owner_request.py` |
| `RemoveEntityOwnerErrorBody` | `amazon_datazone/errors/remove_entity_owner_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.remove_policy_grant

- **Route**: `POST /v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/removeGrant`
- **Auth**: `sigv4`
- **Signature**: `def remove_policy_grant(domain_identifier: str, entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr, entity_identifier: str, *, body: V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest | V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `entity_type`, `entity_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `entity_type` — path `entityType` · `entity_identifier` — path `entityIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemovePolicyGrantErrorBody]`
- **Error**: `RemovePolicyGrantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeEnvironmentblueprintconfigurationOrStr` | `amazon_datazone/models/enums/entity_type_environmentblueprintconfiguration.py` |
| `V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest` | `amazon_datazone/models/v2_domains_policies_managed_entity_identifier_remove_grant_request.py` |
| `V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict` | `amazon_datazone/models/v2_domains_policies_managed_entity_identifier_remove_grant_request.py` |
| `RemovePolicyGrantErrorBody` | `amazon_datazone/errors/remove_policy_grant_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.revoke_subscription

- **Route**: `PUT /v2/domains/{domainIdentifier}/subscriptions/{identifier}/revoke`
- **Auth**: `sigv4`
- **Signature**: `def revoke_subscription(domain_identifier: str, identifier: str, *, body: V2DomainsSubscriptionsRevokeRequest | V2DomainsSubscriptionsRevokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `RevokeSubscriptionOutput`
- **Returns (raw)**: `ApiResult[RevokeSubscriptionOutput, RevokeSubscriptionErrorBody]`
- **Error**: `RevokeSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSubscriptionsRevokeRequest` | `amazon_datazone/models/v2_domains_subscriptions_revoke_request.py` |
| `V2DomainsSubscriptionsRevokeRequestDict` | `amazon_datazone/models/v2_domains_subscriptions_revoke_request.py` |
| `RevokeSubscriptionOutput` | `amazon_datazone/models/revoke_subscription_output.py` |
| `RevokeSubscriptionErrorBody` | `amazon_datazone/errors/revoke_subscription_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.search

- **Route**: `POST /v2/domains/{domainIdentifier}/search`
- **Auth**: `sigv4`
- **Signature**: `def search(domain_identifier: str, *, body: V2DomainsSearchRequest | V2DomainsSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `SearchOutput`
- **Returns (raw)**: `ApiResult[SearchOutput, SearchErrorBody]`
- **Error**: `SearchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSearchRequest` | `amazon_datazone/models/v2_domains_search_request.py` |
| `V2DomainsSearchRequestDict` | `amazon_datazone/models/v2_domains_search_request.py` |
| `SearchOutput` | `amazon_datazone/models/search_output.py` |
| `SearchErrorBody` | `amazon_datazone/errors/search_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.search_group_profiles

- **Route**: `POST /v2/domains/{domainIdentifier}/search-group-profiles`
- **Auth**: `sigv4`
- **Signature**: `def search_group_profiles(domain_identifier: str, *, body: V2DomainsSearchGroupProfilesRequest | V2DomainsSearchGroupProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `SearchGroupProfilesOutput`
- **Returns (raw)**: `ApiResult[SearchGroupProfilesOutput, SearchGroupProfilesErrorBody]`
- **Error**: `SearchGroupProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSearchGroupProfilesRequest` | `amazon_datazone/models/v2_domains_search_group_profiles_request.py` |
| `V2DomainsSearchGroupProfilesRequestDict` | `amazon_datazone/models/v2_domains_search_group_profiles_request.py` |
| `SearchGroupProfilesOutput` | `amazon_datazone/models/search_group_profiles_output.py` |
| `SearchGroupProfilesErrorBody` | `amazon_datazone/errors/search_group_profiles_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.search_types

- **Route**: `POST /v2/domains/{domainIdentifier}/types-search`
- **Auth**: `sigv4`
- **Signature**: `def search_types(domain_identifier: str, *, body: V2DomainsTypesSearchRequest | V2DomainsTypesSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `SearchTypesOutput`
- **Returns (raw)**: `ApiResult[SearchTypesOutput, SearchTypesErrorBody]`
- **Error**: `SearchTypesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsTypesSearchRequest` | `amazon_datazone/models/v2_domains_types_search_request.py` |
| `V2DomainsTypesSearchRequestDict` | `amazon_datazone/models/v2_domains_types_search_request.py` |
| `SearchTypesOutput` | `amazon_datazone/models/search_types_output.py` |
| `SearchTypesErrorBody` | `amazon_datazone/errors/search_types_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.search_user_profiles

- **Route**: `POST /v2/domains/{domainIdentifier}/search-user-profiles`
- **Auth**: `sigv4`
- **Signature**: `def search_user_profiles(domain_identifier: str, *, body: V2DomainsSearchUserProfilesRequest | V2DomainsSearchUserProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `SearchUserProfilesOutput`
- **Returns (raw)**: `ApiResult[SearchUserProfilesOutput, SearchUserProfilesErrorBody]`
- **Error**: `SearchUserProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSearchUserProfilesRequest` | `amazon_datazone/models/v2_domains_search_user_profiles_request.py` |
| `V2DomainsSearchUserProfilesRequestDict` | `amazon_datazone/models/v2_domains_search_user_profiles_request.py` |
| `SearchUserProfilesOutput` | `amazon_datazone/models/search_user_profiles_output.py` |
| `SearchUserProfilesErrorBody` | `amazon_datazone/errors/search_user_profiles_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.start_notebook_export

- **Route**: `POST /v2/domains/{domainIdentifier}/notebook-exports`
- **Auth**: `sigv4`
- **Signature**: `def start_notebook_export(domain_identifier: str, *, body: V2DomainsNotebookExportsRequest | V2DomainsNotebookExportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartNotebookExportOutput`
- **Returns (raw)**: `ApiResult[StartNotebookExportOutput, StartNotebookExportErrorBody]`
- **Error**: `StartNotebookExportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsNotebookExportsRequest` | `amazon_datazone/models/v2_domains_notebook_exports_request.py` |
| `V2DomainsNotebookExportsRequestDict` | `amazon_datazone/models/v2_domains_notebook_exports_request.py` |
| `StartNotebookExportOutput` | `amazon_datazone/models/start_notebook_export_output.py` |
| `StartNotebookExportErrorBody` | `amazon_datazone/errors/start_notebook_export_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.start_notebook_import

- **Route**: `POST /v2/domains/{domainIdentifier}/notebook-imports`
- **Auth**: `sigv4`
- **Signature**: `def start_notebook_import(domain_identifier: str, *, body: V2DomainsNotebookImportsRequest | V2DomainsNotebookImportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartNotebookImportOutput`
- **Returns (raw)**: `ApiResult[StartNotebookImportOutput, StartNotebookImportErrorBody]`
- **Error**: `StartNotebookImportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsNotebookImportsRequest` | `amazon_datazone/models/v2_domains_notebook_imports_request.py` |
| `V2DomainsNotebookImportsRequestDict` | `amazon_datazone/models/v2_domains_notebook_imports_request.py` |
| `StartNotebookImportOutput` | `amazon_datazone/models/start_notebook_import_output.py` |
| `StartNotebookImportErrorBody` | `amazon_datazone/errors/start_notebook_import_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.start_notebook_sync

- **Route**: `POST /v2/domains/{domainIdentifier}/notebook-syncs`
- **Auth**: `sigv4`
- **Signature**: `def start_notebook_sync(domain_identifier: str, *, body: V2DomainsNotebookSyncsRequest | V2DomainsNotebookSyncsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartNotebookSyncOutput`
- **Returns (raw)**: `ApiResult[StartNotebookSyncOutput, StartNotebookSyncErrorBody]`
- **Error**: `StartNotebookSyncErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsNotebookSyncsRequest` | `amazon_datazone/models/v2_domains_notebook_syncs_request.py` |
| `V2DomainsNotebookSyncsRequestDict` | `amazon_datazone/models/v2_domains_notebook_syncs_request.py` |
| `StartNotebookSyncOutput` | `amazon_datazone/models/start_notebook_sync_output.py` |
| `StartNotebookSyncErrorBody` | `amazon_datazone/errors/start_notebook_sync_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_datazone/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.stop_notebook_run

- **Route**: `PUT /v2/domains/{domainIdentifier}/notebook-runs/{identifier}/stop`
- **Auth**: `sigv4`
- **Signature**: `def stop_notebook_run(domain_identifier: str, identifier: str, *, body: V2DomainsNotebookRunsStopRequest | V2DomainsNotebookRunsStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `StopNotebookRunOutput`
- **Returns (raw)**: `ApiResult[StopNotebookRunOutput, StopNotebookRunErrorBody]`
- **Error**: `StopNotebookRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsNotebookRunsStopRequest` | `amazon_datazone/models/v2_domains_notebook_runs_stop_request.py` |
| `V2DomainsNotebookRunsStopRequestDict` | `amazon_datazone/models/v2_domains_notebook_runs_stop_request.py` |
| `StopNotebookRunOutput` | `amazon_datazone/models/stop_notebook_run_output.py` |
| `StopNotebookRunErrorBody` | `amazon_datazone/errors/stop_notebook_run_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.update_root_domain_unit_owner

- **Route**: `PATCH /v2/domains/{domainIdentifier}/root-domain-unit-owner`
- **Auth**: `sigv4`
- **Signature**: `def update_root_domain_unit_owner(domain_identifier: str, *, body: V2DomainsRootDomainUnitOwnerRequest | V2DomainsRootDomainUnitOwnerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateRootDomainUnitOwnerErrorBody]`
- **Error**: `UpdateRootDomainUnitOwnerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsRootDomainUnitOwnerRequest` | `amazon_datazone/models/v2_domains_root_domain_unit_owner_request.py` |
| `V2DomainsRootDomainUnitOwnerRequestDict` | `amazon_datazone/models/v2_domains_root_domain_unit_owner_request.py` |
| `UpdateRootDomainUnitOwnerErrorBody` | `amazon_datazone/errors/update_root_domain_unit_owner_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

### client.operations.update_subscription_grant_status

- **Route**: `PATCH /v2/domains/{domainIdentifier}/subscription-grants/{identifier}/status/{assetIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_subscription_grant_status(domain_identifier: str, identifier: str, asset_identifier: str, *, body: V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest | V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_identifier`, `identifier`, `asset_identifier`
- **Params**: `domain_identifier` — path `domainIdentifier` · `identifier` — path · `asset_identifier` — path `assetIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateSubscriptionGrantStatusOutput`
- **Returns (raw)**: `ApiResult[UpdateSubscriptionGrantStatusOutput, UpdateSubscriptionGrantStatusErrorBody]`
- **Error**: `UpdateSubscriptionGrantStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest` | `amazon_datazone/models/v2_domains_subscription_grants_status_asset_identifier_request.py` |
| `V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict` | `amazon_datazone/models/v2_domains_subscription_grants_status_asset_identifier_request.py` |
| `UpdateSubscriptionGrantStatusOutput` | `amazon_datazone/models/update_subscription_grant_status_output.py` |
| `UpdateSubscriptionGrantStatusErrorBody` | `amazon_datazone/errors/update_subscription_grant_status_error.py` |
| `ValidationException` | `amazon_datazone/models/validation_exception.py` |
| `UnauthorizedException` | `amazon_datazone/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_datazone/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_datazone/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_datazone/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_datazone/models/throttling_exception.py` |
| `InternalServerException` | `amazon_datazone/models/internal_server_exception.py` |

