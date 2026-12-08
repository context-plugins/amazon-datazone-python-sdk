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
from ..errors.create_environment_error import CreateEnvironmentErrorBody, create_environment_error_mapper
from ..errors.delete_environment_error import DeleteEnvironmentErrorBody, delete_environment_error_mapper
from ..errors.get_environment_error import GetEnvironmentErrorBody, get_environment_error_mapper
from ..errors.list_environments_error import ListEnvironmentsErrorBody, list_environments_error_mapper
from ..errors.update_environment_error import UpdateEnvironmentErrorBody, update_environment_error_mapper
from ..models.create_environment_output import CreateEnvironmentOutput
from ..models.enums.status_list_environments import StatusListEnvironmentsOrStr
from ..models.get_environment_output import GetEnvironmentOutput
from ..models.list_environments_output import ListEnvironmentsOutput
from ..models.update_environment_output import UpdateEnvironmentOutput
from ..models.v2_domains_environments_request import V2DomainsEnvironmentsRequest, V2DomainsEnvironmentsRequestDict
from ..models.v2_domains_environments_request_update_environment import (
    V2DomainsEnvironmentsRequestUpdateEnvironment,
    V2DomainsEnvironmentsRequestUpdateEnvironmentDict,
)
from ..server.server import Server


class Environments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnvironmentsWithRawResponse(client, server, auth)

    def create_environment(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentsRequest | V2DomainsEnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentOutput:
        """Create an Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the environment is created.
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
            self._with_raw_response.create_environment(domain_identifier, body=body, request_options=request_options)
        )

    def delete_environment(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an environment in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment is deleted.
            identifier: The identifier of the environment that is to be deleted.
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
            self._with_raw_response.delete_environment(domain_identifier, identifier, request_options=request_options)
        )

    def get_environment(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEnvironmentOutput:
        """Gets an Amazon DataZone environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the environment exists.
            identifier: The ID of the Amazon DataZone environment.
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
            self._with_raw_response.get_environment(domain_identifier, identifier, request_options=request_options)
        )

    def list_environments(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        aws_account_id: str | None = None,
        status: StatusListEnvironmentsOrStr | None = None,
        aws_account_region: str | None = None,
        environment_profile_identifier: str | None = None,
        environment_blueprint_identifier: str | None = None,
        provider: str | None = None,
        name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEnvironmentsOutput:
        """Lists Amazon DataZone environments.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            project_identifier: The identifier of the Amazon DataZone project.
            aws_account_id: The identifier of the Amazon Web Services account where you want to list environments.
            status: The status of the environments that you want to list.
            aws_account_region: The Amazon Web Services region where you want to list environments.
            environment_profile_identifier: The identifier of the environment profile.
            environment_blueprint_identifier: The identifier of the Amazon DataZone blueprint.
            provider: The provider of the environment.
            name: The name of the environment.
            max_results: The maximum number of environments to return in a single call to ListEnvironments. When the
                number of environments to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListEnvironments to list the next set of
                environments.
            next_token: When the number of environments is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of environments, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListEnvironments to list the next set of environments.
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
            self._with_raw_response.list_environments(
                domain_identifier,
                project_identifier,
                aws_account_id=aws_account_id,
                status=status,
                aws_account_region=aws_account_region,
                environment_profile_identifier=environment_profile_identifier,
                environment_blueprint_identifier=environment_blueprint_identifier,
                provider=provider,
                name=name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_environment(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsRequestUpdateEnvironment | V2DomainsEnvironmentsRequestUpdateEnvironmentDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentOutput:
        """Updates the specified environment in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the domain in which the environment is to be updated.
            identifier: The identifier of the environment that is to be updated.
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
            self._with_raw_response.update_environment(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EnvironmentsWithRawResponse:
        return self._with_raw_response


class AsyncEnvironments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnvironmentsWithRawResponse(client, server, auth)

    async def create_environment(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentsRequest | V2DomainsEnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentOutput:
        """Create an Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the environment is created.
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
            await self._with_raw_response.create_environment(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_environment(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an environment in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment is deleted.
            identifier: The identifier of the environment that is to be deleted.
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
            await self._with_raw_response.delete_environment(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_environment(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEnvironmentOutput:
        """Gets an Amazon DataZone environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the environment exists.
            identifier: The ID of the Amazon DataZone environment.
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
            await self._with_raw_response.get_environment(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_environments(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        aws_account_id: str | None = None,
        status: StatusListEnvironmentsOrStr | None = None,
        aws_account_region: str | None = None,
        environment_profile_identifier: str | None = None,
        environment_blueprint_identifier: str | None = None,
        provider: str | None = None,
        name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEnvironmentsOutput:
        """Lists Amazon DataZone environments.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            project_identifier: The identifier of the Amazon DataZone project.
            aws_account_id: The identifier of the Amazon Web Services account where you want to list environments.
            status: The status of the environments that you want to list.
            aws_account_region: The Amazon Web Services region where you want to list environments.
            environment_profile_identifier: The identifier of the environment profile.
            environment_blueprint_identifier: The identifier of the Amazon DataZone blueprint.
            provider: The provider of the environment.
            name: The name of the environment.
            max_results: The maximum number of environments to return in a single call to ListEnvironments. When the
                number of environments to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListEnvironments to list the next set of
                environments.
            next_token: When the number of environments is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of environments, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListEnvironments to list the next set of environments.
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
            await self._with_raw_response.list_environments(
                domain_identifier,
                project_identifier,
                aws_account_id=aws_account_id,
                status=status,
                aws_account_region=aws_account_region,
                environment_profile_identifier=environment_profile_identifier,
                environment_blueprint_identifier=environment_blueprint_identifier,
                provider=provider,
                name=name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_environment(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsRequestUpdateEnvironment | V2DomainsEnvironmentsRequestUpdateEnvironmentDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentOutput:
        """Updates the specified environment in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the domain in which the environment is to be updated.
            identifier: The identifier of the environment that is to be updated.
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
            await self._with_raw_response.update_environment(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEnvironmentsWithRawResponse:
        return self._with_raw_response


class EnvironmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_environment(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentsRequest | V2DomainsEnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentOutput, CreateEnvironmentErrorBody]:
        """Create an Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the environment is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsEnvironmentsRequest | V2DomainsEnvironmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEnvironmentOutput],
            error_mapper=create_environment_error_mapper,
            request_options=request_options,
        )

    def delete_environment(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteEnvironmentErrorBody]:
        """Deletes an environment in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment is deleted.
            identifier: The identifier of the environment that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_environment_error_mapper,
            request_options=request_options,
        )

    def get_environment(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEnvironmentOutput, GetEnvironmentErrorBody]:
        """Gets an Amazon DataZone environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the environment exists.
            identifier: The ID of the Amazon DataZone environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnvironmentOutput],
            error_mapper=get_environment_error_mapper,
            request_options=request_options,
        )

    def list_environments(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        aws_account_id: str | None = None,
        status: StatusListEnvironmentsOrStr | None = None,
        aws_account_region: str | None = None,
        environment_profile_identifier: str | None = None,
        environment_blueprint_identifier: str | None = None,
        provider: str | None = None,
        name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentsOutput, ListEnvironmentsErrorBody]:
        """Lists Amazon DataZone environments.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            project_identifier: The identifier of the Amazon DataZone project.
            aws_account_id: The identifier of the Amazon Web Services account where you want to list environments.
            status: The status of the environments that you want to list.
            aws_account_region: The Amazon Web Services region where you want to list environments.
            environment_profile_identifier: The identifier of the environment profile.
            environment_blueprint_identifier: The identifier of the Amazon DataZone blueprint.
            provider: The provider of the environment.
            name: The name of the environment.
            max_results: The maximum number of environments to return in a single call to ListEnvironments. When the
                number of environments to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListEnvironments to list the next set of
                environments.
            next_token: When the number of environments is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of environments, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListEnvironments to list the next set of environments.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("projectIdentifier", project_identifier),
                param[str | None]("awsAccountId", aws_account_id),
                param[StatusListEnvironmentsOrStr | None]("status", status),
                param[str | None]("awsAccountRegion", aws_account_region),
                param[str | None]("environmentProfileIdentifier", environment_profile_identifier),
                param[str | None]("environmentBlueprintIdentifier", environment_blueprint_identifier),
                param[str | None]("provider", provider),
                param[str | None]("name", name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnvironmentsOutput],
            error_mapper=list_environments_error_mapper,
            request_options=request_options,
        )

    def update_environment(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsRequestUpdateEnvironment | V2DomainsEnvironmentsRequestUpdateEnvironmentDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentOutput, UpdateEnvironmentErrorBody]:
        """Updates the specified environment in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the domain in which the environment is to be updated.
            identifier: The identifier of the environment that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsEnvironmentsRequestUpdateEnvironment | V2DomainsEnvironmentsRequestUpdateEnvironmentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEnvironmentOutput],
            error_mapper=update_environment_error_mapper,
            request_options=request_options,
        )


class AsyncEnvironmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_environment(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentsRequest | V2DomainsEnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentOutput, CreateEnvironmentErrorBody]:
        """Create an Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the environment is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsEnvironmentsRequest | V2DomainsEnvironmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEnvironmentOutput],
            error_mapper=create_environment_error_mapper,
            request_options=request_options,
        )

    async def delete_environment(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteEnvironmentErrorBody]:
        """Deletes an environment in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment is deleted.
            identifier: The identifier of the environment that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_environment_error_mapper,
            request_options=request_options,
        )

    async def get_environment(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEnvironmentOutput, GetEnvironmentErrorBody]:
        """Gets an Amazon DataZone environment.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the environment exists.
            identifier: The ID of the Amazon DataZone environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnvironmentOutput],
            error_mapper=get_environment_error_mapper,
            request_options=request_options,
        )

    async def list_environments(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        aws_account_id: str | None = None,
        status: StatusListEnvironmentsOrStr | None = None,
        aws_account_region: str | None = None,
        environment_profile_identifier: str | None = None,
        environment_blueprint_identifier: str | None = None,
        provider: str | None = None,
        name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentsOutput, ListEnvironmentsErrorBody]:
        """Lists Amazon DataZone environments.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            project_identifier: The identifier of the Amazon DataZone project.
            aws_account_id: The identifier of the Amazon Web Services account where you want to list environments.
            status: The status of the environments that you want to list.
            aws_account_region: The Amazon Web Services region where you want to list environments.
            environment_profile_identifier: The identifier of the environment profile.
            environment_blueprint_identifier: The identifier of the Amazon DataZone blueprint.
            provider: The provider of the environment.
            name: The name of the environment.
            max_results: The maximum number of environments to return in a single call to ListEnvironments. When the
                number of environments to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListEnvironments to list the next set of
                environments.
            next_token: When the number of environments is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of environments, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListEnvironments to list the next set of environments.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("projectIdentifier", project_identifier),
                param[str | None]("awsAccountId", aws_account_id),
                param[StatusListEnvironmentsOrStr | None]("status", status),
                param[str | None]("awsAccountRegion", aws_account_region),
                param[str | None]("environmentProfileIdentifier", environment_profile_identifier),
                param[str | None]("environmentBlueprintIdentifier", environment_blueprint_identifier),
                param[str | None]("provider", provider),
                param[str | None]("name", name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnvironmentsOutput],
            error_mapper=list_environments_error_mapper,
            request_options=request_options,
        )

    async def update_environment(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentsRequestUpdateEnvironment | V2DomainsEnvironmentsRequestUpdateEnvironmentDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentOutput, UpdateEnvironmentErrorBody]:
        """Updates the specified environment in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the domain in which the environment is to be updated.
            identifier: The identifier of the environment that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environments/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsEnvironmentsRequestUpdateEnvironment | V2DomainsEnvironmentsRequestUpdateEnvironmentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEnvironmentOutput],
            error_mapper=update_environment_error_mapper,
            request_options=request_options,
        )
