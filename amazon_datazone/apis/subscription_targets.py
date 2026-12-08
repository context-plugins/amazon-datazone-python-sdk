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
from ..errors.create_subscription_target_error import (
    CreateSubscriptionTargetErrorBody,
    create_subscription_target_error_mapper,
)
from ..errors.delete_subscription_target_error import (
    DeleteSubscriptionTargetErrorBody,
    delete_subscription_target_error_mapper,
)
from ..errors.get_subscription_target_error import GetSubscriptionTargetErrorBody, get_subscription_target_error_mapper
from ..errors.list_subscription_targets_error import (
    ListSubscriptionTargetsErrorBody,
    list_subscription_targets_error_mapper,
)
from ..errors.update_subscription_target_error import (
    UpdateSubscriptionTargetErrorBody,
    update_subscription_target_error_mapper,
)
from ..models.create_subscription_target_output import CreateSubscriptionTargetOutput
from ..models.enums.sort_by_amazon_data_zone_notebooks_api import SortByAmazonDataZoneNotebooksApiOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.get_subscription_target_output import GetSubscriptionTargetOutput
from ..models.list_subscription_targets_output import ListSubscriptionTargetsOutput
from ..models.update_subscription_target_output import UpdateSubscriptionTargetOutput
from ..models.v2_domains_environments_subscription_targets_identifier_request import (
    V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest,
    V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict,
)
from ..models.v2_domains_environments_subscription_targets_request import (
    V2DomainsEnvironmentsSubscriptionTargetsRequest,
    V2DomainsEnvironmentsSubscriptionTargetsRequestDict,
)
from ..server.server import Server


class SubscriptionTargets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubscriptionTargetsWithRawResponse(client, server, auth)

    def create_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsSubscriptionTargetsRequest | V2DomainsEnvironmentsSubscriptionTargetsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionTargetOutput:
        """Creates a subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which subscription target is created.
            environment_identifier: The ID of the environment in which subscription target is created.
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
            self._with_raw_response.create_subscription_target(
                domain_identifier, environment_identifier, body=body, request_options=request_options
            ),
        )

    def delete_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription target is deleted.
            environment_identifier: The ID of the Amazon DataZone environment in which the subscription target is
                deleted.
            identifier: The ID of the subscription target that is deleted.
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
            self._with_raw_response.delete_subscription_target(
                domain_identifier, environment_identifier, identifier, request_options=request_options
            ),
        )

    def get_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSubscriptionTargetOutput:
        """Gets the subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription target exists.
            environment_identifier: The ID of the environment associated with the subscription target.
            identifier: The ID of the subscription target.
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
            self._with_raw_response.get_subscription_target(
                domain_identifier, environment_identifier, identifier, request_options=request_options
            ),
        )

    def list_subscription_targets(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSubscriptionTargetsOutput:
        """Lists subscription targets in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain where you want to list subscription targets.
            environment_identifier: The identifier of the environment where you want to list subscription targets.
            sort_by: Specifies the way in which the results of this action are to be sorted.
            sort_order: Specifies the sort order for the results of this action.
            max_results: The maximum number of subscription targets to return in a single call to
                ListSubscriptionTargets. When the number of subscription targets to be listed is greater than the value
                of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListSubscriptionTargets to list the next set of subscription targets.
            next_token: When the number of subscription targets is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription targets, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionTargets to list the next set of subscription
                targets.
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
            self._with_raw_response.list_subscription_targets(
                domain_identifier,
                environment_identifier,
                sort_by=sort_by,
                sort_order=sort_order,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest
            | V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSubscriptionTargetOutput:
        """Updates the specified subscription target in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription target is to be
                updated.
            environment_identifier: The identifier of the environment in which a subscription target is to be updated.
            identifier: Identifier of the subscription target that is to be updated.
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
            self._with_raw_response.update_subscription_target(
                domain_identifier, environment_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SubscriptionTargetsWithRawResponse:
        return self._with_raw_response


class AsyncSubscriptionTargets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubscriptionTargetsWithRawResponse(client, server, auth)

    async def create_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsSubscriptionTargetsRequest | V2DomainsEnvironmentsSubscriptionTargetsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionTargetOutput:
        """Creates a subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which subscription target is created.
            environment_identifier: The ID of the environment in which subscription target is created.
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
            await self._with_raw_response.create_subscription_target(
                domain_identifier, environment_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription target is deleted.
            environment_identifier: The ID of the Amazon DataZone environment in which the subscription target is
                deleted.
            identifier: The ID of the subscription target that is deleted.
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
            await self._with_raw_response.delete_subscription_target(
                domain_identifier, environment_identifier, identifier, request_options=request_options
            ),
        )

    async def get_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSubscriptionTargetOutput:
        """Gets the subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription target exists.
            environment_identifier: The ID of the environment associated with the subscription target.
            identifier: The ID of the subscription target.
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
            await self._with_raw_response.get_subscription_target(
                domain_identifier, environment_identifier, identifier, request_options=request_options
            ),
        )

    async def list_subscription_targets(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSubscriptionTargetsOutput:
        """Lists subscription targets in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain where you want to list subscription targets.
            environment_identifier: The identifier of the environment where you want to list subscription targets.
            sort_by: Specifies the way in which the results of this action are to be sorted.
            sort_order: Specifies the sort order for the results of this action.
            max_results: The maximum number of subscription targets to return in a single call to
                ListSubscriptionTargets. When the number of subscription targets to be listed is greater than the value
                of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListSubscriptionTargets to list the next set of subscription targets.
            next_token: When the number of subscription targets is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription targets, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionTargets to list the next set of subscription
                targets.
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
            await self._with_raw_response.list_subscription_targets(
                domain_identifier,
                environment_identifier,
                sort_by=sort_by,
                sort_order=sort_order,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest
            | V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSubscriptionTargetOutput:
        """Updates the specified subscription target in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription target is to be
                updated.
            environment_identifier: The identifier of the environment in which a subscription target is to be updated.
            identifier: Identifier of the subscription target that is to be updated.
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
            await self._with_raw_response.update_subscription_target(
                domain_identifier, environment_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSubscriptionTargetsWithRawResponse:
        return self._with_raw_response


class SubscriptionTargetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsSubscriptionTargetsRequest | V2DomainsEnvironmentsSubscriptionTargetsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionTargetOutput, CreateSubscriptionTargetErrorBody]:
        """Creates a subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which subscription target is created.
            environment_identifier: The ID of the environment in which subscription target is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentsSubscriptionTargetsRequest
                    | V2DomainsEnvironmentsSubscriptionTargetsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSubscriptionTargetOutput],
            error_mapper=create_subscription_target_error_mapper,
            request_options=request_options,
        )

    def delete_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteSubscriptionTargetErrorBody]:
        """Deletes a subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription target is deleted.
            environment_identifier: The ID of the Amazon DataZone environment in which the subscription target is
                deleted.
            identifier: The ID of the subscription target that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_subscription_target_error_mapper,
            request_options=request_options,
        )

    def get_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSubscriptionTargetOutput, GetSubscriptionTargetErrorBody]:
        """Gets the subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription target exists.
            environment_identifier: The ID of the environment associated with the subscription target.
            identifier: The ID of the subscription target.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSubscriptionTargetOutput],
            error_mapper=get_subscription_target_error_mapper,
            request_options=request_options,
        )

    def list_subscription_targets(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionTargetsOutput, ListSubscriptionTargetsErrorBody]:
        """Lists subscription targets in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain where you want to list subscription targets.
            environment_identifier: The identifier of the environment where you want to list subscription targets.
            sort_by: Specifies the way in which the results of this action are to be sorted.
            sort_order: Specifies the sort order for the results of this action.
            max_results: The maximum number of subscription targets to return in a single call to
                ListSubscriptionTargets. When the number of subscription targets to be listed is greater than the value
                of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListSubscriptionTargets to list the next set of subscription targets.
            next_token: When the number of subscription targets is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription targets, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionTargets to list the next set of subscription
                targets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            query_params=[
                param[SortByAmazonDataZoneNotebooksApiOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSubscriptionTargetsOutput],
            error_mapper=list_subscription_targets_error_mapper,
            request_options=request_options,
        )

    def update_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest
            | V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSubscriptionTargetOutput, UpdateSubscriptionTargetErrorBody]:
        """Updates the specified subscription target in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription target is to be
                updated.
            environment_identifier: The identifier of the environment in which a subscription target is to be updated.
            identifier: Identifier of the subscription target that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest
                    | V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSubscriptionTargetOutput],
            error_mapper=update_subscription_target_error_mapper,
            request_options=request_options,
        )


class AsyncSubscriptionTargetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsSubscriptionTargetsRequest | V2DomainsEnvironmentsSubscriptionTargetsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionTargetOutput, CreateSubscriptionTargetErrorBody]:
        """Creates a subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which subscription target is created.
            environment_identifier: The ID of the environment in which subscription target is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentsSubscriptionTargetsRequest
                    | V2DomainsEnvironmentsSubscriptionTargetsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSubscriptionTargetOutput],
            error_mapper=create_subscription_target_error_mapper,
            request_options=request_options,
        )

    async def delete_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteSubscriptionTargetErrorBody]:
        """Deletes a subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription target is deleted.
            environment_identifier: The ID of the Amazon DataZone environment in which the subscription target is
                deleted.
            identifier: The ID of the subscription target that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_subscription_target_error_mapper,
            request_options=request_options,
        )

    async def get_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSubscriptionTargetOutput, GetSubscriptionTargetErrorBody]:
        """Gets the subscription target in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the subscription target exists.
            environment_identifier: The ID of the environment associated with the subscription target.
            identifier: The ID of the subscription target.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSubscriptionTargetOutput],
            error_mapper=get_subscription_target_error_mapper,
            request_options=request_options,
        )

    async def list_subscription_targets(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionTargetsOutput, ListSubscriptionTargetsErrorBody]:
        """Lists subscription targets in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain where you want to list subscription targets.
            environment_identifier: The identifier of the environment where you want to list subscription targets.
            sort_by: Specifies the way in which the results of this action are to be sorted.
            sort_order: Specifies the sort order for the results of this action.
            max_results: The maximum number of subscription targets to return in a single call to
                ListSubscriptionTargets. When the number of subscription targets to be listed is greater than the value
                of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListSubscriptionTargets to list the next set of subscription targets.
            next_token: When the number of subscription targets is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                subscription targets, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListSubscriptionTargets to list the next set of subscription
                targets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            query_params=[
                param[SortByAmazonDataZoneNotebooksApiOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSubscriptionTargetsOutput],
            error_mapper=list_subscription_targets_error_mapper,
            request_options=request_options,
        )

    async def update_subscription_target(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest
            | V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSubscriptionTargetOutput, UpdateSubscriptionTargetErrorBody]:
        """Updates the specified subscription target in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a subscription target is to be
                updated.
            environment_identifier: The identifier of the environment in which a subscription target is to be updated.
            identifier: Identifier of the subscription target that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest
                    | V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSubscriptionTargetOutput],
            error_mapper=update_subscription_target_error_mapper,
            request_options=request_options,
        )
