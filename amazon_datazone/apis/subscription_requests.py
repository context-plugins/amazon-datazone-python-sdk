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
from ..errors.create_subscription_request_error import (
    CreateSubscriptionRequestErrorBody,
    create_subscription_request_error_mapper,
)
from ..errors.delete_subscription_request_error import (
    DeleteSubscriptionRequestErrorBody,
    delete_subscription_request_error_mapper,
)
from ..errors.get_subscription_request_details_error import (
    GetSubscriptionRequestDetailsErrorBody,
    get_subscription_request_details_error_mapper,
)
from ..errors.list_subscription_requests_error import (
    ListSubscriptionRequestsErrorBody,
    list_subscription_requests_error_mapper,
)
from ..errors.update_subscription_request_error import (
    UpdateSubscriptionRequestErrorBody,
    update_subscription_request_error_mapper,
)
from ..models.create_subscription_request_output import CreateSubscriptionRequestOutput
from ..models.enums.sort_by_amazon_data_zone_notebooks_api import SortByAmazonDataZoneNotebooksApiOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_list_subscription_requests import StatusListSubscriptionRequestsOrStr
from ..models.get_subscription_request_details_output import GetSubscriptionRequestDetailsOutput
from ..models.list_subscription_requests_output import ListSubscriptionRequestsOutput
from ..models.update_subscription_request_output import UpdateSubscriptionRequestOutput
from ..models.v2_domains_subscription_requests_request import (
    V2DomainsSubscriptionRequestsRequest,
    V2DomainsSubscriptionRequestsRequestDict,
)
from ..models.v2_domains_subscription_requests_request_update_subscription_request import (
    V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest,
    V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict,
)
from ..server.server import Server


class SubscriptionRequests:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubscriptionRequestsWithRawResponse(client, server, auth)

    def create_subscription_request(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionRequestOutput:
        """Creates a subscription request in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription request is created.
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
            self._with_raw_response.create_subscription_request(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    def delete_subscription_request(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a subscription request in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription request is deleted.
            identifier: The ID of the subscription request that is deleted.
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
            self._with_raw_response.delete_subscription_request(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def get_subscription_request_details(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSubscriptionRequestDetailsOutput:
        """Gets the details of the specified subscription request.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to get the subscription request
                details.
            identifier: The identifier of the subscription request the details of which to get.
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
            self._with_raw_response.get_subscription_request_details(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def list_subscription_requests(
        self,
        domain_identifier: str,
        *,
        status: StatusListSubscriptionRequestsOrStr | None = None,
        subscribed_listing_id: str | None = None,
        owning_project_id: str | None = None,
        owning_iam_principal_arn: str | None = None,
        approver_project_id: str | None = None,
        owning_user_id: str | None = None,
        owning_group_id: str | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSubscriptionRequestsOutput:
        """Lists Amazon DataZone subscription requests.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            status: Specifies the status of the subscription requests. This is not a required parameter, but if not
                specified, by default, Amazon DataZone returns only PENDING subscription requests.
            subscribed_listing_id: The identifier of the subscribed listing.
            owning_project_id: The identifier of the project for the subscription requests.
            owning_iam_principal_arn: The ARN of the owning IAM principal.
            approver_project_id: The identifier of the subscription request approver's project.
            owning_user_id: The ID of the owning user.
            owning_group_id: The ID of the owning group.
            sort_by: Specifies the way to sort the results of this action.
            sort_order: Specifies the sort order for the results of this action.
            max_results: The maximum number of subscription requests to return in a single call to
                ListSubscriptionRequests. When the number of subscription requests to be listed is greater than the
                value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListSubscriptionRequests to list the next set of subscription requests.
            next_token: When the number of subscription requests is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription requests, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionRequests to list the next set of subscription
                requests.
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
            self._with_raw_response.list_subscription_requests(
                domain_identifier,
                status=status,
                subscribed_listing_id=subscribed_listing_id,
                owning_project_id=owning_project_id,
                owning_iam_principal_arn=owning_iam_principal_arn,
                approver_project_id=approver_project_id,
                owning_user_id=owning_user_id,
                owning_group_id=owning_group_id,
                sort_by=sort_by,
                sort_order=sort_order,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest
            | V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSubscriptionRequestOutput:
        """Updates a specified subscription request in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription request is to be
                updated.
            identifier: The identifier of the subscription request that is to be updated.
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
            self._with_raw_response.update_subscription_request(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SubscriptionRequestsWithRawResponse:
        return self._with_raw_response


class AsyncSubscriptionRequests:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubscriptionRequestsWithRawResponse(client, server, auth)

    async def create_subscription_request(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionRequestOutput:
        """Creates a subscription request in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription request is created.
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
            await self._with_raw_response.create_subscription_request(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_subscription_request(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a subscription request in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription request is deleted.
            identifier: The ID of the subscription request that is deleted.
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
            await self._with_raw_response.delete_subscription_request(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_subscription_request_details(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSubscriptionRequestDetailsOutput:
        """Gets the details of the specified subscription request.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to get the subscription request
                details.
            identifier: The identifier of the subscription request the details of which to get.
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
            await self._with_raw_response.get_subscription_request_details(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_subscription_requests(
        self,
        domain_identifier: str,
        *,
        status: StatusListSubscriptionRequestsOrStr | None = None,
        subscribed_listing_id: str | None = None,
        owning_project_id: str | None = None,
        owning_iam_principal_arn: str | None = None,
        approver_project_id: str | None = None,
        owning_user_id: str | None = None,
        owning_group_id: str | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSubscriptionRequestsOutput:
        """Lists Amazon DataZone subscription requests.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            status: Specifies the status of the subscription requests. This is not a required parameter, but if not
                specified, by default, Amazon DataZone returns only PENDING subscription requests.
            subscribed_listing_id: The identifier of the subscribed listing.
            owning_project_id: The identifier of the project for the subscription requests.
            owning_iam_principal_arn: The ARN of the owning IAM principal.
            approver_project_id: The identifier of the subscription request approver's project.
            owning_user_id: The ID of the owning user.
            owning_group_id: The ID of the owning group.
            sort_by: Specifies the way to sort the results of this action.
            sort_order: Specifies the sort order for the results of this action.
            max_results: The maximum number of subscription requests to return in a single call to
                ListSubscriptionRequests. When the number of subscription requests to be listed is greater than the
                value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListSubscriptionRequests to list the next set of subscription requests.
            next_token: When the number of subscription requests is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription requests, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionRequests to list the next set of subscription
                requests.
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
            await self._with_raw_response.list_subscription_requests(
                domain_identifier,
                status=status,
                subscribed_listing_id=subscribed_listing_id,
                owning_project_id=owning_project_id,
                owning_iam_principal_arn=owning_iam_principal_arn,
                approver_project_id=approver_project_id,
                owning_user_id=owning_user_id,
                owning_group_id=owning_group_id,
                sort_by=sort_by,
                sort_order=sort_order,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest
            | V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSubscriptionRequestOutput:
        """Updates a specified subscription request in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription request is to be
                updated.
            identifier: The identifier of the subscription request that is to be updated.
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
            await self._with_raw_response.update_subscription_request(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSubscriptionRequestsWithRawResponse:
        return self._with_raw_response


class SubscriptionRequestsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_subscription_request(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionRequestOutput, CreateSubscriptionRequestErrorBody]:
        """Creates a subscription request in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription request is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSubscriptionRequestOutput],
            error_mapper=create_subscription_request_error_mapper,
            request_options=request_options,
        )

    def delete_subscription_request(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteSubscriptionRequestErrorBody]:
        """Deletes a subscription request in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription request is deleted.
            identifier: The ID of the subscription request that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_subscription_request_error_mapper,
            request_options=request_options,
        )

    def get_subscription_request_details(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSubscriptionRequestDetailsOutput, GetSubscriptionRequestDetailsErrorBody]:
        """Gets the details of the specified subscription request.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to get the subscription request
                details.
            identifier: The identifier of the subscription request the details of which to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSubscriptionRequestDetailsOutput],
            error_mapper=get_subscription_request_details_error_mapper,
            request_options=request_options,
        )

    def list_subscription_requests(
        self,
        domain_identifier: str,
        *,
        status: StatusListSubscriptionRequestsOrStr | None = None,
        subscribed_listing_id: str | None = None,
        owning_project_id: str | None = None,
        owning_iam_principal_arn: str | None = None,
        approver_project_id: str | None = None,
        owning_user_id: str | None = None,
        owning_group_id: str | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionRequestsOutput, ListSubscriptionRequestsErrorBody]:
        """Lists Amazon DataZone subscription requests.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            status: Specifies the status of the subscription requests. This is not a required parameter, but if not
                specified, by default, Amazon DataZone returns only PENDING subscription requests.
            subscribed_listing_id: The identifier of the subscribed listing.
            owning_project_id: The identifier of the project for the subscription requests.
            owning_iam_principal_arn: The ARN of the owning IAM principal.
            approver_project_id: The identifier of the subscription request approver's project.
            owning_user_id: The ID of the owning user.
            owning_group_id: The ID of the owning group.
            sort_by: Specifies the way to sort the results of this action.
            sort_order: Specifies the sort order for the results of this action.
            max_results: The maximum number of subscription requests to return in a single call to
                ListSubscriptionRequests. When the number of subscription requests to be listed is greater than the
                value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListSubscriptionRequests to list the next set of subscription requests.
            next_token: When the number of subscription requests is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription requests, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionRequests to list the next set of subscription
                requests.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[StatusListSubscriptionRequestsOrStr | None]("status", status),
                param[str | None]("subscribedListingId", subscribed_listing_id),
                param[str | None]("owningProjectId", owning_project_id),
                param[str | None]("owningIamPrincipalArn", owning_iam_principal_arn),
                param[str | None]("approverProjectId", approver_project_id),
                param[str | None]("owningUserId", owning_user_id),
                param[str | None]("owningGroupId", owning_group_id),
                param[SortByAmazonDataZoneNotebooksApiOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSubscriptionRequestsOutput],
            error_mapper=list_subscription_requests_error_mapper,
            request_options=request_options,
        )

    def update_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest
            | V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSubscriptionRequestOutput, UpdateSubscriptionRequestErrorBody]:
        """Updates a specified subscription request in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription request is to be
                updated.
            identifier: The identifier of the subscription request that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest
                    | V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSubscriptionRequestOutput],
            error_mapper=update_subscription_request_error_mapper,
            request_options=request_options,
        )


class AsyncSubscriptionRequestsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_subscription_request(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionRequestOutput, CreateSubscriptionRequestErrorBody]:
        """Creates a subscription request in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription request is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSubscriptionRequestOutput],
            error_mapper=create_subscription_request_error_mapper,
            request_options=request_options,
        )

    async def delete_subscription_request(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteSubscriptionRequestErrorBody]:
        """Deletes a subscription request in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription request is deleted.
            identifier: The ID of the subscription request that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_subscription_request_error_mapper,
            request_options=request_options,
        )

    async def get_subscription_request_details(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSubscriptionRequestDetailsOutput, GetSubscriptionRequestDetailsErrorBody]:
        """Gets the details of the specified subscription request.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to get the subscription request
                details.
            identifier: The identifier of the subscription request the details of which to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSubscriptionRequestDetailsOutput],
            error_mapper=get_subscription_request_details_error_mapper,
            request_options=request_options,
        )

    async def list_subscription_requests(
        self,
        domain_identifier: str,
        *,
        status: StatusListSubscriptionRequestsOrStr | None = None,
        subscribed_listing_id: str | None = None,
        owning_project_id: str | None = None,
        owning_iam_principal_arn: str | None = None,
        approver_project_id: str | None = None,
        owning_user_id: str | None = None,
        owning_group_id: str | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionRequestsOutput, ListSubscriptionRequestsErrorBody]:
        """Lists Amazon DataZone subscription requests.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            status: Specifies the status of the subscription requests. This is not a required parameter, but if not
                specified, by default, Amazon DataZone returns only PENDING subscription requests.
            subscribed_listing_id: The identifier of the subscribed listing.
            owning_project_id: The identifier of the project for the subscription requests.
            owning_iam_principal_arn: The ARN of the owning IAM principal.
            approver_project_id: The identifier of the subscription request approver's project.
            owning_user_id: The ID of the owning user.
            owning_group_id: The ID of the owning group.
            sort_by: Specifies the way to sort the results of this action.
            sort_order: Specifies the sort order for the results of this action.
            max_results: The maximum number of subscription requests to return in a single call to
                ListSubscriptionRequests. When the number of subscription requests to be listed is greater than the
                value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListSubscriptionRequests to list the next set of subscription requests.
            next_token: When the number of subscription requests is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription requests, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionRequests to list the next set of subscription
                requests.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[StatusListSubscriptionRequestsOrStr | None]("status", status),
                param[str | None]("subscribedListingId", subscribed_listing_id),
                param[str | None]("owningProjectId", owning_project_id),
                param[str | None]("owningIamPrincipalArn", owning_iam_principal_arn),
                param[str | None]("approverProjectId", approver_project_id),
                param[str | None]("owningUserId", owning_user_id),
                param[str | None]("owningGroupId", owning_group_id),
                param[SortByAmazonDataZoneNotebooksApiOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSubscriptionRequestsOutput],
            error_mapper=list_subscription_requests_error_mapper,
            request_options=request_options,
        )

    async def update_subscription_request(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest
            | V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSubscriptionRequestOutput, UpdateSubscriptionRequestErrorBody]:
        """Updates a specified subscription request in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription request is to be
                updated.
            identifier: The identifier of the subscription request that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/subscription-requests/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest
                    | V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSubscriptionRequestOutput],
            error_mapper=update_subscription_request_error_mapper,
            request_options=request_options,
        )
