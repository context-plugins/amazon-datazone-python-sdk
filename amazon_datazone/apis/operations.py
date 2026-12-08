from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.accept_predictions_error import AcceptPredictionsErrorBody, accept_predictions_error_mapper
from ..errors.accept_subscription_request_error import (
    AcceptSubscriptionRequestErrorBody,
    accept_subscription_request_error_mapper,
)
from ..errors.add_entity_owner_error import AddEntityOwnerErrorBody, add_entity_owner_error_mapper
from ..errors.add_policy_grant_error import AddPolicyGrantErrorBody, add_policy_grant_error_mapper
from ..errors.associate_environment_role_error import (
    AssociateEnvironmentRoleErrorBody,
    associate_environment_role_error_mapper,
)
from ..errors.associate_governed_terms_error import (
    AssociateGovernedTermsErrorBody,
    associate_governed_terms_error_mapper,
)
from ..errors.batch_get_attributes_metadata_error import (
    BatchGetAttributesMetadataErrorBody,
    batch_get_attributes_metadata_error_mapper,
)
from ..errors.batch_put_attributes_metadata_error import (
    BatchPutAttributesMetadataErrorBody,
    batch_put_attributes_metadata_error_mapper,
)
from ..errors.cancel_metadata_generation_run_error import (
    CancelMetadataGenerationRunErrorBody,
    cancel_metadata_generation_run_error_mapper,
)
from ..errors.cancel_subscription_error import CancelSubscriptionErrorBody, cancel_subscription_error_mapper
from ..errors.create_project_membership_error import (
    CreateProjectMembershipErrorBody,
    create_project_membership_error_mapper,
)
from ..errors.delete_project_membership_error import (
    DeleteProjectMembershipErrorBody,
    delete_project_membership_error_mapper,
)
from ..errors.disassociate_environment_role_error import (
    DisassociateEnvironmentRoleErrorBody,
    disassociate_environment_role_error_mapper,
)
from ..errors.disassociate_governed_terms_error import (
    DisassociateGovernedTermsErrorBody,
    disassociate_governed_terms_error_mapper,
)
from ..errors.get_data_source_run_error import GetDataSourceRunErrorBody, get_data_source_run_error_mapper
from ..errors.get_environment_credentials_error import (
    GetEnvironmentCredentialsErrorBody,
    get_environment_credentials_error_mapper,
)
from ..errors.get_iam_portal_login_url_error import GetIamPortalLoginUrlErrorBody, get_iam_portal_login_url_error_mapper
from ..errors.get_job_run_error import GetJobRunErrorBody, get_job_run_error_mapper
from ..errors.get_notebook_export_error import GetNotebookExportErrorBody, get_notebook_export_error_mapper
from ..errors.list_accounts_in_account_pool_error import (
    ListAccountsInAccountPoolErrorBody,
    list_accounts_in_account_pool_error_mapper,
)
from ..errors.list_data_source_run_activities_error import (
    ListDataSourceRunActivitiesErrorBody,
    list_data_source_run_activities_error_mapper,
)
from ..errors.list_entity_owners_error import ListEntityOwnersErrorBody, list_entity_owners_error_mapper
from ..errors.list_lineage_node_history_error import (
    ListLineageNodeHistoryErrorBody,
    list_lineage_node_history_error_mapper,
)
from ..errors.list_notifications_error import ListNotificationsErrorBody, list_notifications_error_mapper
from ..errors.list_policy_grants_error import ListPolicyGrantsErrorBody, list_policy_grants_error_mapper
from ..errors.list_project_memberships_error import (
    ListProjectMembershipsErrorBody,
    list_project_memberships_error_mapper,
)
from ..errors.list_rules_error import ListRulesErrorBody, list_rules_error_mapper
from ..errors.query_graph_error import QueryGraphErrorBody, query_graph_error_mapper
from ..errors.reject_predictions_error import RejectPredictionsErrorBody, reject_predictions_error_mapper
from ..errors.reject_subscription_request_error import (
    RejectSubscriptionRequestErrorBody,
    reject_subscription_request_error_mapper,
)
from ..errors.remove_entity_owner_error import RemoveEntityOwnerErrorBody, remove_entity_owner_error_mapper
from ..errors.remove_policy_grant_error import RemovePolicyGrantErrorBody, remove_policy_grant_error_mapper
from ..errors.revoke_subscription_error import RevokeSubscriptionErrorBody, revoke_subscription_error_mapper
from ..errors.search_error import SearchErrorBody, search_error_mapper
from ..errors.search_group_profiles_error import SearchGroupProfilesErrorBody, search_group_profiles_error_mapper
from ..errors.search_types_error import SearchTypesErrorBody, search_types_error_mapper
from ..errors.search_user_profiles_error import SearchUserProfilesErrorBody, search_user_profiles_error_mapper
from ..errors.start_notebook_export_error import StartNotebookExportErrorBody, start_notebook_export_error_mapper
from ..errors.start_notebook_import_error import StartNotebookImportErrorBody, start_notebook_import_error_mapper
from ..errors.start_notebook_sync_error import StartNotebookSyncErrorBody, start_notebook_sync_error_mapper
from ..errors.stop_notebook_run_error import StopNotebookRunErrorBody, stop_notebook_run_error_mapper
from ..errors.update_root_domain_unit_owner_error import (
    UpdateRootDomainUnitOwnerErrorBody,
    update_root_domain_unit_owner_error_mapper,
)
from ..errors.update_subscription_grant_status_error import (
    UpdateSubscriptionGrantStatusErrorBody,
    update_subscription_grant_status_error_mapper,
)
from ..models.accept_predictions_output import AcceptPredictionsOutput
from ..models.accept_subscription_request_output import AcceptSubscriptionRequestOutput
from ..models.add_policy_grant_output import AddPolicyGrantOutput
from ..models.batch_get_attributes_metadata_output import BatchGetAttributesMetadataOutput
from ..models.batch_put_attributes_metadata_output import BatchPutAttributesMetadataOutput
from ..models.cancel_subscription_output import CancelSubscriptionOutput
from ..models.enums.direction import DirectionOrStr
from ..models.enums.entity_type_amazon_data_zone_operations_api import EntityTypeAmazonDataZoneOperationsApiOrStr
from ..models.enums.entity_type_asset import EntityTypeAssetOrStr
from ..models.enums.entity_type_asset_listing import EntityTypeAssetListingOrStr
from ..models.enums.entity_type_environmentblueprintconfiguration import (
    EntityTypeEnvironmentblueprintconfigurationOrStr,
)
from ..models.enums.policy_type_list_policy_grants import PolicyTypeListPolicyGrantsOrStr
from ..models.enums.rule_action import RuleActionOrStr
from ..models.enums.rule_type_list_rules import RuleTypeListRulesOrStr
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_list_data_source_run_activities import StatusListDataSourceRunActivitiesOrStr
from ..models.enums.target_type_list_rules import TargetTypeListRulesOrStr
from ..models.enums.task_status import TaskStatusOrStr
from ..models.enums.type_list_notifications import TypeListNotificationsOrStr
from ..models.get_data_source_run_output import GetDataSourceRunOutput
from ..models.get_environment_credentials_output import GetEnvironmentCredentialsOutput
from ..models.get_iam_portal_login_url_output import GetIamPortalLoginUrlOutput
from ..models.get_job_run_output import GetJobRunOutput
from ..models.get_notebook_export_output import GetNotebookExportOutput
from ..models.list_accounts_in_account_pool_output import ListAccountsInAccountPoolOutput
from ..models.list_data_source_run_activities_output import ListDataSourceRunActivitiesOutput
from ..models.list_entity_owners_output import ListEntityOwnersOutput
from ..models.list_lineage_node_history_output import ListLineageNodeHistoryOutput
from ..models.list_notifications_output import ListNotificationsOutput
from ..models.list_policy_grants_output import ListPolicyGrantsOutput
from ..models.list_project_memberships_output import ListProjectMembershipsOutput
from ..models.list_rules_output import ListRulesOutput
from ..models.query_graph_output import QueryGraphOutput
from ..models.reject_predictions_output import RejectPredictionsOutput
from ..models.reject_subscription_request_output import RejectSubscriptionRequestOutput
from ..models.revoke_subscription_output import RevokeSubscriptionOutput
from ..models.search_group_profiles_output import SearchGroupProfilesOutput
from ..models.search_output import SearchOutput
from ..models.search_types_output import SearchTypesOutput
from ..models.search_user_profiles_output import SearchUserProfilesOutput
from ..models.start_notebook_export_output import StartNotebookExportOutput
from ..models.start_notebook_import_output import StartNotebookImportOutput
from ..models.start_notebook_sync_output import StartNotebookSyncOutput
from ..models.stop_notebook_run_output import StopNotebookRunOutput
from ..models.update_subscription_grant_status_output import UpdateSubscriptionGrantStatusOutput
from ..models.v2_domains_assets_accept_predictions_request import (
    V2DomainsAssetsAcceptPredictionsRequest,
    V2DomainsAssetsAcceptPredictionsRequestDict,
)
from ..models.v2_domains_assets_reject_predictions_request import (
    V2DomainsAssetsRejectPredictionsRequest,
    V2DomainsAssetsRejectPredictionsRequestDict,
)
from ..models.v2_domains_entities_entity_identifier_add_owner_request import (
    V2DomainsEntitiesEntityIdentifierAddOwnerRequest,
    V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict,
)
from ..models.v2_domains_entities_entity_identifier_associate_governed_terms_request import (
    V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest,
    V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict,
)
from ..models.v2_domains_entities_entity_identifier_attributes_metadata_request import (
    V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest,
    V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict,
)
from ..models.v2_domains_entities_entity_identifier_disassociate_governed_terms_request import (
    V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest,
    V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict,
)
from ..models.v2_domains_entities_entity_identifier_remove_owner_request import (
    V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest,
    V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict,
)
from ..models.v2_domains_graph_query_request import V2DomainsGraphQueryRequest, V2DomainsGraphQueryRequestDict
from ..models.v2_domains_notebook_exports_request import (
    V2DomainsNotebookExportsRequest,
    V2DomainsNotebookExportsRequestDict,
)
from ..models.v2_domains_notebook_imports_request import (
    V2DomainsNotebookImportsRequest,
    V2DomainsNotebookImportsRequestDict,
)
from ..models.v2_domains_notebook_runs_stop_request import (
    V2DomainsNotebookRunsStopRequest,
    V2DomainsNotebookRunsStopRequestDict,
)
from ..models.v2_domains_notebook_syncs_request import V2DomainsNotebookSyncsRequest, V2DomainsNotebookSyncsRequestDict
from ..models.v2_domains_policies_managed_entity_identifier_add_grant_request import (
    V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest,
    V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict,
)
from ..models.v2_domains_policies_managed_entity_identifier_remove_grant_request import (
    V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest,
    V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict,
)
from ..models.v2_domains_projects_create_membership_request import (
    V2DomainsProjectsCreateMembershipRequest,
    V2DomainsProjectsCreateMembershipRequestDict,
)
from ..models.v2_domains_projects_delete_membership_request import (
    V2DomainsProjectsDeleteMembershipRequest,
    V2DomainsProjectsDeleteMembershipRequestDict,
)
from ..models.v2_domains_root_domain_unit_owner_request import (
    V2DomainsRootDomainUnitOwnerRequest,
    V2DomainsRootDomainUnitOwnerRequestDict,
)
from ..models.v2_domains_search_group_profiles_request import (
    V2DomainsSearchGroupProfilesRequest,
    V2DomainsSearchGroupProfilesRequestDict,
)
from ..models.v2_domains_search_request import V2DomainsSearchRequest, V2DomainsSearchRequestDict
from ..models.v2_domains_search_user_profiles_request import (
    V2DomainsSearchUserProfilesRequest,
    V2DomainsSearchUserProfilesRequestDict,
)
from ..models.v2_domains_subscription_grants_status_asset_identifier_request import (
    V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest,
    V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict,
)
from ..models.v2_domains_subscription_requests_accept_request import (
    V2DomainsSubscriptionRequestsAcceptRequest,
    V2DomainsSubscriptionRequestsAcceptRequestDict,
)
from ..models.v2_domains_subscription_requests_reject_request import (
    V2DomainsSubscriptionRequestsRejectRequest,
    V2DomainsSubscriptionRequestsRejectRequestDict,
)
from ..models.v2_domains_subscriptions_revoke_request import (
    V2DomainsSubscriptionsRevokeRequest,
    V2DomainsSubscriptionsRevokeRequestDict,
)
from ..models.v2_domains_types_search_request import V2DomainsTypesSearchRequest, V2DomainsTypesSearchRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def accept_predictions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        body: V2DomainsAssetsAcceptPredictionsRequest | V2DomainsAssetsAcceptPredictionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AcceptPredictionsOutput:
        """Accepts automatically generated business-friendly metadata for your Amazon DataZone assets.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            identifier: The identifier of the asset.
            revision: The revision that is to be made to the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.accept_predictions(
                domain_identifier, identifier, revision=revision, body=body, request_options=request_options
            ),
        )

    def accept_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsAcceptRequest | V2DomainsSubscriptionRequestsAcceptRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AcceptSubscriptionRequestOutput:
        """Accepts a subscription request to a specific asset.

        Args:
            domain_identifier: The Amazon DataZone domain where the specified subscription request is being accepted.
            identifier: The unique identifier of the subscription request that is to be accepted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.accept_subscription_request(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    def add_entity_owner(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAddOwnerRequest
            | V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds the owner of an entity (a domain unit).

        Args:
            domain_identifier: The ID of the domain in which you want to add the entity owner.
            entity_type: The type of an entity.
            entity_identifier: The ID of the entity to which you want to add an owner.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.add_entity_owner(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    def add_policy_grant(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest
            | V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddPolicyGrantOutput:
        """Adds a policy grant (an authorization policy) to a specified entity, including domain units, environment
        blueprint configurations, or environment profiles.

        Args:
            domain_identifier: The ID of the domain where you want to add a policy grant.
            entity_type: The type of entity (resource) to which the grant is added.
            entity_identifier: The ID of the entity (resource) to which you want to add a policy grant.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ServiceQuotaExceededException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.add_policy_grant(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    def associate_environment_role(
        self,
        domain_identifier: str,
        environment_identifier: str,
        environment_role_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates the environment role in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment role is associated.
            environment_identifier: The ID of the Amazon DataZone environment.
            environment_role_arn: The ARN of the environment role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.associate_environment_role(
                domain_identifier, environment_identifier, environment_role_arn, request_options=request_options
            ),
        )

    def associate_governed_terms(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeAssetOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest
            | V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates governed terms with an asset.

        Args:
            domain_identifier: The ID of the domain where governed terms are to be associated with an asset.
            entity_identifier: The ID of the asset with which you want to associate a governed term.
            entity_type: The type of the asset with which you want to associate a governed term.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.associate_governed_terms(
                domain_identifier, entity_identifier, entity_type, body=body, request_options=request_options
            ),
        )

    def batch_get_attributes_metadata(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAssetListingOrStr,
        entity_identifier: str,
        attribute_identifier: list[str],
        *,
        entity_revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetAttributesMetadataOutput:
        """Gets the attribute metadata.

        Args:
            domain_identifier: The domain ID where you want to get the attribute metadata.
            entity_type: The entity type for which you want to get attribute metadata.
            entity_identifier: The entity ID for which you want to get attribute metadata.
            attribute_identifier: The attribute identifier.
            entity_revision: The entity revision for which you want to get attribute metadata.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_attributes_metadata(
                domain_identifier,
                entity_type,
                entity_identifier,
                attribute_identifier,
                entity_revision=entity_revision,
                request_options=request_options,
            ),
        )

    def batch_put_attributes_metadata(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAssetListingOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest
            | V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchPutAttributesMetadataOutput:
        """Writes the attribute metadata.

        Args:
            domain_identifier: The domain ID where you want to write the attribute metadata.
            entity_type: The entity type for which you want to write the attribute metadata.
            entity_identifier: The entity ID for which you want to write the attribute metadata.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.batch_put_attributes_metadata(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    def cancel_metadata_generation_run(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels the metadata generation run. Prerequisites: The run must exist and be in a cancelable status (e.g.,
        SUBMITTED, IN_PROGRESS). Runs in SUCCEEDED status cannot be cancelled. User must have access to the run and
        cancel permissions.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the metadata generation run is to be
                cancelled.
            identifier: The ID of the metadata generation run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.cancel_metadata_generation_run(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def cancel_subscription(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CancelSubscriptionOutput:
        """Cancels the subscription to the specified asset.

        Args:
            domain_identifier: The unique identifier of the Amazon DataZone domain where the subscription request is
                being cancelled.
            identifier: The unique identifier of the subscription that is being cancelled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.cancel_subscription(domain_identifier, identifier, request_options=request_options)
        )

    def create_project_membership(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        body: V2DomainsProjectsCreateMembershipRequest | V2DomainsProjectsCreateMembershipRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates a project membership in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which project membership is created.
            project_identifier: The ID of the project for which this project membership was created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ValidationException ThrottlingException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_project_membership(
                domain_identifier, project_identifier, body=body, request_options=request_options
            ),
        )

    def delete_project_membership(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        body: V2DomainsProjectsDeleteMembershipRequest | V2DomainsProjectsDeleteMembershipRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes project membership in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where project membership is deleted.
            project_identifier: The ID of the Amazon DataZone project the membership to which is deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottlingException
                | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_project_membership(
                domain_identifier, project_identifier, body=body, request_options=request_options
            ),
        )

    def disassociate_environment_role(
        self,
        domain_identifier: str,
        environment_identifier: str,
        environment_role_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates the environment role in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which an environment role is disassociated.
            environment_identifier: The ID of the environment.
            environment_role_arn: The ARN of the environment role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_environment_role(
                domain_identifier, environment_identifier, environment_role_arn, request_options=request_options
            ),
        )

    def disassociate_governed_terms(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeAssetOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest
            | V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates restricted terms from an asset.

        Args:
            domain_identifier: The ID of the domain where you want to disassociate restricted terms from an asset.
            entity_identifier: The ID of an asset from which you want to disassociate restricted terms.
            entity_type: The type of the asset from which you want to disassociate restricted terms.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_governed_terms(
                domain_identifier, entity_identifier, entity_type, body=body, request_options=request_options
            ),
        )

    def get_data_source_run(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataSourceRunOutput:
        """Gets an Amazon DataZone data source run.

        Args:
            domain_identifier: The ID of the domain in which this data source run was performed.
            identifier: The ID of the data source run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_data_source_run(domain_identifier, identifier, request_options=request_options)
        )

    def get_environment_credentials(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEnvironmentCredentialsOutput:
        """Gets the credentials of an environment in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment and its credentials exist.
            environment_identifier: The ID of the environment whose credentials this operation gets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_environment_credentials(
                domain_identifier, environment_identifier, request_options=request_options
            ),
        )

    def get_iam_portal_login_url(
        self, domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIamPortalLoginUrlOutput:
        """Gets the data portal URL for the specified Amazon DataZone domain.

        Args:
            domain_identifier: the ID of the Amazon DataZone domain the data portal of which you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_iam_portal_login_url(domain_identifier, request_options=request_options)
        )

    def get_job_run(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetJobRunOutput:
        """The details of the job run.

        Args:
            domain_identifier: The ID of the domain.
            identifier: The ID of the job run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_job_run(domain_identifier, identifier, request_options=request_options)
        )

    def get_notebook_export(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetNotebookExportOutput:
        """Gets the details of a notebook export in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook export
                exists.
            identifier: The identifier of the notebook export.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_notebook_export(domain_identifier, identifier, request_options=request_options)
        )

    def list_accounts_in_account_pool(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccountsInAccountPoolOutput:
        """Lists the accounts in the specified account pool.

        Args:
            domain_identifier: The ID of the domain in which the accounts in the specified account pool are to be
                listed.
            identifier: The ID of the account pool whose accounts are to be listed.
            next_token: When the number of accounts is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of accounts, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListAccountsInAccountPool to list the next set of accounts.
            max_results: The maximum number of accounts to return in a single call to ListAccountsInAccountPool. When
                the number of accounts to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAccountsInAccountPool to list the next set
                of accounts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_accounts_in_account_pool(
                domain_identifier,
                identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_data_source_run_activities(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        status: StatusListDataSourceRunActivitiesOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSourceRunActivitiesOutput:
        """Lists data source run activities.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to list data source run activities.
            identifier: The identifier of the data source run.
            status: The status of the data source run.
            next_token: When the number of activities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of activities, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDataSourceRunActivities to list the next set of activities.
            max_results: The maximum number of activities to return in a single call to ListDataSourceRunActivities.
                When the number of activities to be listed is greater than the value of MaxResults, the response
                contains a NextToken value that you can use in a subsequent call to ListDataSourceRunActivities to list
                the next set of activities.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_source_run_activities(
                domain_identifier,
                identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_entity_owners(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEntityOwnersOutput:
        """Lists the entity (domain units) owners.

        Args:
            domain_identifier: The ID of the domain where you want to list entity owners.
            entity_type: The type of the entity that you want to list.
            entity_identifier: The ID of the entity that you want to list.
            max_results: The maximum number of entities to return in a single call to ListEntityOwners. When the number
                of entities to be listed is greater than the value of MaxResults, the response contains a NextToken
                value that you can use in a subsequent call to ListEntityOwners to list the next set of entities.
            next_token: When the number of entities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of entities, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListEntityOwners to list the next set of entities.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_entity_owners(
                domain_identifier,
                entity_type,
                entity_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_lineage_node_history(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        direction: DirectionOrStr | None = None,
        timestamp_gte: str | None = None,
        timestamp_lte: str | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLineageNodeHistoryOutput:
        """Lists the history of the specified data lineage node.

        Args:
            domain_identifier: The ID of the domain where you want to list the history of the specified data lineage
                node.
            identifier: The ID of the data lineage node whose history you want to list.
            max_results: The maximum number of history items to return in a single call to ListLineageNodeHistory. When
                the number of memberships to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListLineageNodeHistory to list the next set of
                items.
            next_token: When the number of history items is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of items, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListLineageNodeHistory to list the next set of items.
            direction: The direction of the data lineage node refers to the lineage node having neighbors in that
                direction. For example, if direction is UPSTREAM, the ListLineageNodeHistory API responds with
                historical versions with upstream neighbors only.
            timestamp_gte: Specifies whether the action is to return data lineage node history from the time after the
                event timestamp.
            timestamp_lte: Specifies whether the action is to return data lineage node history from the time prior of
                the event timestamp.
            sort_order: The order by which you want data lineage node history to be sorted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_lineage_node_history(
                domain_identifier,
                identifier,
                max_results=max_results,
                next_token=next_token,
                direction=direction,
                timestamp_gte=timestamp_gte,
                timestamp_lte=timestamp_lte,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def list_notifications(
        self,
        domain_identifier: str,
        type_: TypeListNotificationsOrStr,
        *,
        after_timestamp: str | None = None,
        before_timestamp: str | None = None,
        subjects: list[str] | None = None,
        task_status: TaskStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNotificationsOutput:
        """Lists all Amazon DataZone notifications.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            type_: The type of notifications.
            after_timestamp: The time after which you want to list notifications.
            before_timestamp: The time before which you want to list notifications.
            subjects: The subjects of notifications.
            task_status: The task status of notifications.
            max_results: The maximum number of notifications to return in a single call to ListNotifications. When the
                number of notifications to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListNotifications to list the next set of
                notifications.
            next_token: When the number of notifications is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of notifications, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListNotifications to list the next set of notifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ValidationException ThrottlingException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_notifications(
                domain_identifier,
                type_,
                after_timestamp=after_timestamp,
                before_timestamp=before_timestamp,
                subjects=subjects,
                task_status=task_status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_policy_grants(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        policy_type: PolicyTypeListPolicyGrantsOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyGrantsOutput:
        """Lists policy grants.

        Args:
            domain_identifier: The ID of the domain where you want to list policy grants.
            entity_type: The type of entity for which you want to list policy grants.
            entity_identifier: The ID of the entity for which you want to list policy grants.
            policy_type: The type of policy that you want to list.
            max_results: The maximum number of grants to return in a single call to ListPolicyGrants. When the number of
                grants to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListPolicyGrants to list the next set of grants.
            next_token: When the number of grants is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of grants, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListPolicyGrants to list the next set of grants.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_policy_grants(
                domain_identifier,
                entity_type,
                entity_identifier,
                policy_type,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_project_memberships(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProjectMembershipsOutput:
        """Lists all members of the specified project.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to list project
                memberships.
            project_identifier: The identifier of the project whose memberships you want to list.
            sort_by: The method by which you want to sort the project memberships.
            sort_order: The sort order of the project memberships.
            next_token: When the number of memberships is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of memberships, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListProjectMemberships to list the next set of memberships.
            max_results: The maximum number of memberships to return in a single call to ListProjectMemberships. When
                the number of memberships to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListProjectMemberships to list the next set of
                memberships.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_project_memberships(
                domain_identifier,
                project_identifier,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_rules(
        self,
        domain_identifier: str,
        target_type: TargetTypeListRulesOrStr,
        target_identifier: str,
        *,
        rule_type: RuleTypeListRulesOrStr | None = None,
        rule_action: RuleActionOrStr | None = None,
        project_ids: list[str] | None = None,
        asset_types: list[str] | None = None,
        data_product: bool | None = None,
        include_cascaded: bool | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRulesOutput:
        """Lists existing rules. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements
        across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects)
        within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold
        governance standards in data management processes. For instance, a metadata enforcement rule can specify the
        required information for creating a subscription request or publishing a data asset to the catalog, ensuring
        alignment with organizational standards.

        Args:
            domain_identifier: The ID of the domain in which the rules are to be listed.
            target_type: The target type of the rule.
            target_identifier: The target ID of the rule.
            rule_type: The type of the rule.
            rule_action: The action of the rule.
            project_ids: The IDs of projects in which rules are to be listed.
            asset_types: The asset types of the rule.
            data_product: The data product of the rule.
            include_cascaded: Specifies whether to include cascading rules in the results.
            max_results: The maximum number of rules to return in a single call to ListRules. When the number of rules
                to be listed is greater than the value of MaxResults, the response contains a NextToken value that you
                can use in a subsequent call to ListRules to list the next set of rules.
            next_token: When the number of rules is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of rules, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListRules to list the next set of rules.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_rules(
                domain_identifier,
                target_type,
                target_identifier,
                rule_type=rule_type,
                rule_action=rule_action,
                project_ids=project_ids,
                asset_types=asset_types,
                data_product=data_product,
                include_cascaded=include_cascaded,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def query_graph(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: V2DomainsGraphQueryRequest | V2DomainsGraphQueryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> QueryGraphOutput:
        """Queries entities in the graph store.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of entities to return in a single call to QueryGraph. When the number of
                entities to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to QueryGraph to list the next set of entities.
            next_token: When the number of entities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of entities, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to QueryGraph to list the next set of entities.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.query_graph(
                domain_identifier,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def reject_predictions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        body: V2DomainsAssetsRejectPredictionsRequest | V2DomainsAssetsRejectPredictionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RejectPredictionsOutput:
        """Rejects automatically generated business-friendly metadata for your Amazon DataZone assets.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            identifier: The identifier of the prediction.
            revision: The revision that is to be made to the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.reject_predictions(
                domain_identifier, identifier, revision=revision, body=body, request_options=request_options
            ),
        )

    def reject_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsRejectRequest | V2DomainsSubscriptionRequestsRejectRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RejectSubscriptionRequestOutput:
        """Rejects the specified subscription request.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the subscription request was
                rejected.
            identifier: The identifier of the subscription request that was rejected.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.reject_subscription_request(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    def remove_entity_owner(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest
            | V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes an owner from an entity.

        Args:
            domain_identifier: The ID of the domain where you want to remove an owner from an entity.
            entity_type: The type of the entity from which you want to remove an owner.
            entity_identifier: The ID of the entity from which you want to remove an owner.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.remove_entity_owner(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    def remove_policy_grant(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest
            | V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes a policy grant.

        Args:
            domain_identifier: The ID of the domain where you want to remove a policy grant.
            entity_type: The type of the entity from which you want to remove a policy grant.
            entity_identifier: The ID of the entity from which you want to remove a policy grant.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.remove_policy_grant(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    def revoke_subscription(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionsRevokeRequest | V2DomainsSubscriptionsRevokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RevokeSubscriptionOutput:
        """Revokes a specified subscription in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain where you want to revoke a subscription.
            identifier: The identifier of the revoked subscription.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.revoke_subscription(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    def search(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchRequest | V2DomainsSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchOutput:
        """Searches for assets in Amazon DataZone. Search in Amazon DataZone is a powerful capability that enables users
        to discover and explore data assets, glossary terms, and data products across their organization. It provides
        both basic and advanced search functionality, allowing users to find resources based on names, descriptions,
        metadata, and other attributes. Search can be scoped to specific types of resources (like assets, glossary
        terms, or data products) and can be filtered using various criteria such as creation date, owner, or status. The
        search functionality is essential for making the wealth of data resources in an organization discoverable and
        usable, helping users find the right data for their needs quickly and efficiently. Many search commands in
        Amazon DataZone are paginated, including search and search-types. When the result set is large, Amazon DataZone
        returns a nextToken in the response. This token can be used to retrieve the next page of results. Prerequisites:
        The --domain-identifier must refer to an existing Amazon DataZone domain. --search-scope must be one of: ASSET,
        GLOSSARY_TERM, DATA_PRODUCT, or GLOSSARY. The user must have search permissions in the specified

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.search(domain_identifier, body=body, request_options=request_options))

    def search_group_profiles(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchGroupProfilesRequest | V2DomainsSearchGroupProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchGroupProfilesOutput:
        """Searches group profiles in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to search group profiles.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ValidationException ThrottlingException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.search_group_profiles(domain_identifier, body=body, request_options=request_options)
        )

    def search_types(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsTypesSearchRequest | V2DomainsTypesSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchTypesOutput:
        """Searches for types in Amazon DataZone. Prerequisites: The --domain-identifier must refer to an existing
        Amazon DataZone domain. --search-scope must be one of the valid values including: ASSET_TYPE,
        GLOSSARY_TERM_TYPE, DATA_PRODUCT_TYPE. The --managed flag must be present without a value. The user must have
        permissions for form or asset types in the domain. If using --filters, ensure that the JSON is valid. Filters
        contain correct structure (attribute, value, operator).

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to invoke the SearchTypes action.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.search_types(domain_identifier, body=body, request_options=request_options)
        )

    def search_user_profiles(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchUserProfilesRequest | V2DomainsSearchUserProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchUserProfilesOutput:
        """Searches user profiles in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to search user profiles.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ValidationException ThrottlingException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.search_user_profiles(domain_identifier, body=body, request_options=request_options)
        )

    def start_notebook_export(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookExportsRequest | V2DomainsNotebookExportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNotebookExportOutput:
        """Starts a notebook export in Amazon SageMaker Unified Studio. This operation exports a notebook to a specified
        file format and stores the output in Amazon Simple Storage Service.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to export the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_notebook_export(domain_identifier, body=body, request_options=request_options)
        )

    def start_notebook_import(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookImportsRequest | V2DomainsNotebookImportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNotebookImportOutput:
        """Starts a notebook import in Amazon SageMaker Unified Studio. This operation imports a notebook from an Amazon
        Simple Storage Service location into a project.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to import the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_notebook_import(domain_identifier, body=body, request_options=request_options)
        )

    def start_notebook_sync(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookSyncsRequest | V2DomainsNotebookSyncsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNotebookSyncOutput:
        """Starts a notebook sync in Amazon SageMaker Unified Studio. This operation syncs a notebook from a Git
        repository into a project.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to sync the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_notebook_sync(domain_identifier, body=body, request_options=request_options)
        )

    def stop_notebook_run(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsNotebookRunsStopRequest | V2DomainsNotebookRunsStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopNotebookRunOutput:
        """Stops a running notebook run in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is
                stopped.
            identifier: The identifier of the notebook run to stop.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.stop_notebook_run(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    def update_root_domain_unit_owner(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsRootDomainUnitOwnerRequest | V2DomainsRootDomainUnitOwnerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the owner of the root domain unit.

        Args:
            domain_identifier: The ID of the domain where the root domain unit owner is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_root_domain_unit_owner(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    def update_subscription_grant_status(
        self,
        domain_identifier: str,
        identifier: str,
        asset_identifier: str,
        *,
        body: (
            V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest
            | V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSubscriptionGrantStatusOutput:
        """Updates the status of the specified subscription grant status in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription grant status is to
                be updated.
            identifier: The identifier of the subscription grant the status of which is to be updated.
            asset_identifier: The identifier of the asset the subscription grant status of which is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_subscription_grant_status(
                domain_identifier, identifier, asset_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def accept_predictions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        body: V2DomainsAssetsAcceptPredictionsRequest | V2DomainsAssetsAcceptPredictionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AcceptPredictionsOutput:
        """Accepts automatically generated business-friendly metadata for your Amazon DataZone assets.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            identifier: The identifier of the asset.
            revision: The revision that is to be made to the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.accept_predictions(
                domain_identifier, identifier, revision=revision, body=body, request_options=request_options
            ),
        )

    async def accept_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsAcceptRequest | V2DomainsSubscriptionRequestsAcceptRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AcceptSubscriptionRequestOutput:
        """Accepts a subscription request to a specific asset.

        Args:
            domain_identifier: The Amazon DataZone domain where the specified subscription request is being accepted.
            identifier: The unique identifier of the subscription request that is to be accepted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.accept_subscription_request(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    async def add_entity_owner(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAddOwnerRequest
            | V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds the owner of an entity (a domain unit).

        Args:
            domain_identifier: The ID of the domain in which you want to add the entity owner.
            entity_type: The type of an entity.
            entity_identifier: The ID of the entity to which you want to add an owner.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.add_entity_owner(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    async def add_policy_grant(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest
            | V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddPolicyGrantOutput:
        """Adds a policy grant (an authorization policy) to a specified entity, including domain units, environment
        blueprint configurations, or environment profiles.

        Args:
            domain_identifier: The ID of the domain where you want to add a policy grant.
            entity_type: The type of entity (resource) to which the grant is added.
            entity_identifier: The ID of the entity (resource) to which you want to add a policy grant.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ServiceQuotaExceededException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.add_policy_grant(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    async def associate_environment_role(
        self,
        domain_identifier: str,
        environment_identifier: str,
        environment_role_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates the environment role in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment role is associated.
            environment_identifier: The ID of the Amazon DataZone environment.
            environment_role_arn: The ARN of the environment role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.associate_environment_role(
                domain_identifier, environment_identifier, environment_role_arn, request_options=request_options
            ),
        )

    async def associate_governed_terms(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeAssetOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest
            | V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates governed terms with an asset.

        Args:
            domain_identifier: The ID of the domain where governed terms are to be associated with an asset.
            entity_identifier: The ID of the asset with which you want to associate a governed term.
            entity_type: The type of the asset with which you want to associate a governed term.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.associate_governed_terms(
                domain_identifier, entity_identifier, entity_type, body=body, request_options=request_options
            ),
        )

    async def batch_get_attributes_metadata(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAssetListingOrStr,
        entity_identifier: str,
        attribute_identifier: list[str],
        *,
        entity_revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetAttributesMetadataOutput:
        """Gets the attribute metadata.

        Args:
            domain_identifier: The domain ID where you want to get the attribute metadata.
            entity_type: The entity type for which you want to get attribute metadata.
            entity_identifier: The entity ID for which you want to get attribute metadata.
            attribute_identifier: The attribute identifier.
            entity_revision: The entity revision for which you want to get attribute metadata.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_attributes_metadata(
                domain_identifier,
                entity_type,
                entity_identifier,
                attribute_identifier,
                entity_revision=entity_revision,
                request_options=request_options,
            ),
        )

    async def batch_put_attributes_metadata(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAssetListingOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest
            | V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchPutAttributesMetadataOutput:
        """Writes the attribute metadata.

        Args:
            domain_identifier: The domain ID where you want to write the attribute metadata.
            entity_type: The entity type for which you want to write the attribute metadata.
            entity_identifier: The entity ID for which you want to write the attribute metadata.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.batch_put_attributes_metadata(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    async def cancel_metadata_generation_run(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels the metadata generation run. Prerequisites: The run must exist and be in a cancelable status (e.g.,
        SUBMITTED, IN_PROGRESS). Runs in SUCCEEDED status cannot be cancelled. User must have access to the run and
        cancel permissions.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the metadata generation run is to be
                cancelled.
            identifier: The ID of the metadata generation run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_metadata_generation_run(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def cancel_subscription(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CancelSubscriptionOutput:
        """Cancels the subscription to the specified asset.

        Args:
            domain_identifier: The unique identifier of the Amazon DataZone domain where the subscription request is
                being cancelled.
            identifier: The unique identifier of the subscription that is being cancelled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_subscription(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def create_project_membership(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        body: V2DomainsProjectsCreateMembershipRequest | V2DomainsProjectsCreateMembershipRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates a project membership in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which project membership is created.
            project_identifier: The ID of the project for which this project membership was created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ValidationException ThrottlingException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_project_membership(
                domain_identifier, project_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_project_membership(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        body: V2DomainsProjectsDeleteMembershipRequest | V2DomainsProjectsDeleteMembershipRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes project membership in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where project membership is deleted.
            project_identifier: The ID of the Amazon DataZone project the membership to which is deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottlingException
                | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_project_membership(
                domain_identifier, project_identifier, body=body, request_options=request_options
            ),
        )

    async def disassociate_environment_role(
        self,
        domain_identifier: str,
        environment_identifier: str,
        environment_role_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates the environment role in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which an environment role is disassociated.
            environment_identifier: The ID of the environment.
            environment_role_arn: The ARN of the environment role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_environment_role(
                domain_identifier, environment_identifier, environment_role_arn, request_options=request_options
            ),
        )

    async def disassociate_governed_terms(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeAssetOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest
            | V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates restricted terms from an asset.

        Args:
            domain_identifier: The ID of the domain where you want to disassociate restricted terms from an asset.
            entity_identifier: The ID of an asset from which you want to disassociate restricted terms.
            entity_type: The type of the asset from which you want to disassociate restricted terms.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_governed_terms(
                domain_identifier, entity_identifier, entity_type, body=body, request_options=request_options
            ),
        )

    async def get_data_source_run(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataSourceRunOutput:
        """Gets an Amazon DataZone data source run.

        Args:
            domain_identifier: The ID of the domain in which this data source run was performed.
            identifier: The ID of the data source run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_source_run(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_environment_credentials(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEnvironmentCredentialsOutput:
        """Gets the credentials of an environment in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment and its credentials exist.
            environment_identifier: The ID of the environment whose credentials this operation gets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_environment_credentials(
                domain_identifier, environment_identifier, request_options=request_options
            ),
        )

    async def get_iam_portal_login_url(
        self, domain_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIamPortalLoginUrlOutput:
        """Gets the data portal URL for the specified Amazon DataZone domain.

        Args:
            domain_identifier: the ID of the Amazon DataZone domain the data portal of which you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_iam_portal_login_url(domain_identifier, request_options=request_options)
        )

    async def get_job_run(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetJobRunOutput:
        """The details of the job run.

        Args:
            domain_identifier: The ID of the domain.
            identifier: The ID of the job run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_job_run(domain_identifier, identifier, request_options=request_options)
        )

    async def get_notebook_export(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetNotebookExportOutput:
        """Gets the details of a notebook export in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook export
                exists.
            identifier: The identifier of the notebook export.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_notebook_export(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_accounts_in_account_pool(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccountsInAccountPoolOutput:
        """Lists the accounts in the specified account pool.

        Args:
            domain_identifier: The ID of the domain in which the accounts in the specified account pool are to be
                listed.
            identifier: The ID of the account pool whose accounts are to be listed.
            next_token: When the number of accounts is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of accounts, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListAccountsInAccountPool to list the next set of accounts.
            max_results: The maximum number of accounts to return in a single call to ListAccountsInAccountPool. When
                the number of accounts to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAccountsInAccountPool to list the next set
                of accounts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_accounts_in_account_pool(
                domain_identifier,
                identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_data_source_run_activities(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        status: StatusListDataSourceRunActivitiesOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSourceRunActivitiesOutput:
        """Lists data source run activities.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to list data source run activities.
            identifier: The identifier of the data source run.
            status: The status of the data source run.
            next_token: When the number of activities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of activities, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDataSourceRunActivities to list the next set of activities.
            max_results: The maximum number of activities to return in a single call to ListDataSourceRunActivities.
                When the number of activities to be listed is greater than the value of MaxResults, the response
                contains a NextToken value that you can use in a subsequent call to ListDataSourceRunActivities to list
                the next set of activities.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_source_run_activities(
                domain_identifier,
                identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_entity_owners(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEntityOwnersOutput:
        """Lists the entity (domain units) owners.

        Args:
            domain_identifier: The ID of the domain where you want to list entity owners.
            entity_type: The type of the entity that you want to list.
            entity_identifier: The ID of the entity that you want to list.
            max_results: The maximum number of entities to return in a single call to ListEntityOwners. When the number
                of entities to be listed is greater than the value of MaxResults, the response contains a NextToken
                value that you can use in a subsequent call to ListEntityOwners to list the next set of entities.
            next_token: When the number of entities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of entities, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListEntityOwners to list the next set of entities.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_entity_owners(
                domain_identifier,
                entity_type,
                entity_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_lineage_node_history(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        direction: DirectionOrStr | None = None,
        timestamp_gte: str | None = None,
        timestamp_lte: str | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLineageNodeHistoryOutput:
        """Lists the history of the specified data lineage node.

        Args:
            domain_identifier: The ID of the domain where you want to list the history of the specified data lineage
                node.
            identifier: The ID of the data lineage node whose history you want to list.
            max_results: The maximum number of history items to return in a single call to ListLineageNodeHistory. When
                the number of memberships to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListLineageNodeHistory to list the next set of
                items.
            next_token: When the number of history items is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of items, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListLineageNodeHistory to list the next set of items.
            direction: The direction of the data lineage node refers to the lineage node having neighbors in that
                direction. For example, if direction is UPSTREAM, the ListLineageNodeHistory API responds with
                historical versions with upstream neighbors only.
            timestamp_gte: Specifies whether the action is to return data lineage node history from the time after the
                event timestamp.
            timestamp_lte: Specifies whether the action is to return data lineage node history from the time prior of
                the event timestamp.
            sort_order: The order by which you want data lineage node history to be sorted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_lineage_node_history(
                domain_identifier,
                identifier,
                max_results=max_results,
                next_token=next_token,
                direction=direction,
                timestamp_gte=timestamp_gte,
                timestamp_lte=timestamp_lte,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def list_notifications(
        self,
        domain_identifier: str,
        type_: TypeListNotificationsOrStr,
        *,
        after_timestamp: str | None = None,
        before_timestamp: str | None = None,
        subjects: list[str] | None = None,
        task_status: TaskStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNotificationsOutput:
        """Lists all Amazon DataZone notifications.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            type_: The type of notifications.
            after_timestamp: The time after which you want to list notifications.
            before_timestamp: The time before which you want to list notifications.
            subjects: The subjects of notifications.
            task_status: The task status of notifications.
            max_results: The maximum number of notifications to return in a single call to ListNotifications. When the
                number of notifications to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListNotifications to list the next set of
                notifications.
            next_token: When the number of notifications is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of notifications, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListNotifications to list the next set of notifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ValidationException ThrottlingException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_notifications(
                domain_identifier,
                type_,
                after_timestamp=after_timestamp,
                before_timestamp=before_timestamp,
                subjects=subjects,
                task_status=task_status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_policy_grants(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        policy_type: PolicyTypeListPolicyGrantsOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyGrantsOutput:
        """Lists policy grants.

        Args:
            domain_identifier: The ID of the domain where you want to list policy grants.
            entity_type: The type of entity for which you want to list policy grants.
            entity_identifier: The ID of the entity for which you want to list policy grants.
            policy_type: The type of policy that you want to list.
            max_results: The maximum number of grants to return in a single call to ListPolicyGrants. When the number of
                grants to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListPolicyGrants to list the next set of grants.
            next_token: When the number of grants is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of grants, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListPolicyGrants to list the next set of grants.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_policy_grants(
                domain_identifier,
                entity_type,
                entity_identifier,
                policy_type,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_project_memberships(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProjectMembershipsOutput:
        """Lists all members of the specified project.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to list project
                memberships.
            project_identifier: The identifier of the project whose memberships you want to list.
            sort_by: The method by which you want to sort the project memberships.
            sort_order: The sort order of the project memberships.
            next_token: When the number of memberships is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of memberships, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListProjectMemberships to list the next set of memberships.
            max_results: The maximum number of memberships to return in a single call to ListProjectMemberships. When
                the number of memberships to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListProjectMemberships to list the next set of
                memberships.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_project_memberships(
                domain_identifier,
                project_identifier,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_rules(
        self,
        domain_identifier: str,
        target_type: TargetTypeListRulesOrStr,
        target_identifier: str,
        *,
        rule_type: RuleTypeListRulesOrStr | None = None,
        rule_action: RuleActionOrStr | None = None,
        project_ids: list[str] | None = None,
        asset_types: list[str] | None = None,
        data_product: bool | None = None,
        include_cascaded: bool | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRulesOutput:
        """Lists existing rules. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements
        across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects)
        within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold
        governance standards in data management processes. For instance, a metadata enforcement rule can specify the
        required information for creating a subscription request or publishing a data asset to the catalog, ensuring
        alignment with organizational standards.

        Args:
            domain_identifier: The ID of the domain in which the rules are to be listed.
            target_type: The target type of the rule.
            target_identifier: The target ID of the rule.
            rule_type: The type of the rule.
            rule_action: The action of the rule.
            project_ids: The IDs of projects in which rules are to be listed.
            asset_types: The asset types of the rule.
            data_product: The data product of the rule.
            include_cascaded: Specifies whether to include cascading rules in the results.
            max_results: The maximum number of rules to return in a single call to ListRules. When the number of rules
                to be listed is greater than the value of MaxResults, the response contains a NextToken value that you
                can use in a subsequent call to ListRules to list the next set of rules.
            next_token: When the number of rules is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of rules, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListRules to list the next set of rules.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_rules(
                domain_identifier,
                target_type,
                target_identifier,
                rule_type=rule_type,
                rule_action=rule_action,
                project_ids=project_ids,
                asset_types=asset_types,
                data_product=data_product,
                include_cascaded=include_cascaded,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def query_graph(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: V2DomainsGraphQueryRequest | V2DomainsGraphQueryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> QueryGraphOutput:
        """Queries entities in the graph store.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of entities to return in a single call to QueryGraph. When the number of
                entities to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to QueryGraph to list the next set of entities.
            next_token: When the number of entities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of entities, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to QueryGraph to list the next set of entities.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.query_graph(
                domain_identifier,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def reject_predictions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        body: V2DomainsAssetsRejectPredictionsRequest | V2DomainsAssetsRejectPredictionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RejectPredictionsOutput:
        """Rejects automatically generated business-friendly metadata for your Amazon DataZone assets.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            identifier: The identifier of the prediction.
            revision: The revision that is to be made to the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.reject_predictions(
                domain_identifier, identifier, revision=revision, body=body, request_options=request_options
            ),
        )

    async def reject_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsRejectRequest | V2DomainsSubscriptionRequestsRejectRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RejectSubscriptionRequestOutput:
        """Rejects the specified subscription request.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the subscription request was
                rejected.
            identifier: The identifier of the subscription request that was rejected.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.reject_subscription_request(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    async def remove_entity_owner(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest
            | V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes an owner from an entity.

        Args:
            domain_identifier: The ID of the domain where you want to remove an owner from an entity.
            entity_type: The type of the entity from which you want to remove an owner.
            entity_identifier: The ID of the entity from which you want to remove an owner.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_entity_owner(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    async def remove_policy_grant(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest
            | V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes a policy grant.

        Args:
            domain_identifier: The ID of the domain where you want to remove a policy grant.
            entity_type: The type of the entity from which you want to remove a policy grant.
            entity_identifier: The ID of the entity from which you want to remove a policy grant.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.remove_policy_grant(
                domain_identifier, entity_type, entity_identifier, body=body, request_options=request_options
            ),
        )

    async def revoke_subscription(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionsRevokeRequest | V2DomainsSubscriptionsRevokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RevokeSubscriptionOutput:
        """Revokes a specified subscription in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain where you want to revoke a subscription.
            identifier: The identifier of the revoked subscription.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.revoke_subscription(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    async def search(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchRequest | V2DomainsSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchOutput:
        """Searches for assets in Amazon DataZone. Search in Amazon DataZone is a powerful capability that enables users
        to discover and explore data assets, glossary terms, and data products across their organization. It provides
        both basic and advanced search functionality, allowing users to find resources based on names, descriptions,
        metadata, and other attributes. Search can be scoped to specific types of resources (like assets, glossary
        terms, or data products) and can be filtered using various criteria such as creation date, owner, or status. The
        search functionality is essential for making the wealth of data resources in an organization discoverable and
        usable, helping users find the right data for their needs quickly and efficiently. Many search commands in
        Amazon DataZone are paginated, including search and search-types. When the result set is large, Amazon DataZone
        returns a nextToken in the response. This token can be used to retrieve the next page of results. Prerequisites:
        The --domain-identifier must refer to an existing Amazon DataZone domain. --search-scope must be one of: ASSET,
        GLOSSARY_TERM, DATA_PRODUCT, or GLOSSARY. The user must have search permissions in the specified

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.search(domain_identifier, body=body, request_options=request_options)
        )

    async def search_group_profiles(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchGroupProfilesRequest | V2DomainsSearchGroupProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchGroupProfilesOutput:
        """Searches group profiles in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to search group profiles.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ValidationException ThrottlingException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.search_group_profiles(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def search_types(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsTypesSearchRequest | V2DomainsTypesSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchTypesOutput:
        """Searches for types in Amazon DataZone. Prerequisites: The --domain-identifier must refer to an existing
        Amazon DataZone domain. --search-scope must be one of the valid values including: ASSET_TYPE,
        GLOSSARY_TERM_TYPE, DATA_PRODUCT_TYPE. The --managed flag must be present without a value. The user must have
        permissions for form or asset types in the domain. If using --filters, ensure that the JSON is valid. Filters
        contain correct structure (attribute, value, operator).

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to invoke the SearchTypes action.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.search_types(domain_identifier, body=body, request_options=request_options)
        )

    async def search_user_profiles(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchUserProfilesRequest | V2DomainsSearchUserProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchUserProfilesOutput:
        """Searches user profiles in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to search user profiles.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ResourceNotFoundException
                ValidationException ThrottlingException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.search_user_profiles(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def start_notebook_export(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookExportsRequest | V2DomainsNotebookExportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNotebookExportOutput:
        """Starts a notebook export in Amazon SageMaker Unified Studio. This operation exports a notebook to a specified
        file format and stores the output in Amazon Simple Storage Service.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to export the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_notebook_export(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def start_notebook_import(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookImportsRequest | V2DomainsNotebookImportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNotebookImportOutput:
        """Starts a notebook import in Amazon SageMaker Unified Studio. This operation imports a notebook from an Amazon
        Simple Storage Service location into a project.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to import the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_notebook_import(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def start_notebook_sync(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookSyncsRequest | V2DomainsNotebookSyncsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNotebookSyncOutput:
        """Starts a notebook sync in Amazon SageMaker Unified Studio. This operation syncs a notebook from a Git
        repository into a project.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to sync the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException; ThrottlingException
                ValidationException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_notebook_sync(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def stop_notebook_run(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsNotebookRunsStopRequest | V2DomainsNotebookRunsStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopNotebookRunOutput:
        """Stops a running notebook run in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is
                stopped.
            identifier: The identifier of the notebook run to stop.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.stop_notebook_run(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    async def update_root_domain_unit_owner(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsRootDomainUnitOwnerRequest | V2DomainsRootDomainUnitOwnerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the owner of the root domain unit.

        Args:
            domain_identifier: The ID of the domain where the root domain unit owner is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_root_domain_unit_owner(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def update_subscription_grant_status(
        self,
        domain_identifier: str,
        identifier: str,
        asset_identifier: str,
        *,
        body: (
            V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest
            | V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSubscriptionGrantStatusOutput:
        """Updates the status of the specified subscription grant status in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription grant status is to
                be updated.
            identifier: The identifier of the subscription grant the status of which is to be updated.
            asset_identifier: The identifier of the asset the subscription grant status of which is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException | AccessDeniedException
                | ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_subscription_grant_status(
                domain_identifier, identifier, asset_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_predictions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        body: V2DomainsAssetsAcceptPredictionsRequest | V2DomainsAssetsAcceptPredictionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AcceptPredictionsOutput, AcceptPredictionsErrorBody]:
        """Accepts automatically generated business-friendly metadata for your Amazon DataZone assets.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            identifier: The identifier of the asset.
            revision: The revision that is to be made to the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}/accept-predictions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsAssetsAcceptPredictionsRequest | V2DomainsAssetsAcceptPredictionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AcceptPredictionsOutput],
            error_mapper=accept_predictions_error_mapper,
            request_options=request_options,
        )

    def accept_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsAcceptRequest | V2DomainsSubscriptionRequestsAcceptRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AcceptSubscriptionRequestOutput, AcceptSubscriptionRequestErrorBody]:
        """Accepts a subscription request to a specific asset.

        Args:
            domain_identifier: The Amazon DataZone domain where the specified subscription request is being accepted.
            identifier: The unique identifier of the subscription request that is to be accepted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/subscription-requests/{identifier}/accept"
            ),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsSubscriptionRequestsAcceptRequest | V2DomainsSubscriptionRequestsAcceptRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AcceptSubscriptionRequestOutput],
            error_mapper=accept_subscription_request_error_mapper,
            request_options=request_options,
        )

    def add_entity_owner(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAddOwnerRequest
            | V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddEntityOwnerErrorBody]:
        """Adds the owner of an entity (a domain unit).

        Args:
            domain_identifier: The ID of the domain in which you want to add the entity owner.
            entity_type: The type of an entity.
            entity_identifier: The ID of the entity to which you want to add an owner.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/addOwner"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAmazonDataZoneOperationsApiOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierAddOwnerRequest
                    | V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=add_entity_owner_error_mapper,
            request_options=request_options,
        )

    def add_policy_grant(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest
            | V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddPolicyGrantOutput, AddPolicyGrantErrorBody]:
        """Adds a policy grant (an authorization policy) to a specified entity, including domain units, environment
        blueprint configurations, or environment profiles.

        Args:
            domain_identifier: The ID of the domain where you want to add a policy grant.
            entity_type: The type of entity (resource) to which the grant is added.
            entity_identifier: The ID of the entity (resource) to which you want to add a policy grant.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/addGrant"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeEnvironmentblueprintconfigurationOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest
                    | V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AddPolicyGrantOutput],
            error_mapper=add_policy_grant_error_mapper,
            request_options=request_options,
        )

    def associate_environment_role(
        self,
        domain_identifier: str,
        environment_identifier: str,
        environment_role_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateEnvironmentRoleErrorBody]:
        """Associates the environment role in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment role is associated.
            environment_identifier: The ID of the Amazon DataZone environment.
            environment_role_arn: The ARN of the environment role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/roles/{environmentRoleArn}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("environmentRoleArn", environment_role_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_environment_role_error_mapper,
            request_options=request_options,
        )

    def associate_governed_terms(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeAssetOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest
            | V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateGovernedTermsErrorBody]:
        """Associates governed terms with an asset.

        Args:
            domain_identifier: The ID of the domain where governed terms are to be associated with an asset.
            entity_identifier: The ID of the asset with which you want to associate a governed term.
            entity_type: The type of the asset with which you want to associate a governed term.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/associate-governed-terms"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeAssetOrStr]("entityType", entity_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest
                    | V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_governed_terms_error_mapper,
            request_options=request_options,
        )

    def batch_get_attributes_metadata(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAssetListingOrStr,
        entity_identifier: str,
        attribute_identifier: list[str],
        *,
        entity_revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetAttributesMetadataOutput, BatchGetAttributesMetadataErrorBody]:
        """Gets the attribute metadata.

        Args:
            domain_identifier: The domain ID where you want to get the attribute metadata.
            entity_type: The entity type for which you want to get attribute metadata.
            entity_identifier: The entity ID for which you want to get attribute metadata.
            attribute_identifier: The attribute identifier.
            entity_revision: The entity revision for which you want to get attribute metadata.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/attributes-metadata"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAssetListingOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            query_params=[
                param[list[str]]("attributeIdentifier", attribute_identifier),
                param[str | None]("entityRevision", entity_revision),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetAttributesMetadataOutput],
            error_mapper=batch_get_attributes_metadata_error_mapper,
            request_options=request_options,
        )

    def batch_put_attributes_metadata(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAssetListingOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest
            | V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutAttributesMetadataOutput, BatchPutAttributesMetadataErrorBody]:
        """Writes the attribute metadata.

        Args:
            domain_identifier: The domain ID where you want to write the attribute metadata.
            entity_type: The entity type for which you want to write the attribute metadata.
            entity_identifier: The entity ID for which you want to write the attribute metadata.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/attributes-metadata"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAssetListingOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest
                    | V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchPutAttributesMetadataOutput],
            error_mapper=batch_put_attributes_metadata_error_mapper,
            request_options=request_options,
        )

    def cancel_metadata_generation_run(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelMetadataGenerationRunErrorBody]:
        """Cancels the metadata generation run. Prerequisites: The run must exist and be in a cancelable status (e.g.,
        SUBMITTED, IN_PROGRESS). Runs in SUCCEEDED status cannot be cancelled. User must have access to the run and
        cancel permissions.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the metadata generation run is to be
                cancelled.
            identifier: The ID of the metadata generation run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/metadata-generation-runs/{identifier}/cancel"
            ),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_metadata_generation_run_error_mapper,
            request_options=request_options,
        )

    def cancel_subscription(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CancelSubscriptionOutput, CancelSubscriptionErrorBody]:
        """Cancels the subscription to the specified asset.

        Args:
            domain_identifier: The unique identifier of the Amazon DataZone domain where the subscription request is
                being cancelled.
            identifier: The unique identifier of the subscription that is being cancelled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscriptions/{identifier}/cancel"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelSubscriptionOutput],
            error_mapper=cancel_subscription_error_mapper,
            request_options=request_options,
        )

    def create_project_membership(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        body: V2DomainsProjectsCreateMembershipRequest | V2DomainsProjectsCreateMembershipRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateProjectMembershipErrorBody]:
        """Creates a project membership in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which project membership is created.
            project_identifier: The ID of the project for which this project membership was created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/projects/{projectIdentifier}/createMembership"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("projectIdentifier", project_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsProjectsCreateMembershipRequest | V2DomainsProjectsCreateMembershipRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_project_membership_error_mapper,
            request_options=request_options,
        )

    def delete_project_membership(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        body: V2DomainsProjectsDeleteMembershipRequest | V2DomainsProjectsDeleteMembershipRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteProjectMembershipErrorBody]:
        """Deletes project membership in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where project membership is deleted.
            project_identifier: The ID of the Amazon DataZone project the membership to which is deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/projects/{projectIdentifier}/deleteMembership"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("projectIdentifier", project_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsProjectsDeleteMembershipRequest | V2DomainsProjectsDeleteMembershipRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_project_membership_error_mapper,
            request_options=request_options,
        )

    def disassociate_environment_role(
        self,
        domain_identifier: str,
        environment_identifier: str,
        environment_role_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateEnvironmentRoleErrorBody]:
        """Disassociates the environment role in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which an environment role is disassociated.
            environment_identifier: The ID of the environment.
            environment_role_arn: The ARN of the environment role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/roles/{environmentRoleArn}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("environmentRoleArn", environment_role_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_environment_role_error_mapper,
            request_options=request_options,
        )

    def disassociate_governed_terms(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeAssetOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest
            | V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateGovernedTermsErrorBody]:
        """Disassociates restricted terms from an asset.

        Args:
            domain_identifier: The ID of the domain where you want to disassociate restricted terms from an asset.
            entity_identifier: The ID of an asset from which you want to disassociate restricted terms.
            entity_type: The type of the asset from which you want to disassociate restricted terms.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/disassociate-governed-terms"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeAssetOrStr]("entityType", entity_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest
                    | V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_governed_terms_error_mapper,
            request_options=request_options,
        )

    def get_data_source_run(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSourceRunOutput, GetDataSourceRunErrorBody]:
        """Gets an Amazon DataZone data source run.

        Args:
            domain_identifier: The ID of the domain in which this data source run was performed.
            identifier: The ID of the data source run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-source-runs/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataSourceRunOutput],
            error_mapper=get_data_source_run_error_mapper,
            request_options=request_options,
        )

    def get_environment_credentials(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnvironmentCredentialsOutput, GetEnvironmentCredentialsErrorBody]:
        """Gets the credentials of an environment in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment and its credentials exist.
            environment_identifier: The ID of the environment whose credentials this operation gets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/credentials"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnvironmentCredentialsOutput],
            error_mapper=get_environment_credentials_error_mapper,
            request_options=request_options,
        )

    def get_iam_portal_login_url(
        self, domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIamPortalLoginUrlOutput, GetIamPortalLoginUrlErrorBody]:
        """Gets the data portal URL for the specified Amazon DataZone domain.

        Args:
            domain_identifier: the ID of the Amazon DataZone domain the data portal of which you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/get-portal-login-url"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIamPortalLoginUrlOutput],
            error_mapper=get_iam_portal_login_url_error_mapper,
            request_options=request_options,
        )

    def get_job_run(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobRunOutput, GetJobRunErrorBody]:
        """The details of the job run.

        Args:
            domain_identifier: The ID of the domain.
            identifier: The ID of the job run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/jobRuns/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetJobRunOutput],
            error_mapper=get_job_run_error_mapper,
            request_options=request_options,
        )

    def get_notebook_export(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetNotebookExportOutput, GetNotebookExportErrorBody]:
        """Gets the details of a notebook export in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook export
                exists.
            identifier: The identifier of the notebook export.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-exports/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNotebookExportOutput],
            error_mapper=get_notebook_export_error_mapper,
            request_options=request_options,
        )

    def list_accounts_in_account_pool(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountsInAccountPoolOutput, ListAccountsInAccountPoolErrorBody]:
        """Lists the accounts in the specified account pool.

        Args:
            domain_identifier: The ID of the domain in which the accounts in the specified account pool are to be
                listed.
            identifier: The ID of the account pool whose accounts are to be listed.
            next_token: When the number of accounts is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of accounts, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListAccountsInAccountPool to list the next set of accounts.
            max_results: The maximum number of accounts to return in a single call to ListAccountsInAccountPool. When
                the number of accounts to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAccountsInAccountPool to list the next set
                of accounts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools/{identifier}/accounts"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAccountsInAccountPoolOutput],
            error_mapper=list_accounts_in_account_pool_error_mapper,
            request_options=request_options,
        )

    def list_data_source_run_activities(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        status: StatusListDataSourceRunActivitiesOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourceRunActivitiesOutput, ListDataSourceRunActivitiesErrorBody]:
        """Lists data source run activities.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to list data source run activities.
            identifier: The identifier of the data source run.
            status: The status of the data source run.
            next_token: When the number of activities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of activities, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDataSourceRunActivities to list the next set of activities.
            max_results: The maximum number of activities to return in a single call to ListDataSourceRunActivities.
                When the number of activities to be listed is greater than the value of MaxResults, the response
                contains a NextToken value that you can use in a subsequent call to ListDataSourceRunActivities to list
                the next set of activities.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/data-source-runs/{identifier}/activities"
            ),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[
                param[StatusListDataSourceRunActivitiesOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSourceRunActivitiesOutput],
            error_mapper=list_data_source_run_activities_error_mapper,
            request_options=request_options,
        )

    def list_entity_owners(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEntityOwnersOutput, ListEntityOwnersErrorBody]:
        """Lists the entity (domain units) owners.

        Args:
            domain_identifier: The ID of the domain where you want to list entity owners.
            entity_type: The type of the entity that you want to list.
            entity_identifier: The ID of the entity that you want to list.
            max_results: The maximum number of entities to return in a single call to ListEntityOwners. When the number
                of entities to be listed is greater than the value of MaxResults, the response contains a NextToken
                value that you can use in a subsequent call to ListEntityOwners to list the next set of entities.
            next_token: When the number of entities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of entities, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListEntityOwners to list the next set of entities.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/owners"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAmazonDataZoneOperationsApiOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEntityOwnersOutput],
            error_mapper=list_entity_owners_error_mapper,
            request_options=request_options,
        )

    def list_lineage_node_history(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        direction: DirectionOrStr | None = None,
        timestamp_gte: str | None = None,
        timestamp_lte: str | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLineageNodeHistoryOutput, ListLineageNodeHistoryErrorBody]:
        """Lists the history of the specified data lineage node.

        Args:
            domain_identifier: The ID of the domain where you want to list the history of the specified data lineage
                node.
            identifier: The ID of the data lineage node whose history you want to list.
            max_results: The maximum number of history items to return in a single call to ListLineageNodeHistory. When
                the number of memberships to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListLineageNodeHistory to list the next set of
                items.
            next_token: When the number of history items is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of items, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListLineageNodeHistory to list the next set of items.
            direction: The direction of the data lineage node refers to the lineage node having neighbors in that
                direction. For example, if direction is UPSTREAM, the ListLineageNodeHistory API responds with
                historical versions with upstream neighbors only.
            timestamp_gte: Specifies whether the action is to return data lineage node history from the time after the
                event timestamp.
            timestamp_lte: Specifies whether the action is to return data lineage node history from the time prior of
                the event timestamp.
            sort_order: The order by which you want data lineage node history to be sorted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/lineage/nodes/{identifier}/history"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[DirectionOrStr | None]("direction", direction),
                param[str | None]("timestampGTE", timestamp_gte),
                param[str | None]("timestampLTE", timestamp_lte),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLineageNodeHistoryOutput],
            error_mapper=list_lineage_node_history_error_mapper,
            request_options=request_options,
        )

    def list_notifications(
        self,
        domain_identifier: str,
        type_: TypeListNotificationsOrStr,
        *,
        after_timestamp: str | None = None,
        before_timestamp: str | None = None,
        subjects: list[str] | None = None,
        task_status: TaskStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotificationsOutput, ListNotificationsErrorBody]:
        """Lists all Amazon DataZone notifications.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            type_: The type of notifications.
            after_timestamp: The time after which you want to list notifications.
            before_timestamp: The time before which you want to list notifications.
            subjects: The subjects of notifications.
            task_status: The task status of notifications.
            max_results: The maximum number of notifications to return in a single call to ListNotifications. When the
                number of notifications to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListNotifications to list the next set of
                notifications.
            next_token: When the number of notifications is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of notifications, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListNotifications to list the next set of notifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notifications"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[TypeListNotificationsOrStr]("type", type_),
                param[str | None]("afterTimestamp", after_timestamp),
                param[str | None]("beforeTimestamp", before_timestamp),
                param[list[str] | None]("subjects", subjects),
                param[TaskStatusOrStr | None]("taskStatus", task_status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNotificationsOutput],
            error_mapper=list_notifications_error_mapper,
            request_options=request_options,
        )

    def list_policy_grants(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        policy_type: PolicyTypeListPolicyGrantsOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGrantsOutput, ListPolicyGrantsErrorBody]:
        """Lists policy grants.

        Args:
            domain_identifier: The ID of the domain where you want to list policy grants.
            entity_type: The type of entity for which you want to list policy grants.
            entity_identifier: The ID of the entity for which you want to list policy grants.
            policy_type: The type of policy that you want to list.
            max_results: The maximum number of grants to return in a single call to ListPolicyGrants. When the number of
                grants to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListPolicyGrants to list the next set of grants.
            next_token: When the number of grants is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of grants, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListPolicyGrants to list the next set of grants.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/grants"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeEnvironmentblueprintconfigurationOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            query_params=[
                param[PolicyTypeListPolicyGrantsOrStr]("policyType", policy_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyGrantsOutput],
            error_mapper=list_policy_grants_error_mapper,
            request_options=request_options,
        )

    def list_project_memberships(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectMembershipsOutput, ListProjectMembershipsErrorBody]:
        """Lists all members of the specified project.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to list project
                memberships.
            project_identifier: The identifier of the project whose memberships you want to list.
            sort_by: The method by which you want to sort the project memberships.
            sort_order: The sort order of the project memberships.
            next_token: When the number of memberships is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of memberships, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListProjectMemberships to list the next set of memberships.
            max_results: The maximum number of memberships to return in a single call to ListProjectMemberships. When
                the number of memberships to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListProjectMemberships to list the next set of
                memberships.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/projects/{projectIdentifier}/memberships"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("projectIdentifier", project_identifier),
            ],
            query_params=[
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProjectMembershipsOutput],
            error_mapper=list_project_memberships_error_mapper,
            request_options=request_options,
        )

    def list_rules(
        self,
        domain_identifier: str,
        target_type: TargetTypeListRulesOrStr,
        target_identifier: str,
        *,
        rule_type: RuleTypeListRulesOrStr | None = None,
        rule_action: RuleActionOrStr | None = None,
        project_ids: list[str] | None = None,
        asset_types: list[str] | None = None,
        data_product: bool | None = None,
        include_cascaded: bool | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRulesOutput, ListRulesErrorBody]:
        """Lists existing rules. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements
        across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects)
        within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold
        governance standards in data management processes. For instance, a metadata enforcement rule can specify the
        required information for creating a subscription request or publishing a data asset to the catalog, ensuring
        alignment with organizational standards.

        Args:
            domain_identifier: The ID of the domain in which the rules are to be listed.
            target_type: The target type of the rule.
            target_identifier: The target ID of the rule.
            rule_type: The type of the rule.
            rule_action: The action of the rule.
            project_ids: The IDs of projects in which rules are to be listed.
            asset_types: The asset types of the rule.
            data_product: The data product of the rule.
            include_cascaded: Specifies whether to include cascading rules in the results.
            max_results: The maximum number of rules to return in a single call to ListRules. When the number of rules
                to be listed is greater than the value of MaxResults, the response contains a NextToken value that you
                can use in a subsequent call to ListRules to list the next set of rules.
            next_token: When the number of rules is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of rules, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListRules to list the next set of rules.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/list-rules/{targetType}/{targetIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[TargetTypeListRulesOrStr]("targetType", target_type),
                param[str]("targetIdentifier", target_identifier),
            ],
            query_params=[
                param[RuleTypeListRulesOrStr | None]("ruleType", rule_type),
                param[RuleActionOrStr | None]("ruleAction", rule_action),
                param[list[str] | None]("projectIds", project_ids),
                param[list[str] | None]("assetTypes", asset_types),
                param[bool | None]("dataProduct", data_product),
                param[bool | None]("includeCascaded", include_cascaded),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRulesOutput],
            error_mapper=list_rules_error_mapper,
            request_options=request_options,
        )

    def query_graph(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: V2DomainsGraphQueryRequest | V2DomainsGraphQueryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[QueryGraphOutput, QueryGraphErrorBody]:
        """Queries entities in the graph store.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of entities to return in a single call to QueryGraph. When the number of
                entities to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to QueryGraph to list the next set of entities.
            next_token: When the number of entities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of entities, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to QueryGraph to list the next set of entities.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/graph/query"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsGraphQueryRequest | V2DomainsGraphQueryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[QueryGraphOutput],
            error_mapper=query_graph_error_mapper,
            request_options=request_options,
        )

    def reject_predictions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        body: V2DomainsAssetsRejectPredictionsRequest | V2DomainsAssetsRejectPredictionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RejectPredictionsOutput, RejectPredictionsErrorBody]:
        """Rejects automatically generated business-friendly metadata for your Amazon DataZone assets.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            identifier: The identifier of the prediction.
            revision: The revision that is to be made to the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}/reject-predictions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsAssetsRejectPredictionsRequest | V2DomainsAssetsRejectPredictionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RejectPredictionsOutput],
            error_mapper=reject_predictions_error_mapper,
            request_options=request_options,
        )

    def reject_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsRejectRequest | V2DomainsSubscriptionRequestsRejectRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RejectSubscriptionRequestOutput, RejectSubscriptionRequestErrorBody]:
        """Rejects the specified subscription request.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the subscription request was
                rejected.
            identifier: The identifier of the subscription request that was rejected.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/subscription-requests/{identifier}/reject"
            ),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsSubscriptionRequestsRejectRequest | V2DomainsSubscriptionRequestsRejectRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RejectSubscriptionRequestOutput],
            error_mapper=reject_subscription_request_error_mapper,
            request_options=request_options,
        )

    def remove_entity_owner(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest
            | V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveEntityOwnerErrorBody]:
        """Removes an owner from an entity.

        Args:
            domain_identifier: The ID of the domain where you want to remove an owner from an entity.
            entity_type: The type of the entity from which you want to remove an owner.
            entity_identifier: The ID of the entity from which you want to remove an owner.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/removeOwner"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAmazonDataZoneOperationsApiOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest
                    | V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_entity_owner_error_mapper,
            request_options=request_options,
        )

    def remove_policy_grant(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest
            | V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemovePolicyGrantErrorBody]:
        """Removes a policy grant.

        Args:
            domain_identifier: The ID of the domain where you want to remove a policy grant.
            entity_type: The type of the entity from which you want to remove a policy grant.
            entity_identifier: The ID of the entity from which you want to remove a policy grant.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/removeGrant"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeEnvironmentblueprintconfigurationOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest
                    | V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_policy_grant_error_mapper,
            request_options=request_options,
        )

    def revoke_subscription(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionsRevokeRequest | V2DomainsSubscriptionsRevokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RevokeSubscriptionOutput, RevokeSubscriptionErrorBody]:
        """Revokes a specified subscription in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain where you want to revoke a subscription.
            identifier: The identifier of the revoked subscription.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscriptions/{identifier}/revoke"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSubscriptionsRevokeRequest | V2DomainsSubscriptionsRevokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RevokeSubscriptionOutput],
            error_mapper=revoke_subscription_error_mapper,
            request_options=request_options,
        )

    def search(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchRequest | V2DomainsSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchOutput, SearchErrorBody]:
        """Searches for assets in Amazon DataZone. Search in Amazon DataZone is a powerful capability that enables users
        to discover and explore data assets, glossary terms, and data products across their organization. It provides
        both basic and advanced search functionality, allowing users to find resources based on names, descriptions,
        metadata, and other attributes. Search can be scoped to specific types of resources (like assets, glossary
        terms, or data products) and can be filtered using various criteria such as creation date, owner, or status. The
        search functionality is essential for making the wealth of data resources in an organization discoverable and
        usable, helping users find the right data for their needs quickly and efficiently. Many search commands in
        Amazon DataZone are paginated, including search and search-types. When the result set is large, Amazon DataZone
        returns a nextToken in the response. This token can be used to retrieve the next page of results. Prerequisites:
        The --domain-identifier must refer to an existing Amazon DataZone domain. --search-scope must be one of: ASSET,
        GLOSSARY_TERM, DATA_PRODUCT, or GLOSSARY. The user must have search permissions in the specified

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/search"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSearchRequest | V2DomainsSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchOutput],
            error_mapper=search_error_mapper,
            request_options=request_options,
        )

    def search_group_profiles(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchGroupProfilesRequest | V2DomainsSearchGroupProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchGroupProfilesOutput, SearchGroupProfilesErrorBody]:
        """Searches group profiles in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to search group profiles.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/search-group-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSearchGroupProfilesRequest | V2DomainsSearchGroupProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchGroupProfilesOutput],
            error_mapper=search_group_profiles_error_mapper,
            request_options=request_options,
        )

    def search_types(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsTypesSearchRequest | V2DomainsTypesSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchTypesOutput, SearchTypesErrorBody]:
        """Searches for types in Amazon DataZone. Prerequisites: The --domain-identifier must refer to an existing
        Amazon DataZone domain. --search-scope must be one of the valid values including: ASSET_TYPE,
        GLOSSARY_TERM_TYPE, DATA_PRODUCT_TYPE. The --managed flag must be present without a value. The user must have
        permissions for form or asset types in the domain. If using --filters, ensure that the JSON is valid. Filters
        contain correct structure (attribute, value, operator).

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to invoke the SearchTypes action.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/types-search"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsTypesSearchRequest | V2DomainsTypesSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchTypesOutput],
            error_mapper=search_types_error_mapper,
            request_options=request_options,
        )

    def search_user_profiles(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchUserProfilesRequest | V2DomainsSearchUserProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchUserProfilesOutput, SearchUserProfilesErrorBody]:
        """Searches user profiles in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to search user profiles.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/search-user-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSearchUserProfilesRequest | V2DomainsSearchUserProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchUserProfilesOutput],
            error_mapper=search_user_profiles_error_mapper,
            request_options=request_options,
        )

    def start_notebook_export(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookExportsRequest | V2DomainsNotebookExportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNotebookExportOutput, StartNotebookExportErrorBody]:
        """Starts a notebook export in Amazon SageMaker Unified Studio. This operation exports a notebook to a specified
        file format and stores the output in Amazon Simple Storage Service.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to export the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-exports"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookExportsRequest | V2DomainsNotebookExportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNotebookExportOutput],
            error_mapper=start_notebook_export_error_mapper,
            request_options=request_options,
        )

    def start_notebook_import(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookImportsRequest | V2DomainsNotebookImportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNotebookImportOutput, StartNotebookImportErrorBody]:
        """Starts a notebook import in Amazon SageMaker Unified Studio. This operation imports a notebook from an Amazon
        Simple Storage Service location into a project.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to import the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-imports"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookImportsRequest | V2DomainsNotebookImportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNotebookImportOutput],
            error_mapper=start_notebook_import_error_mapper,
            request_options=request_options,
        )

    def start_notebook_sync(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookSyncsRequest | V2DomainsNotebookSyncsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNotebookSyncOutput, StartNotebookSyncErrorBody]:
        """Starts a notebook sync in Amazon SageMaker Unified Studio. This operation syncs a notebook from a Git
        repository into a project.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to sync the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-syncs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookSyncsRequest | V2DomainsNotebookSyncsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNotebookSyncOutput],
            error_mapper=start_notebook_sync_error_mapper,
            request_options=request_options,
        )

    def stop_notebook_run(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsNotebookRunsStopRequest | V2DomainsNotebookRunsStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopNotebookRunOutput, StopNotebookRunErrorBody]:
        """Stops a running notebook run in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is
                stopped.
            identifier: The identifier of the notebook run to stop.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-runs/{identifier}/stop"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookRunsStopRequest | V2DomainsNotebookRunsStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopNotebookRunOutput],
            error_mapper=stop_notebook_run_error_mapper,
            request_options=request_options,
        )

    def update_root_domain_unit_owner(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsRootDomainUnitOwnerRequest | V2DomainsRootDomainUnitOwnerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateRootDomainUnitOwnerErrorBody]:
        """Updates the owner of the root domain unit.

        Args:
            domain_identifier: The ID of the domain where the root domain unit owner is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/root-domain-unit-owner"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRootDomainUnitOwnerRequest | V2DomainsRootDomainUnitOwnerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_root_domain_unit_owner_error_mapper,
            request_options=request_options,
        )

    def update_subscription_grant_status(
        self,
        domain_identifier: str,
        identifier: str,
        asset_identifier: str,
        *,
        body: (
            V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest
            | V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSubscriptionGrantStatusOutput, UpdateSubscriptionGrantStatusErrorBody]:
        """Updates the status of the specified subscription grant status in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription grant status is to
                be updated.
            identifier: The identifier of the subscription grant the status of which is to be updated.
            asset_identifier: The identifier of the asset the subscription grant status of which is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/subscription-grants/{identifier}/status/{assetIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("identifier", identifier),
                param[str]("assetIdentifier", asset_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest
                    | V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSubscriptionGrantStatusOutput],
            error_mapper=update_subscription_grant_status_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_predictions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        body: V2DomainsAssetsAcceptPredictionsRequest | V2DomainsAssetsAcceptPredictionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AcceptPredictionsOutput, AcceptPredictionsErrorBody]:
        """Accepts automatically generated business-friendly metadata for your Amazon DataZone assets.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            identifier: The identifier of the asset.
            revision: The revision that is to be made to the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}/accept-predictions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsAssetsAcceptPredictionsRequest | V2DomainsAssetsAcceptPredictionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AcceptPredictionsOutput],
            error_mapper=accept_predictions_error_mapper,
            request_options=request_options,
        )

    async def accept_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsAcceptRequest | V2DomainsSubscriptionRequestsAcceptRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AcceptSubscriptionRequestOutput, AcceptSubscriptionRequestErrorBody]:
        """Accepts a subscription request to a specific asset.

        Args:
            domain_identifier: The Amazon DataZone domain where the specified subscription request is being accepted.
            identifier: The unique identifier of the subscription request that is to be accepted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/subscription-requests/{identifier}/accept"
            ),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsSubscriptionRequestsAcceptRequest | V2DomainsSubscriptionRequestsAcceptRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AcceptSubscriptionRequestOutput],
            error_mapper=accept_subscription_request_error_mapper,
            request_options=request_options,
        )

    async def add_entity_owner(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAddOwnerRequest
            | V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddEntityOwnerErrorBody]:
        """Adds the owner of an entity (a domain unit).

        Args:
            domain_identifier: The ID of the domain in which you want to add the entity owner.
            entity_type: The type of an entity.
            entity_identifier: The ID of the entity to which you want to add an owner.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/addOwner"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAmazonDataZoneOperationsApiOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierAddOwnerRequest
                    | V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=add_entity_owner_error_mapper,
            request_options=request_options,
        )

    async def add_policy_grant(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest
            | V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddPolicyGrantOutput, AddPolicyGrantErrorBody]:
        """Adds a policy grant (an authorization policy) to a specified entity, including domain units, environment
        blueprint configurations, or environment profiles.

        Args:
            domain_identifier: The ID of the domain where you want to add a policy grant.
            entity_type: The type of entity (resource) to which the grant is added.
            entity_identifier: The ID of the entity (resource) to which you want to add a policy grant.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/addGrant"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeEnvironmentblueprintconfigurationOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest
                    | V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AddPolicyGrantOutput],
            error_mapper=add_policy_grant_error_mapper,
            request_options=request_options,
        )

    async def associate_environment_role(
        self,
        domain_identifier: str,
        environment_identifier: str,
        environment_role_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateEnvironmentRoleErrorBody]:
        """Associates the environment role in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment role is associated.
            environment_identifier: The ID of the Amazon DataZone environment.
            environment_role_arn: The ARN of the environment role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/roles/{environmentRoleArn}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("environmentRoleArn", environment_role_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_environment_role_error_mapper,
            request_options=request_options,
        )

    async def associate_governed_terms(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeAssetOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest
            | V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateGovernedTermsErrorBody]:
        """Associates governed terms with an asset.

        Args:
            domain_identifier: The ID of the domain where governed terms are to be associated with an asset.
            entity_identifier: The ID of the asset with which you want to associate a governed term.
            entity_type: The type of the asset with which you want to associate a governed term.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/associate-governed-terms"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeAssetOrStr]("entityType", entity_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest
                    | V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_governed_terms_error_mapper,
            request_options=request_options,
        )

    async def batch_get_attributes_metadata(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAssetListingOrStr,
        entity_identifier: str,
        attribute_identifier: list[str],
        *,
        entity_revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetAttributesMetadataOutput, BatchGetAttributesMetadataErrorBody]:
        """Gets the attribute metadata.

        Args:
            domain_identifier: The domain ID where you want to get the attribute metadata.
            entity_type: The entity type for which you want to get attribute metadata.
            entity_identifier: The entity ID for which you want to get attribute metadata.
            attribute_identifier: The attribute identifier.
            entity_revision: The entity revision for which you want to get attribute metadata.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/attributes-metadata"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAssetListingOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            query_params=[
                param[list[str]]("attributeIdentifier", attribute_identifier),
                param[str | None]("entityRevision", entity_revision),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetAttributesMetadataOutput],
            error_mapper=batch_get_attributes_metadata_error_mapper,
            request_options=request_options,
        )

    async def batch_put_attributes_metadata(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAssetListingOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest
            | V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutAttributesMetadataOutput, BatchPutAttributesMetadataErrorBody]:
        """Writes the attribute metadata.

        Args:
            domain_identifier: The domain ID where you want to write the attribute metadata.
            entity_type: The entity type for which you want to write the attribute metadata.
            entity_identifier: The entity ID for which you want to write the attribute metadata.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/attributes-metadata"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAssetListingOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest
                    | V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchPutAttributesMetadataOutput],
            error_mapper=batch_put_attributes_metadata_error_mapper,
            request_options=request_options,
        )

    async def cancel_metadata_generation_run(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelMetadataGenerationRunErrorBody]:
        """Cancels the metadata generation run. Prerequisites: The run must exist and be in a cancelable status (e.g.,
        SUBMITTED, IN_PROGRESS). Runs in SUCCEEDED status cannot be cancelled. User must have access to the run and
        cancel permissions.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the metadata generation run is to be
                cancelled.
            identifier: The ID of the metadata generation run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/metadata-generation-runs/{identifier}/cancel"
            ),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_metadata_generation_run_error_mapper,
            request_options=request_options,
        )

    async def cancel_subscription(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CancelSubscriptionOutput, CancelSubscriptionErrorBody]:
        """Cancels the subscription to the specified asset.

        Args:
            domain_identifier: The unique identifier of the Amazon DataZone domain where the subscription request is
                being cancelled.
            identifier: The unique identifier of the subscription that is being cancelled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscriptions/{identifier}/cancel"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelSubscriptionOutput],
            error_mapper=cancel_subscription_error_mapper,
            request_options=request_options,
        )

    async def create_project_membership(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        body: V2DomainsProjectsCreateMembershipRequest | V2DomainsProjectsCreateMembershipRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateProjectMembershipErrorBody]:
        """Creates a project membership in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which project membership is created.
            project_identifier: The ID of the project for which this project membership was created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/projects/{projectIdentifier}/createMembership"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("projectIdentifier", project_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsProjectsCreateMembershipRequest | V2DomainsProjectsCreateMembershipRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_project_membership_error_mapper,
            request_options=request_options,
        )

    async def delete_project_membership(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        body: V2DomainsProjectsDeleteMembershipRequest | V2DomainsProjectsDeleteMembershipRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteProjectMembershipErrorBody]:
        """Deletes project membership in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where project membership is deleted.
            project_identifier: The ID of the Amazon DataZone project the membership to which is deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/projects/{projectIdentifier}/deleteMembership"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("projectIdentifier", project_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsProjectsDeleteMembershipRequest | V2DomainsProjectsDeleteMembershipRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_project_membership_error_mapper,
            request_options=request_options,
        )

    async def disassociate_environment_role(
        self,
        domain_identifier: str,
        environment_identifier: str,
        environment_role_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateEnvironmentRoleErrorBody]:
        """Disassociates the environment role in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which an environment role is disassociated.
            environment_identifier: The ID of the environment.
            environment_role_arn: The ARN of the environment role.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/roles/{environmentRoleArn}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("environmentRoleArn", environment_role_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_environment_role_error_mapper,
            request_options=request_options,
        )

    async def disassociate_governed_terms(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeAssetOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest
            | V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateGovernedTermsErrorBody]:
        """Disassociates restricted terms from an asset.

        Args:
            domain_identifier: The ID of the domain where you want to disassociate restricted terms from an asset.
            entity_identifier: The ID of an asset from which you want to disassociate restricted terms.
            entity_type: The type of the asset from which you want to disassociate restricted terms.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/disassociate-governed-terms"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeAssetOrStr]("entityType", entity_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest
                    | V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_governed_terms_error_mapper,
            request_options=request_options,
        )

    async def get_data_source_run(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSourceRunOutput, GetDataSourceRunErrorBody]:
        """Gets an Amazon DataZone data source run.

        Args:
            domain_identifier: The ID of the domain in which this data source run was performed.
            identifier: The ID of the data source run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-source-runs/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataSourceRunOutput],
            error_mapper=get_data_source_run_error_mapper,
            request_options=request_options,
        )

    async def get_environment_credentials(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnvironmentCredentialsOutput, GetEnvironmentCredentialsErrorBody]:
        """Gets the credentials of an environment in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment and its credentials exist.
            environment_identifier: The ID of the environment whose credentials this operation gets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/credentials"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnvironmentCredentialsOutput],
            error_mapper=get_environment_credentials_error_mapper,
            request_options=request_options,
        )

    async def get_iam_portal_login_url(
        self, domain_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIamPortalLoginUrlOutput, GetIamPortalLoginUrlErrorBody]:
        """Gets the data portal URL for the specified Amazon DataZone domain.

        Args:
            domain_identifier: the ID of the Amazon DataZone domain the data portal of which you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/get-portal-login-url"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIamPortalLoginUrlOutput],
            error_mapper=get_iam_portal_login_url_error_mapper,
            request_options=request_options,
        )

    async def get_job_run(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobRunOutput, GetJobRunErrorBody]:
        """The details of the job run.

        Args:
            domain_identifier: The ID of the domain.
            identifier: The ID of the job run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/jobRuns/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetJobRunOutput],
            error_mapper=get_job_run_error_mapper,
            request_options=request_options,
        )

    async def get_notebook_export(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetNotebookExportOutput, GetNotebookExportErrorBody]:
        """Gets the details of a notebook export in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook export
                exists.
            identifier: The identifier of the notebook export.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-exports/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNotebookExportOutput],
            error_mapper=get_notebook_export_error_mapper,
            request_options=request_options,
        )

    async def list_accounts_in_account_pool(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountsInAccountPoolOutput, ListAccountsInAccountPoolErrorBody]:
        """Lists the accounts in the specified account pool.

        Args:
            domain_identifier: The ID of the domain in which the accounts in the specified account pool are to be
                listed.
            identifier: The ID of the account pool whose accounts are to be listed.
            next_token: When the number of accounts is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of accounts, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListAccountsInAccountPool to list the next set of accounts.
            max_results: The maximum number of accounts to return in a single call to ListAccountsInAccountPool. When
                the number of accounts to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAccountsInAccountPool to list the next set
                of accounts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools/{identifier}/accounts"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAccountsInAccountPoolOutput],
            error_mapper=list_accounts_in_account_pool_error_mapper,
            request_options=request_options,
        )

    async def list_data_source_run_activities(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        status: StatusListDataSourceRunActivitiesOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourceRunActivitiesOutput, ListDataSourceRunActivitiesErrorBody]:
        """Lists data source run activities.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to list data source run activities.
            identifier: The identifier of the data source run.
            status: The status of the data source run.
            next_token: When the number of activities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of activities, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDataSourceRunActivities to list the next set of activities.
            max_results: The maximum number of activities to return in a single call to ListDataSourceRunActivities.
                When the number of activities to be listed is greater than the value of MaxResults, the response
                contains a NextToken value that you can use in a subsequent call to ListDataSourceRunActivities to list
                the next set of activities.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/data-source-runs/{identifier}/activities"
            ),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[
                param[StatusListDataSourceRunActivitiesOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSourceRunActivitiesOutput],
            error_mapper=list_data_source_run_activities_error_mapper,
            request_options=request_options,
        )

    async def list_entity_owners(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEntityOwnersOutput, ListEntityOwnersErrorBody]:
        """Lists the entity (domain units) owners.

        Args:
            domain_identifier: The ID of the domain where you want to list entity owners.
            entity_type: The type of the entity that you want to list.
            entity_identifier: The ID of the entity that you want to list.
            max_results: The maximum number of entities to return in a single call to ListEntityOwners. When the number
                of entities to be listed is greater than the value of MaxResults, the response contains a NextToken
                value that you can use in a subsequent call to ListEntityOwners to list the next set of entities.
            next_token: When the number of entities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of entities, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListEntityOwners to list the next set of entities.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/owners"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAmazonDataZoneOperationsApiOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEntityOwnersOutput],
            error_mapper=list_entity_owners_error_mapper,
            request_options=request_options,
        )

    async def list_lineage_node_history(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        direction: DirectionOrStr | None = None,
        timestamp_gte: str | None = None,
        timestamp_lte: str | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLineageNodeHistoryOutput, ListLineageNodeHistoryErrorBody]:
        """Lists the history of the specified data lineage node.

        Args:
            domain_identifier: The ID of the domain where you want to list the history of the specified data lineage
                node.
            identifier: The ID of the data lineage node whose history you want to list.
            max_results: The maximum number of history items to return in a single call to ListLineageNodeHistory. When
                the number of memberships to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListLineageNodeHistory to list the next set of
                items.
            next_token: When the number of history items is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of items, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListLineageNodeHistory to list the next set of items.
            direction: The direction of the data lineage node refers to the lineage node having neighbors in that
                direction. For example, if direction is UPSTREAM, the ListLineageNodeHistory API responds with
                historical versions with upstream neighbors only.
            timestamp_gte: Specifies whether the action is to return data lineage node history from the time after the
                event timestamp.
            timestamp_lte: Specifies whether the action is to return data lineage node history from the time prior of
                the event timestamp.
            sort_order: The order by which you want data lineage node history to be sorted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/lineage/nodes/{identifier}/history"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[DirectionOrStr | None]("direction", direction),
                param[str | None]("timestampGTE", timestamp_gte),
                param[str | None]("timestampLTE", timestamp_lte),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLineageNodeHistoryOutput],
            error_mapper=list_lineage_node_history_error_mapper,
            request_options=request_options,
        )

    async def list_notifications(
        self,
        domain_identifier: str,
        type_: TypeListNotificationsOrStr,
        *,
        after_timestamp: str | None = None,
        before_timestamp: str | None = None,
        subjects: list[str] | None = None,
        task_status: TaskStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotificationsOutput, ListNotificationsErrorBody]:
        """Lists all Amazon DataZone notifications.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            type_: The type of notifications.
            after_timestamp: The time after which you want to list notifications.
            before_timestamp: The time before which you want to list notifications.
            subjects: The subjects of notifications.
            task_status: The task status of notifications.
            max_results: The maximum number of notifications to return in a single call to ListNotifications. When the
                number of notifications to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListNotifications to list the next set of
                notifications.
            next_token: When the number of notifications is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of notifications, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListNotifications to list the next set of notifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notifications"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[TypeListNotificationsOrStr]("type", type_),
                param[str | None]("afterTimestamp", after_timestamp),
                param[str | None]("beforeTimestamp", before_timestamp),
                param[list[str] | None]("subjects", subjects),
                param[TaskStatusOrStr | None]("taskStatus", task_status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNotificationsOutput],
            error_mapper=list_notifications_error_mapper,
            request_options=request_options,
        )

    async def list_policy_grants(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        policy_type: PolicyTypeListPolicyGrantsOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGrantsOutput, ListPolicyGrantsErrorBody]:
        """Lists policy grants.

        Args:
            domain_identifier: The ID of the domain where you want to list policy grants.
            entity_type: The type of entity for which you want to list policy grants.
            entity_identifier: The ID of the entity for which you want to list policy grants.
            policy_type: The type of policy that you want to list.
            max_results: The maximum number of grants to return in a single call to ListPolicyGrants. When the number of
                grants to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListPolicyGrants to list the next set of grants.
            next_token: When the number of grants is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of grants, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListPolicyGrants to list the next set of grants.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/grants"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeEnvironmentblueprintconfigurationOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            query_params=[
                param[PolicyTypeListPolicyGrantsOrStr]("policyType", policy_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyGrantsOutput],
            error_mapper=list_policy_grants_error_mapper,
            request_options=request_options,
        )

    async def list_project_memberships(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectMembershipsOutput, ListProjectMembershipsErrorBody]:
        """Lists all members of the specified project.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to list project
                memberships.
            project_identifier: The identifier of the project whose memberships you want to list.
            sort_by: The method by which you want to sort the project memberships.
            sort_order: The sort order of the project memberships.
            next_token: When the number of memberships is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of memberships, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListProjectMemberships to list the next set of memberships.
            max_results: The maximum number of memberships to return in a single call to ListProjectMemberships. When
                the number of memberships to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListProjectMemberships to list the next set of
                memberships.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/projects/{projectIdentifier}/memberships"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("projectIdentifier", project_identifier),
            ],
            query_params=[
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProjectMembershipsOutput],
            error_mapper=list_project_memberships_error_mapper,
            request_options=request_options,
        )

    async def list_rules(
        self,
        domain_identifier: str,
        target_type: TargetTypeListRulesOrStr,
        target_identifier: str,
        *,
        rule_type: RuleTypeListRulesOrStr | None = None,
        rule_action: RuleActionOrStr | None = None,
        project_ids: list[str] | None = None,
        asset_types: list[str] | None = None,
        data_product: bool | None = None,
        include_cascaded: bool | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRulesOutput, ListRulesErrorBody]:
        """Lists existing rules. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements
        across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects)
        within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold
        governance standards in data management processes. For instance, a metadata enforcement rule can specify the
        required information for creating a subscription request or publishing a data asset to the catalog, ensuring
        alignment with organizational standards.

        Args:
            domain_identifier: The ID of the domain in which the rules are to be listed.
            target_type: The target type of the rule.
            target_identifier: The target ID of the rule.
            rule_type: The type of the rule.
            rule_action: The action of the rule.
            project_ids: The IDs of projects in which rules are to be listed.
            asset_types: The asset types of the rule.
            data_product: The data product of the rule.
            include_cascaded: Specifies whether to include cascading rules in the results.
            max_results: The maximum number of rules to return in a single call to ListRules. When the number of rules
                to be listed is greater than the value of MaxResults, the response contains a NextToken value that you
                can use in a subsequent call to ListRules to list the next set of rules.
            next_token: When the number of rules is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of rules, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListRules to list the next set of rules.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/list-rules/{targetType}/{targetIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[TargetTypeListRulesOrStr]("targetType", target_type),
                param[str]("targetIdentifier", target_identifier),
            ],
            query_params=[
                param[RuleTypeListRulesOrStr | None]("ruleType", rule_type),
                param[RuleActionOrStr | None]("ruleAction", rule_action),
                param[list[str] | None]("projectIds", project_ids),
                param[list[str] | None]("assetTypes", asset_types),
                param[bool | None]("dataProduct", data_product),
                param[bool | None]("includeCascaded", include_cascaded),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRulesOutput],
            error_mapper=list_rules_error_mapper,
            request_options=request_options,
        )

    async def query_graph(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: V2DomainsGraphQueryRequest | V2DomainsGraphQueryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[QueryGraphOutput, QueryGraphErrorBody]:
        """Queries entities in the graph store.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of entities to return in a single call to QueryGraph. When the number of
                entities to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to QueryGraph to list the next set of entities.
            next_token: When the number of entities is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of entities, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to QueryGraph to list the next set of entities.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/graph/query"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsGraphQueryRequest | V2DomainsGraphQueryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[QueryGraphOutput],
            error_mapper=query_graph_error_mapper,
            request_options=request_options,
        )

    async def reject_predictions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        body: V2DomainsAssetsRejectPredictionsRequest | V2DomainsAssetsRejectPredictionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RejectPredictionsOutput, RejectPredictionsErrorBody]:
        """Rejects automatically generated business-friendly metadata for your Amazon DataZone assets.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            identifier: The identifier of the prediction.
            revision: The revision that is to be made to the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}/reject-predictions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsAssetsRejectPredictionsRequest | V2DomainsAssetsRejectPredictionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RejectPredictionsOutput],
            error_mapper=reject_predictions_error_mapper,
            request_options=request_options,
        )

    async def reject_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsRejectRequest | V2DomainsSubscriptionRequestsRejectRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RejectSubscriptionRequestOutput, RejectSubscriptionRequestErrorBody]:
        """Rejects the specified subscription request.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the subscription request was
                rejected.
            identifier: The identifier of the subscription request that was rejected.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/subscription-requests/{identifier}/reject"
            ),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsSubscriptionRequestsRejectRequest | V2DomainsSubscriptionRequestsRejectRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RejectSubscriptionRequestOutput],
            error_mapper=reject_subscription_request_error_mapper,
            request_options=request_options,
        )

    async def remove_entity_owner(
        self,
        domain_identifier: str,
        entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest
            | V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveEntityOwnerErrorBody]:
        """Removes an owner from an entity.

        Args:
            domain_identifier: The ID of the domain where you want to remove an owner from an entity.
            entity_type: The type of the entity from which you want to remove an owner.
            entity_identifier: The ID of the entity from which you want to remove an owner.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/removeOwner"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeAmazonDataZoneOperationsApiOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest
                    | V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_entity_owner_error_mapper,
            request_options=request_options,
        )

    async def remove_policy_grant(
        self,
        domain_identifier: str,
        entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr,
        entity_identifier: str,
        *,
        body: (
            V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest
            | V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemovePolicyGrantErrorBody]:
        """Removes a policy grant.

        Args:
            domain_identifier: The ID of the domain where you want to remove a policy grant.
            entity_type: The type of the entity from which you want to remove a policy grant.
            entity_identifier: The ID of the entity from which you want to remove a policy grant.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/removeGrant"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[EntityTypeEnvironmentblueprintconfigurationOrStr]("entityType", entity_type),
                param[str]("entityIdentifier", entity_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest
                    | V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_policy_grant_error_mapper,
            request_options=request_options,
        )

    async def revoke_subscription(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsSubscriptionsRevokeRequest | V2DomainsSubscriptionsRevokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RevokeSubscriptionOutput, RevokeSubscriptionErrorBody]:
        """Revokes a specified subscription in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain where you want to revoke a subscription.
            identifier: The identifier of the revoked subscription.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscriptions/{identifier}/revoke"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSubscriptionsRevokeRequest | V2DomainsSubscriptionsRevokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RevokeSubscriptionOutput],
            error_mapper=revoke_subscription_error_mapper,
            request_options=request_options,
        )

    async def search(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchRequest | V2DomainsSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchOutput, SearchErrorBody]:
        """Searches for assets in Amazon DataZone. Search in Amazon DataZone is a powerful capability that enables users
        to discover and explore data assets, glossary terms, and data products across their organization. It provides
        both basic and advanced search functionality, allowing users to find resources based on names, descriptions,
        metadata, and other attributes. Search can be scoped to specific types of resources (like assets, glossary
        terms, or data products) and can be filtered using various criteria such as creation date, owner, or status. The
        search functionality is essential for making the wealth of data resources in an organization discoverable and
        usable, helping users find the right data for their needs quickly and efficiently. Many search commands in
        Amazon DataZone are paginated, including search and search-types. When the result set is large, Amazon DataZone
        returns a nextToken in the response. This token can be used to retrieve the next page of results. Prerequisites:
        The --domain-identifier must refer to an existing Amazon DataZone domain. --search-scope must be one of: ASSET,
        GLOSSARY_TERM, DATA_PRODUCT, or GLOSSARY. The user must have search permissions in the specified

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/search"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSearchRequest | V2DomainsSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchOutput],
            error_mapper=search_error_mapper,
            request_options=request_options,
        )

    async def search_group_profiles(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchGroupProfilesRequest | V2DomainsSearchGroupProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchGroupProfilesOutput, SearchGroupProfilesErrorBody]:
        """Searches group profiles in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to search group profiles.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/search-group-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSearchGroupProfilesRequest | V2DomainsSearchGroupProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchGroupProfilesOutput],
            error_mapper=search_group_profiles_error_mapper,
            request_options=request_options,
        )

    async def search_types(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsTypesSearchRequest | V2DomainsTypesSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchTypesOutput, SearchTypesErrorBody]:
        """Searches for types in Amazon DataZone. Prerequisites: The --domain-identifier must refer to an existing
        Amazon DataZone domain. --search-scope must be one of the valid values including: ASSET_TYPE,
        GLOSSARY_TERM_TYPE, DATA_PRODUCT_TYPE. The --managed flag must be present without a value. The user must have
        permissions for form or asset types in the domain. If using --filters, ensure that the JSON is valid. Filters
        contain correct structure (attribute, value, operator).

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to invoke the SearchTypes action.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/types-search"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsTypesSearchRequest | V2DomainsTypesSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchTypesOutput],
            error_mapper=search_types_error_mapper,
            request_options=request_options,
        )

    async def search_user_profiles(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSearchUserProfilesRequest | V2DomainsSearchUserProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchUserProfilesOutput, SearchUserProfilesErrorBody]:
        """Searches user profiles in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which you want to search user profiles.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/search-user-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSearchUserProfilesRequest | V2DomainsSearchUserProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchUserProfilesOutput],
            error_mapper=search_user_profiles_error_mapper,
            request_options=request_options,
        )

    async def start_notebook_export(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookExportsRequest | V2DomainsNotebookExportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNotebookExportOutput, StartNotebookExportErrorBody]:
        """Starts a notebook export in Amazon SageMaker Unified Studio. This operation exports a notebook to a specified
        file format and stores the output in Amazon Simple Storage Service.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to export the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-exports"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookExportsRequest | V2DomainsNotebookExportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNotebookExportOutput],
            error_mapper=start_notebook_export_error_mapper,
            request_options=request_options,
        )

    async def start_notebook_import(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookImportsRequest | V2DomainsNotebookImportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNotebookImportOutput, StartNotebookImportErrorBody]:
        """Starts a notebook import in Amazon SageMaker Unified Studio. This operation imports a notebook from an Amazon
        Simple Storage Service location into a project.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to import the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-imports"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookImportsRequest | V2DomainsNotebookImportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNotebookImportOutput],
            error_mapper=start_notebook_import_error_mapper,
            request_options=request_options,
        )

    async def start_notebook_sync(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookSyncsRequest | V2DomainsNotebookSyncsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNotebookSyncOutput, StartNotebookSyncErrorBody]:
        """Starts a notebook sync in Amazon SageMaker Unified Studio. This operation syncs a notebook from a Git
        repository into a project.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to sync the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-syncs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookSyncsRequest | V2DomainsNotebookSyncsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNotebookSyncOutput],
            error_mapper=start_notebook_sync_error_mapper,
            request_options=request_options,
        )

    async def stop_notebook_run(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsNotebookRunsStopRequest | V2DomainsNotebookRunsStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopNotebookRunOutput, StopNotebookRunErrorBody]:
        """Stops a running notebook run in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is
                stopped.
            identifier: The identifier of the notebook run to stop.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-runs/{identifier}/stop"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookRunsStopRequest | V2DomainsNotebookRunsStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopNotebookRunOutput],
            error_mapper=stop_notebook_run_error_mapper,
            request_options=request_options,
        )

    async def update_root_domain_unit_owner(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsRootDomainUnitOwnerRequest | V2DomainsRootDomainUnitOwnerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateRootDomainUnitOwnerErrorBody]:
        """Updates the owner of the root domain unit.

        Args:
            domain_identifier: The ID of the domain where the root domain unit owner is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/root-domain-unit-owner"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRootDomainUnitOwnerRequest | V2DomainsRootDomainUnitOwnerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_root_domain_unit_owner_error_mapper,
            request_options=request_options,
        )

    async def update_subscription_grant_status(
        self,
        domain_identifier: str,
        identifier: str,
        asset_identifier: str,
        *,
        body: (
            V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest
            | V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSubscriptionGrantStatusOutput, UpdateSubscriptionGrantStatusErrorBody]:
        """Updates the status of the specified subscription grant status in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription grant status is to
                be updated.
            identifier: The identifier of the subscription grant the status of which is to be updated.
            asset_identifier: The identifier of the asset the subscription grant status of which is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/subscription-grants/{identifier}/status/{assetIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("identifier", identifier),
                param[str]("assetIdentifier", asset_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest
                    | V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSubscriptionGrantStatusOutput],
            error_mapper=update_subscription_grant_status_error_mapper,
            request_options=request_options,
        )
