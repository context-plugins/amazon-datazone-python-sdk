from __future__ import annotations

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
from ..errors.create_subscription_grant_error import (
    CreateSubscriptionGrantErrorBody,
    create_subscription_grant_error_mapper,
)
from ..errors.delete_subscription_grant_error import (
    DeleteSubscriptionGrantErrorBody,
    delete_subscription_grant_error_mapper,
)
from ..errors.get_subscription_grant_error import GetSubscriptionGrantErrorBody, get_subscription_grant_error_mapper
from ..errors.list_subscription_grants_error import (
    ListSubscriptionGrantsErrorBody,
    list_subscription_grants_error_mapper,
)
from ..models.create_subscription_grant_output import CreateSubscriptionGrantOutput
from ..models.delete_subscription_grant_output import DeleteSubscriptionGrantOutput
from ..models.enums.sort_by_amazon_data_zone_notebooks_api import SortByAmazonDataZoneNotebooksApiOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.get_subscription_grant_output import GetSubscriptionGrantOutput
from ..models.list_subscription_grants_output import ListSubscriptionGrantsOutput
from ..models.v2_domains_subscription_grants_request import (
    V2DomainsSubscriptionGrantsRequest,
    V2DomainsSubscriptionGrantsRequestDict,
)
from ..server.server import Server


class SubscriptionGrants:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubscriptionGrantsWithRawResponse(client, server, auth)

    def create_subscription_grant(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSubscriptionGrantsRequest | V2DomainsSubscriptionGrantsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionGrantOutput:
        """Creates a subsscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription grant is created.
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
            self._with_raw_response.create_subscription_grant(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    def delete_subscription_grant(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteSubscriptionGrantOutput:
        """Deletes and subscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the subscription grant is deleted.
            identifier: The ID of the subscription grant that is deleted.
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
            self._with_raw_response.delete_subscription_grant(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def get_subscription_grant(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSubscriptionGrantOutput:
        """Gets the subscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription grant exists.
            identifier: The ID of the subscription grant.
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
            self._with_raw_response.get_subscription_grant(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def list_subscription_grants(
        self,
        domain_identifier: str,
        *,
        environment_id: str | None = None,
        subscription_target_id: str | None = None,
        subscribed_listing_id: str | None = None,
        subscription_id: str | None = None,
        owning_project_id: str | None = None,
        owning_iam_principal_arn: str | None = None,
        owning_user_id: str | None = None,
        owning_group_id: str | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSubscriptionGrantsOutput:
        """Lists subscription grants.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            environment_id: The identifier of the Amazon DataZone environment.
            subscription_target_id: The identifier of the subscription target.
            subscribed_listing_id: The identifier of the subscribed listing.
            subscription_id: The identifier of the subscription.
            owning_project_id: The ID of the owning project of the subscription grants.
            owning_iam_principal_arn: The ARN of the owning IAM principal.
            owning_user_id: The ID of the owning user.
            owning_group_id: The ID of the owning group.
            sort_by: Specifies the way of sorting the results of this action.
            sort_order: Specifies the sort order of this action.
            max_results: The maximum number of subscription grants to return in a single call to ListSubscriptionGrants.
                When the number of subscription grants to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListSubscriptionGrants to
                list the next set of subscription grants.
            next_token: When the number of subscription grants is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription grants, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionGrants to list the next set of subscription
                grants.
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
            self._with_raw_response.list_subscription_grants(
                domain_identifier,
                environment_id=environment_id,
                subscription_target_id=subscription_target_id,
                subscribed_listing_id=subscribed_listing_id,
                subscription_id=subscription_id,
                owning_project_id=owning_project_id,
                owning_iam_principal_arn=owning_iam_principal_arn,
                owning_user_id=owning_user_id,
                owning_group_id=owning_group_id,
                sort_by=sort_by,
                sort_order=sort_order,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> SubscriptionGrantsWithRawResponse:
        return self._with_raw_response


class AsyncSubscriptionGrants:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubscriptionGrantsWithRawResponse(client, server, auth)

    async def create_subscription_grant(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSubscriptionGrantsRequest | V2DomainsSubscriptionGrantsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionGrantOutput:
        """Creates a subsscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription grant is created.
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
            await self._with_raw_response.create_subscription_grant(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_subscription_grant(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteSubscriptionGrantOutput:
        """Deletes and subscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the subscription grant is deleted.
            identifier: The ID of the subscription grant that is deleted.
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
            await self._with_raw_response.delete_subscription_grant(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_subscription_grant(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSubscriptionGrantOutput:
        """Gets the subscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription grant exists.
            identifier: The ID of the subscription grant.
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
            await self._with_raw_response.get_subscription_grant(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_subscription_grants(
        self,
        domain_identifier: str,
        *,
        environment_id: str | None = None,
        subscription_target_id: str | None = None,
        subscribed_listing_id: str | None = None,
        subscription_id: str | None = None,
        owning_project_id: str | None = None,
        owning_iam_principal_arn: str | None = None,
        owning_user_id: str | None = None,
        owning_group_id: str | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSubscriptionGrantsOutput:
        """Lists subscription grants.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            environment_id: The identifier of the Amazon DataZone environment.
            subscription_target_id: The identifier of the subscription target.
            subscribed_listing_id: The identifier of the subscribed listing.
            subscription_id: The identifier of the subscription.
            owning_project_id: The ID of the owning project of the subscription grants.
            owning_iam_principal_arn: The ARN of the owning IAM principal.
            owning_user_id: The ID of the owning user.
            owning_group_id: The ID of the owning group.
            sort_by: Specifies the way of sorting the results of this action.
            sort_order: Specifies the sort order of this action.
            max_results: The maximum number of subscription grants to return in a single call to ListSubscriptionGrants.
                When the number of subscription grants to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListSubscriptionGrants to
                list the next set of subscription grants.
            next_token: When the number of subscription grants is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription grants, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionGrants to list the next set of subscription
                grants.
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
            await self._with_raw_response.list_subscription_grants(
                domain_identifier,
                environment_id=environment_id,
                subscription_target_id=subscription_target_id,
                subscribed_listing_id=subscribed_listing_id,
                subscription_id=subscription_id,
                owning_project_id=owning_project_id,
                owning_iam_principal_arn=owning_iam_principal_arn,
                owning_user_id=owning_user_id,
                owning_group_id=owning_group_id,
                sort_by=sort_by,
                sort_order=sort_order,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSubscriptionGrantsWithRawResponse:
        return self._with_raw_response


class SubscriptionGrantsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_subscription_grant(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSubscriptionGrantsRequest | V2DomainsSubscriptionGrantsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionGrantOutput, CreateSubscriptionGrantErrorBody]:
        """Creates a subsscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription grant is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-grants"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSubscriptionGrantsRequest | V2DomainsSubscriptionGrantsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSubscriptionGrantOutput],
            error_mapper=create_subscription_grant_error_mapper,
            request_options=request_options,
        )

    def delete_subscription_grant(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSubscriptionGrantOutput, DeleteSubscriptionGrantErrorBody]:
        """Deletes and subscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the subscription grant is deleted.
            identifier: The ID of the subscription grant that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-grants/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteSubscriptionGrantOutput],
            error_mapper=delete_subscription_grant_error_mapper,
            request_options=request_options,
        )

    def get_subscription_grant(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSubscriptionGrantOutput, GetSubscriptionGrantErrorBody]:
        """Gets the subscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription grant exists.
            identifier: The ID of the subscription grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-grants/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSubscriptionGrantOutput],
            error_mapper=get_subscription_grant_error_mapper,
            request_options=request_options,
        )

    def list_subscription_grants(
        self,
        domain_identifier: str,
        *,
        environment_id: str | None = None,
        subscription_target_id: str | None = None,
        subscribed_listing_id: str | None = None,
        subscription_id: str | None = None,
        owning_project_id: str | None = None,
        owning_iam_principal_arn: str | None = None,
        owning_user_id: str | None = None,
        owning_group_id: str | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionGrantsOutput, ListSubscriptionGrantsErrorBody]:
        """Lists subscription grants.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            environment_id: The identifier of the Amazon DataZone environment.
            subscription_target_id: The identifier of the subscription target.
            subscribed_listing_id: The identifier of the subscribed listing.
            subscription_id: The identifier of the subscription.
            owning_project_id: The ID of the owning project of the subscription grants.
            owning_iam_principal_arn: The ARN of the owning IAM principal.
            owning_user_id: The ID of the owning user.
            owning_group_id: The ID of the owning group.
            sort_by: Specifies the way of sorting the results of this action.
            sort_order: Specifies the sort order of this action.
            max_results: The maximum number of subscription grants to return in a single call to ListSubscriptionGrants.
                When the number of subscription grants to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListSubscriptionGrants to
                list the next set of subscription grants.
            next_token: When the number of subscription grants is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription grants, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionGrants to list the next set of subscription
                grants.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-grants"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("environmentId", environment_id),
                param[str | None]("subscriptionTargetId", subscription_target_id),
                param[str | None]("subscribedListingId", subscribed_listing_id),
                param[str | None]("subscriptionId", subscription_id),
                param[str | None]("owningProjectId", owning_project_id),
                param[str | None]("owningIamPrincipalArn", owning_iam_principal_arn),
                param[str | None]("owningUserId", owning_user_id),
                param[str | None]("owningGroupId", owning_group_id),
                param[SortByAmazonDataZoneNotebooksApiOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSubscriptionGrantsOutput],
            error_mapper=list_subscription_grants_error_mapper,
            request_options=request_options,
        )


class AsyncSubscriptionGrantsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_subscription_grant(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSubscriptionGrantsRequest | V2DomainsSubscriptionGrantsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionGrantOutput, CreateSubscriptionGrantErrorBody]:
        """Creates a subsscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription grant is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-grants"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSubscriptionGrantsRequest | V2DomainsSubscriptionGrantsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSubscriptionGrantOutput],
            error_mapper=create_subscription_grant_error_mapper,
            request_options=request_options,
        )

    async def delete_subscription_grant(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSubscriptionGrantOutput, DeleteSubscriptionGrantErrorBody]:
        """Deletes and subscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the subscription grant is deleted.
            identifier: The ID of the subscription grant that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-grants/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteSubscriptionGrantOutput],
            error_mapper=delete_subscription_grant_error_mapper,
            request_options=request_options,
        )

    async def get_subscription_grant(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSubscriptionGrantOutput, GetSubscriptionGrantErrorBody]:
        """Gets the subscription grant in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription grant exists.
            identifier: The ID of the subscription grant.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-grants/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSubscriptionGrantOutput],
            error_mapper=get_subscription_grant_error_mapper,
            request_options=request_options,
        )

    async def list_subscription_grants(
        self,
        domain_identifier: str,
        *,
        environment_id: str | None = None,
        subscription_target_id: str | None = None,
        subscribed_listing_id: str | None = None,
        subscription_id: str | None = None,
        owning_project_id: str | None = None,
        owning_iam_principal_arn: str | None = None,
        owning_user_id: str | None = None,
        owning_group_id: str | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionGrantsOutput, ListSubscriptionGrantsErrorBody]:
        """Lists subscription grants.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            environment_id: The identifier of the Amazon DataZone environment.
            subscription_target_id: The identifier of the subscription target.
            subscribed_listing_id: The identifier of the subscribed listing.
            subscription_id: The identifier of the subscription.
            owning_project_id: The ID of the owning project of the subscription grants.
            owning_iam_principal_arn: The ARN of the owning IAM principal.
            owning_user_id: The ID of the owning user.
            owning_group_id: The ID of the owning group.
            sort_by: Specifies the way of sorting the results of this action.
            sort_order: Specifies the sort order of this action.
            max_results: The maximum number of subscription grants to return in a single call to ListSubscriptionGrants.
                When the number of subscription grants to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListSubscriptionGrants to
                list the next set of subscription grants.
            next_token: When the number of subscription grants is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription grants, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionGrants to list the next set of subscription
                grants.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-grants"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("environmentId", environment_id),
                param[str | None]("subscriptionTargetId", subscription_target_id),
                param[str | None]("subscribedListingId", subscribed_listing_id),
                param[str | None]("subscriptionId", subscription_id),
                param[str | None]("owningProjectId", owning_project_id),
                param[str | None]("owningIamPrincipalArn", owning_iam_principal_arn),
                param[str | None]("owningUserId", owning_user_id),
                param[str | None]("owningGroupId", owning_group_id),
                param[SortByAmazonDataZoneNotebooksApiOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSubscriptionGrantsOutput],
            error_mapper=list_subscription_grants_error_mapper,
            request_options=request_options,
        )
