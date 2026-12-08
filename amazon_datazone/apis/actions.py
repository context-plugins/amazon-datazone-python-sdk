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
from ..errors.create_environment_action_error import (
    CreateEnvironmentActionErrorBody,
    create_environment_action_error_mapper,
)
from ..errors.delete_environment_action_error import (
    DeleteEnvironmentActionErrorBody,
    delete_environment_action_error_mapper,
)
from ..errors.get_environment_action_error import GetEnvironmentActionErrorBody, get_environment_action_error_mapper
from ..errors.list_environment_actions_error import (
    ListEnvironmentActionsErrorBody,
    list_environment_actions_error_mapper,
)
from ..errors.update_environment_action_error import (
    UpdateEnvironmentActionErrorBody,
    update_environment_action_error_mapper,
)
from ..models.create_environment_action_output import CreateEnvironmentActionOutput
from ..models.get_environment_action_output import GetEnvironmentActionOutput
from ..models.list_environment_actions_output import ListEnvironmentActionsOutput
from ..models.update_environment_action_output import UpdateEnvironmentActionOutput
from ..models.v2_domains_environments_actions_identifier_request import (
    V2DomainsEnvironmentsActionsIdentifierRequest,
    V2DomainsEnvironmentsActionsIdentifierRequestDict,
)
from ..models.v2_domains_environments_actions_request import (
    V2DomainsEnvironmentsActionsRequest,
    V2DomainsEnvironmentsActionsRequestDict,
)
from ..server.server import Server


class Actions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ActionsWithRawResponse(client, server, auth)

    def create_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        body: V2DomainsEnvironmentsActionsRequest | V2DomainsEnvironmentsActionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentActionOutput:
        """Creates an action for the environment, for example, creates a console link for an analytics tool that is
        available in this environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment action is created.
            environment_identifier: The ID of the environment in which the environment action is created.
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
            self._with_raw_response.create_environment_action(
                domain_identifier, environment_identifier, body=body, request_options=request_options
            ),
        )

    def delete_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an action for the environment, for example, deletes a console link for an analytics tool that is
        available in this environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which an environment action is deleted.
            environment_identifier: The ID of the environment where an environment action is deleted.
            identifier: The ID of the environment action that is deleted.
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
            self._with_raw_response.delete_environment_action(
                domain_identifier, environment_identifier, identifier, request_options=request_options
            ),
        )

    def get_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEnvironmentActionOutput:
        """Gets the specified environment action.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the GetEnvironmentAction API is invoked.
            environment_identifier: The environment ID of the environment action.
            identifier: The ID of the environment action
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
            self._with_raw_response.get_environment_action(
                domain_identifier, environment_identifier, identifier, request_options=request_options
            ),
        )

    def list_environment_actions(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEnvironmentActionsOutput:
        """Lists existing environment actions.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment actions are listed.
            environment_identifier: The ID of the envrironment whose environment actions are listed.
            next_token: When the number of environment actions is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                environment actions, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListEnvironmentActions to list the next set of environment
                actions.
            max_results: The maximum number of environment actions to return in a single call to ListEnvironmentActions.
                When the number of environment actions to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListEnvironmentActions to
                list the next set of environment actions.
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
            self._with_raw_response.list_environment_actions(
                domain_identifier,
                environment_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsActionsIdentifierRequest | V2DomainsEnvironmentsActionsIdentifierRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentActionOutput:
        """Updates an environment action.

        Args:
            domain_identifier: The domain ID of the environment action.
            environment_identifier: The environment ID of the environment action.
            identifier: The ID of the environment action.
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
            self._with_raw_response.update_environment_action(
                domain_identifier, environment_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ActionsWithRawResponse:
        return self._with_raw_response


class AsyncActions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncActionsWithRawResponse(client, server, auth)

    async def create_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        body: V2DomainsEnvironmentsActionsRequest | V2DomainsEnvironmentsActionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentActionOutput:
        """Creates an action for the environment, for example, creates a console link for an analytics tool that is
        available in this environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment action is created.
            environment_identifier: The ID of the environment in which the environment action is created.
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
            await self._with_raw_response.create_environment_action(
                domain_identifier, environment_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an action for the environment, for example, deletes a console link for an analytics tool that is
        available in this environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which an environment action is deleted.
            environment_identifier: The ID of the environment where an environment action is deleted.
            identifier: The ID of the environment action that is deleted.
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
            await self._with_raw_response.delete_environment_action(
                domain_identifier, environment_identifier, identifier, request_options=request_options
            ),
        )

    async def get_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEnvironmentActionOutput:
        """Gets the specified environment action.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the GetEnvironmentAction API is invoked.
            environment_identifier: The environment ID of the environment action.
            identifier: The ID of the environment action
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
            await self._with_raw_response.get_environment_action(
                domain_identifier, environment_identifier, identifier, request_options=request_options
            ),
        )

    async def list_environment_actions(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEnvironmentActionsOutput:
        """Lists existing environment actions.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment actions are listed.
            environment_identifier: The ID of the envrironment whose environment actions are listed.
            next_token: When the number of environment actions is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                environment actions, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListEnvironmentActions to list the next set of environment
                actions.
            max_results: The maximum number of environment actions to return in a single call to ListEnvironmentActions.
                When the number of environment actions to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListEnvironmentActions to
                list the next set of environment actions.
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
            await self._with_raw_response.list_environment_actions(
                domain_identifier,
                environment_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsActionsIdentifierRequest | V2DomainsEnvironmentsActionsIdentifierRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentActionOutput:
        """Updates an environment action.

        Args:
            domain_identifier: The domain ID of the environment action.
            environment_identifier: The environment ID of the environment action.
            identifier: The ID of the environment action.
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
            await self._with_raw_response.update_environment_action(
                domain_identifier, environment_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncActionsWithRawResponse:
        return self._with_raw_response


class ActionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        body: V2DomainsEnvironmentsActionsRequest | V2DomainsEnvironmentsActionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentActionOutput, CreateEnvironmentActionErrorBody]:
        """Creates an action for the environment, for example, creates a console link for an analytics tool that is
        available in this environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment action is created.
            environment_identifier: The ID of the environment in which the environment action is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsEnvironmentsActionsRequest | V2DomainsEnvironmentsActionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEnvironmentActionOutput],
            error_mapper=create_environment_action_error_mapper,
            request_options=request_options,
        )

    def delete_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteEnvironmentActionErrorBody]:
        """Deletes an action for the environment, for example, deletes a console link for an analytics tool that is
        available in this environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which an environment action is deleted.
            environment_identifier: The ID of the environment where an environment action is deleted.
            identifier: The ID of the environment action that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_environment_action_error_mapper,
            request_options=request_options,
        )

    def get_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnvironmentActionOutput, GetEnvironmentActionErrorBody]:
        """Gets the specified environment action.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the GetEnvironmentAction API is invoked.
            environment_identifier: The environment ID of the environment action.
            identifier: The ID of the environment action
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnvironmentActionOutput],
            error_mapper=get_environment_action_error_mapper,
            request_options=request_options,
        )

    def list_environment_actions(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentActionsOutput, ListEnvironmentActionsErrorBody]:
        """Lists existing environment actions.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment actions are listed.
            environment_identifier: The ID of the envrironment whose environment actions are listed.
            next_token: When the number of environment actions is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                environment actions, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListEnvironmentActions to list the next set of environment
                actions.
            max_results: The maximum number of environment actions to return in a single call to ListEnvironmentActions.
                When the number of environment actions to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListEnvironmentActions to
                list the next set of environment actions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnvironmentActionsOutput],
            error_mapper=list_environment_actions_error_mapper,
            request_options=request_options,
        )

    def update_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsActionsIdentifierRequest | V2DomainsEnvironmentsActionsIdentifierRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentActionOutput, UpdateEnvironmentActionErrorBody]:
        """Updates an environment action.

        Args:
            domain_identifier: The domain ID of the environment action.
            environment_identifier: The environment ID of the environment action.
            identifier: The ID of the environment action.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsEnvironmentsActionsIdentifierRequest | V2DomainsEnvironmentsActionsIdentifierRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEnvironmentActionOutput],
            error_mapper=update_environment_action_error_mapper,
            request_options=request_options,
        )


class AsyncActionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        body: V2DomainsEnvironmentsActionsRequest | V2DomainsEnvironmentsActionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentActionOutput, CreateEnvironmentActionErrorBody]:
        """Creates an action for the environment, for example, creates a console link for an analytics tool that is
        available in this environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment action is created.
            environment_identifier: The ID of the environment in which the environment action is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsEnvironmentsActionsRequest | V2DomainsEnvironmentsActionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEnvironmentActionOutput],
            error_mapper=create_environment_action_error_mapper,
            request_options=request_options,
        )

    async def delete_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteEnvironmentActionErrorBody]:
        """Deletes an action for the environment, for example, deletes a console link for an analytics tool that is
        available in this environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which an environment action is deleted.
            environment_identifier: The ID of the environment where an environment action is deleted.
            identifier: The ID of the environment action that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_environment_action_error_mapper,
            request_options=request_options,
        )

    async def get_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnvironmentActionOutput, GetEnvironmentActionErrorBody]:
        """Gets the specified environment action.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the GetEnvironmentAction API is invoked.
            environment_identifier: The environment ID of the environment action.
            identifier: The ID of the environment action
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnvironmentActionOutput],
            error_mapper=get_environment_action_error_mapper,
            request_options=request_options,
        )

    async def list_environment_actions(
        self,
        domain_identifier: str,
        environment_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentActionsOutput, ListEnvironmentActionsErrorBody]:
        """Lists existing environment actions.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment actions are listed.
            environment_identifier: The ID of the envrironment whose environment actions are listed.
            next_token: When the number of environment actions is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                environment actions, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListEnvironmentActions to list the next set of environment
                actions.
            max_results: The maximum number of environment actions to return in a single call to ListEnvironmentActions.
                When the number of environment actions to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListEnvironmentActions to
                list the next set of environment actions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnvironmentActionsOutput],
            error_mapper=list_environment_actions_error_mapper,
            request_options=request_options,
        )

    async def update_environment_action(
        self,
        domain_identifier: str,
        environment_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsActionsIdentifierRequest | V2DomainsEnvironmentsActionsIdentifierRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentActionOutput, UpdateEnvironmentActionErrorBody]:
        """Updates an environment action.

        Args:
            domain_identifier: The domain ID of the environment action.
            environment_identifier: The environment ID of the environment action.
            identifier: The ID of the environment action.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentIdentifier", environment_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsEnvironmentsActionsIdentifierRequest | V2DomainsEnvironmentsActionsIdentifierRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEnvironmentActionOutput],
            error_mapper=update_environment_action_error_mapper,
            request_options=request_options,
        )
