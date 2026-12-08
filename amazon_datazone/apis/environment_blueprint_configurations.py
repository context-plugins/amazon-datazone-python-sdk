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
from ..errors.delete_environment_blueprint_configuration_error import (
    DeleteEnvironmentBlueprintConfigurationErrorBody,
    delete_environment_blueprint_configuration_error_mapper,
)
from ..errors.get_environment_blueprint_configuration_error import (
    GetEnvironmentBlueprintConfigurationErrorBody,
    get_environment_blueprint_configuration_error_mapper,
)
from ..errors.list_environment_blueprint_configurations_error import (
    ListEnvironmentBlueprintConfigurationsErrorBody,
    list_environment_blueprint_configurations_error_mapper,
)
from ..errors.put_environment_blueprint_configuration_error import (
    PutEnvironmentBlueprintConfigurationErrorBody,
    put_environment_blueprint_configuration_error_mapper,
)
from ..models.get_environment_blueprint_configuration_output import GetEnvironmentBlueprintConfigurationOutput
from ..models.list_environment_blueprint_configurations_output import ListEnvironmentBlueprintConfigurationsOutput
from ..models.put_environment_blueprint_configuration_output import PutEnvironmentBlueprintConfigurationOutput
from ..models.v2_domains_environment_blueprint_configurations_request import (
    V2DomainsEnvironmentBlueprintConfigurationsRequest,
    V2DomainsEnvironmentBlueprintConfigurationsRequestDict,
)
from ..server.server import Server


class EnvironmentBlueprintConfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnvironmentBlueprintConfigurationsWithRawResponse(client, server, auth)

    def delete_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the blueprint configuration in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the blueprint configuration is deleted.
            environment_blueprint_identifier: The ID of the blueprint the configuration of which is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ValidationException
                ThrottlingException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_environment_blueprint_configuration(
                domain_identifier, environment_blueprint_identifier, request_options=request_options
            ),
        )

    def get_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEnvironmentBlueprintConfigurationOutput:
        """Gets the blueprint configuration in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where this blueprint exists.
            environment_blueprint_identifier: He ID of the blueprint.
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
            self._with_raw_response.get_environment_blueprint_configuration(
                domain_identifier, environment_blueprint_identifier, request_options=request_options
            ),
        )

    def list_environment_blueprint_configurations(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEnvironmentBlueprintConfigurationsOutput:
        """Lists blueprint configurations for a Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of blueprint configurations to return in a single call to
                ListEnvironmentBlueprintConfigurations. When the number of configurations to be listed is greater than
                the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call
                to ListEnvironmentBlueprintConfigurations to list the next set of configurations.
            next_token: When the number of blueprint configurations is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                configurations, the response includes a pagination token named NextToken. You can specify this NextToken
                value in a subsequent call to ListEnvironmentBlueprintConfigurations to list the next set of
                configurations.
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
            self._with_raw_response.list_environment_blueprint_configurations(
                domain_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def put_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        body: (
            V2DomainsEnvironmentBlueprintConfigurationsRequest
            | V2DomainsEnvironmentBlueprintConfigurationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutEnvironmentBlueprintConfigurationOutput:
        """Writes the configuration for the specified environment blueprint in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            environment_blueprint_identifier: The identifier of the environment blueprint.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ValidationException ThrottlingException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_environment_blueprint_configuration(
                domain_identifier, environment_blueprint_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EnvironmentBlueprintConfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncEnvironmentBlueprintConfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnvironmentBlueprintConfigurationsWithRawResponse(client, server, auth)

    async def delete_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the blueprint configuration in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the blueprint configuration is deleted.
            environment_blueprint_identifier: The ID of the blueprint the configuration of which is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ValidationException
                ThrottlingException UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_environment_blueprint_configuration(
                domain_identifier, environment_blueprint_identifier, request_options=request_options
            ),
        )

    async def get_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEnvironmentBlueprintConfigurationOutput:
        """Gets the blueprint configuration in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where this blueprint exists.
            environment_blueprint_identifier: He ID of the blueprint.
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
            await self._with_raw_response.get_environment_blueprint_configuration(
                domain_identifier, environment_blueprint_identifier, request_options=request_options
            ),
        )

    async def list_environment_blueprint_configurations(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEnvironmentBlueprintConfigurationsOutput:
        """Lists blueprint configurations for a Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of blueprint configurations to return in a single call to
                ListEnvironmentBlueprintConfigurations. When the number of configurations to be listed is greater than
                the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call
                to ListEnvironmentBlueprintConfigurations to list the next set of configurations.
            next_token: When the number of blueprint configurations is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                configurations, the response includes a pagination token named NextToken. You can specify this NextToken
                value in a subsequent call to ListEnvironmentBlueprintConfigurations to list the next set of
                configurations.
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
            await self._with_raw_response.list_environment_blueprint_configurations(
                domain_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def put_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        body: (
            V2DomainsEnvironmentBlueprintConfigurationsRequest
            | V2DomainsEnvironmentBlueprintConfigurationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutEnvironmentBlueprintConfigurationOutput:
        """Writes the configuration for the specified environment blueprint in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            environment_blueprint_identifier: The identifier of the environment blueprint.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ResourceNotFoundException ValidationException ThrottlingException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_environment_blueprint_configuration(
                domain_identifier, environment_blueprint_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEnvironmentBlueprintConfigurationsWithRawResponse:
        return self._with_raw_response


class EnvironmentBlueprintConfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteEnvironmentBlueprintConfigurationErrorBody]:
        """Deletes the blueprint configuration in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the blueprint configuration is deleted.
            environment_blueprint_identifier: The ID of the blueprint the configuration of which is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentBlueprintIdentifier", environment_blueprint_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_environment_blueprint_configuration_error_mapper,
            request_options=request_options,
        )

    def get_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnvironmentBlueprintConfigurationOutput, GetEnvironmentBlueprintConfigurationErrorBody]:
        """Gets the blueprint configuration in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where this blueprint exists.
            environment_blueprint_identifier: He ID of the blueprint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentBlueprintIdentifier", environment_blueprint_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnvironmentBlueprintConfigurationOutput],
            error_mapper=get_environment_blueprint_configuration_error_mapper,
            request_options=request_options,
        )

    def list_environment_blueprint_configurations(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentBlueprintConfigurationsOutput, ListEnvironmentBlueprintConfigurationsErrorBody]:
        """Lists blueprint configurations for a Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of blueprint configurations to return in a single call to
                ListEnvironmentBlueprintConfigurations. When the number of configurations to be listed is greater than
                the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call
                to ListEnvironmentBlueprintConfigurations to list the next set of configurations.
            next_token: When the number of blueprint configurations is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                configurations, the response includes a pagination token named NextToken. You can specify this NextToken
                value in a subsequent call to ListEnvironmentBlueprintConfigurations to list the next set of
                configurations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprint-configurations"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnvironmentBlueprintConfigurationsOutput],
            error_mapper=list_environment_blueprint_configurations_error_mapper,
            request_options=request_options,
        )

    def put_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        body: (
            V2DomainsEnvironmentBlueprintConfigurationsRequest
            | V2DomainsEnvironmentBlueprintConfigurationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutEnvironmentBlueprintConfigurationOutput, PutEnvironmentBlueprintConfigurationErrorBody]:
        """Writes the configuration for the specified environment blueprint in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            environment_blueprint_identifier: The identifier of the environment blueprint.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentBlueprintIdentifier", environment_blueprint_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentBlueprintConfigurationsRequest
                    | V2DomainsEnvironmentBlueprintConfigurationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutEnvironmentBlueprintConfigurationOutput],
            error_mapper=put_environment_blueprint_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncEnvironmentBlueprintConfigurationsWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def delete_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteEnvironmentBlueprintConfigurationErrorBody]:
        """Deletes the blueprint configuration in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the blueprint configuration is deleted.
            environment_blueprint_identifier: The ID of the blueprint the configuration of which is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentBlueprintIdentifier", environment_blueprint_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_environment_blueprint_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEnvironmentBlueprintConfigurationOutput, GetEnvironmentBlueprintConfigurationErrorBody]:
        """Gets the blueprint configuration in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where this blueprint exists.
            environment_blueprint_identifier: He ID of the blueprint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentBlueprintIdentifier", environment_blueprint_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnvironmentBlueprintConfigurationOutput],
            error_mapper=get_environment_blueprint_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_environment_blueprint_configurations(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentBlueprintConfigurationsOutput, ListEnvironmentBlueprintConfigurationsErrorBody]:
        """Lists blueprint configurations for a Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of blueprint configurations to return in a single call to
                ListEnvironmentBlueprintConfigurations. When the number of configurations to be listed is greater than
                the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call
                to ListEnvironmentBlueprintConfigurations to list the next set of configurations.
            next_token: When the number of blueprint configurations is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                configurations, the response includes a pagination token named NextToken. You can specify this NextToken
                value in a subsequent call to ListEnvironmentBlueprintConfigurations to list the next set of
                configurations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprint-configurations"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnvironmentBlueprintConfigurationsOutput],
            error_mapper=list_environment_blueprint_configurations_error_mapper,
            request_options=request_options,
        )

    async def put_environment_blueprint_configuration(
        self,
        domain_identifier: str,
        environment_blueprint_identifier: str,
        *,
        body: (
            V2DomainsEnvironmentBlueprintConfigurationsRequest
            | V2DomainsEnvironmentBlueprintConfigurationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutEnvironmentBlueprintConfigurationOutput, PutEnvironmentBlueprintConfigurationErrorBody]:
        """Writes the configuration for the specified environment blueprint in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            environment_blueprint_identifier: The identifier of the environment blueprint.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("environmentBlueprintIdentifier", environment_blueprint_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentBlueprintConfigurationsRequest
                    | V2DomainsEnvironmentBlueprintConfigurationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutEnvironmentBlueprintConfigurationOutput],
            error_mapper=put_environment_blueprint_configuration_error_mapper,
            request_options=request_options,
        )
