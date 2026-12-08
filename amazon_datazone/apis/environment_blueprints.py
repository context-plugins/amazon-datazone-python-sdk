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
from ..errors.create_environment_blueprint_error import (
    CreateEnvironmentBlueprintErrorBody,
    create_environment_blueprint_error_mapper,
)
from ..errors.delete_environment_blueprint_error import (
    DeleteEnvironmentBlueprintErrorBody,
    delete_environment_blueprint_error_mapper,
)
from ..errors.get_environment_blueprint_error import (
    GetEnvironmentBlueprintErrorBody,
    get_environment_blueprint_error_mapper,
)
from ..errors.list_environment_blueprints_error import (
    ListEnvironmentBlueprintsErrorBody,
    list_environment_blueprints_error_mapper,
)
from ..errors.update_environment_blueprint_error import (
    UpdateEnvironmentBlueprintErrorBody,
    update_environment_blueprint_error_mapper,
)
from ..models.create_environment_blueprint_output import CreateEnvironmentBlueprintOutput
from ..models.get_environment_blueprint_output import GetEnvironmentBlueprintOutput
from ..models.list_environment_blueprints_output import ListEnvironmentBlueprintsOutput
from ..models.update_environment_blueprint_output import UpdateEnvironmentBlueprintOutput
from ..models.v2_domains_environment_blueprints_request import (
    V2DomainsEnvironmentBlueprintsRequest,
    V2DomainsEnvironmentBlueprintsRequestDict,
)
from ..models.v2_domains_environment_blueprints_request_update_environment_blueprint import (
    V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint,
    V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict,
)
from ..server.server import Server


class EnvironmentBlueprints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnvironmentBlueprintsWithRawResponse(client, server, auth)

    def create_environment_blueprint(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentBlueprintsRequest | V2DomainsEnvironmentBlueprintsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentBlueprintOutput:
        """Creates a Amazon DataZone blueprint.

        Args:
            domain_identifier: The identifier of the domain in which this blueprint is created.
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
            self._with_raw_response.create_environment_blueprint(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    def delete_environment_blueprint(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a blueprint in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the blueprint is deleted.
            identifier: The ID of the blueprint that is deleted.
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
            self._with_raw_response.delete_environment_blueprint(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def get_environment_blueprint(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEnvironmentBlueprintOutput:
        """Gets an Amazon DataZone blueprint.

        Args:
            domain_identifier: The identifier of the domain in which this blueprint exists.
            identifier: The ID of this Amazon DataZone blueprint.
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
            self._with_raw_response.get_environment_blueprint(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def list_environment_blueprints(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        name: str | None = None,
        managed: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEnvironmentBlueprintsOutput:
        """Lists blueprints in an Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of blueprints to return in a single call to ListEnvironmentBlueprints. When
                the number of blueprints to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListEnvironmentBlueprints to list the next set
                of blueprints.
            next_token: When the number of blueprints in the environment is greater than the default value for the
                MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number
                of blueprints in the environment, the response includes a pagination token named NextToken. You can
                specify this NextToken value in a subsequent call to ListEnvironmentBlueprintsto list the next set of
                blueprints.
            name: The name of the Amazon DataZone environment.
            managed: Specifies whether the environment blueprint is managed by Amazon DataZone.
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
            self._with_raw_response.list_environment_blueprints(
                domain_identifier,
                max_results=max_results,
                next_token=next_token,
                name=name,
                managed=managed,
                request_options=request_options,
            ),
        )

    def update_environment_blueprint(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint
            | V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentBlueprintOutput:
        """Updates an environment blueprint in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which an environment blueprint is to be
                updated.
            identifier: The identifier of the environment blueprint to be updated.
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
            self._with_raw_response.update_environment_blueprint(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EnvironmentBlueprintsWithRawResponse:
        return self._with_raw_response


class AsyncEnvironmentBlueprints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnvironmentBlueprintsWithRawResponse(client, server, auth)

    async def create_environment_blueprint(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentBlueprintsRequest | V2DomainsEnvironmentBlueprintsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentBlueprintOutput:
        """Creates a Amazon DataZone blueprint.

        Args:
            domain_identifier: The identifier of the domain in which this blueprint is created.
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
            await self._with_raw_response.create_environment_blueprint(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_environment_blueprint(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a blueprint in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the blueprint is deleted.
            identifier: The ID of the blueprint that is deleted.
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
            await self._with_raw_response.delete_environment_blueprint(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_environment_blueprint(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEnvironmentBlueprintOutput:
        """Gets an Amazon DataZone blueprint.

        Args:
            domain_identifier: The identifier of the domain in which this blueprint exists.
            identifier: The ID of this Amazon DataZone blueprint.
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
            await self._with_raw_response.get_environment_blueprint(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_environment_blueprints(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        name: str | None = None,
        managed: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEnvironmentBlueprintsOutput:
        """Lists blueprints in an Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of blueprints to return in a single call to ListEnvironmentBlueprints. When
                the number of blueprints to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListEnvironmentBlueprints to list the next set
                of blueprints.
            next_token: When the number of blueprints in the environment is greater than the default value for the
                MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number
                of blueprints in the environment, the response includes a pagination token named NextToken. You can
                specify this NextToken value in a subsequent call to ListEnvironmentBlueprintsto list the next set of
                blueprints.
            name: The name of the Amazon DataZone environment.
            managed: Specifies whether the environment blueprint is managed by Amazon DataZone.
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
            await self._with_raw_response.list_environment_blueprints(
                domain_identifier,
                max_results=max_results,
                next_token=next_token,
                name=name,
                managed=managed,
                request_options=request_options,
            ),
        )

    async def update_environment_blueprint(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint
            | V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentBlueprintOutput:
        """Updates an environment blueprint in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which an environment blueprint is to be
                updated.
            identifier: The identifier of the environment blueprint to be updated.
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
            await self._with_raw_response.update_environment_blueprint(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEnvironmentBlueprintsWithRawResponse:
        return self._with_raw_response


class EnvironmentBlueprintsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_environment_blueprint(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentBlueprintsRequest | V2DomainsEnvironmentBlueprintsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentBlueprintOutput, CreateEnvironmentBlueprintErrorBody]:
        """Creates a Amazon DataZone blueprint.

        Args:
            domain_identifier: The identifier of the domain in which this blueprint is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsEnvironmentBlueprintsRequest | V2DomainsEnvironmentBlueprintsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEnvironmentBlueprintOutput],
            error_mapper=create_environment_blueprint_error_mapper,
            request_options=request_options,
        )

    def delete_environment_blueprint(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteEnvironmentBlueprintErrorBody]:
        """Deletes a blueprint in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the blueprint is deleted.
            identifier: The ID of the blueprint that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_environment_blueprint_error_mapper,
            request_options=request_options,
        )

    def get_environment_blueprint(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEnvironmentBlueprintOutput, GetEnvironmentBlueprintErrorBody]:
        """Gets an Amazon DataZone blueprint.

        Args:
            domain_identifier: The identifier of the domain in which this blueprint exists.
            identifier: The ID of this Amazon DataZone blueprint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnvironmentBlueprintOutput],
            error_mapper=get_environment_blueprint_error_mapper,
            request_options=request_options,
        )

    def list_environment_blueprints(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        name: str | None = None,
        managed: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentBlueprintsOutput, ListEnvironmentBlueprintsErrorBody]:
        """Lists blueprints in an Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of blueprints to return in a single call to ListEnvironmentBlueprints. When
                the number of blueprints to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListEnvironmentBlueprints to list the next set
                of blueprints.
            next_token: When the number of blueprints in the environment is greater than the default value for the
                MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number
                of blueprints in the environment, the response includes a pagination token named NextToken. You can
                specify this NextToken value in a subsequent call to ListEnvironmentBlueprintsto list the next set of
                blueprints.
            name: The name of the Amazon DataZone environment.
            managed: Specifies whether the environment blueprint is managed by Amazon DataZone.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("name", name),
                param[bool | None]("managed", managed),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnvironmentBlueprintsOutput],
            error_mapper=list_environment_blueprints_error_mapper,
            request_options=request_options,
        )

    def update_environment_blueprint(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint
            | V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentBlueprintOutput, UpdateEnvironmentBlueprintErrorBody]:
        """Updates an environment blueprint in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which an environment blueprint is to be
                updated.
            identifier: The identifier of the environment blueprint to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint
                    | V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEnvironmentBlueprintOutput],
            error_mapper=update_environment_blueprint_error_mapper,
            request_options=request_options,
        )


class AsyncEnvironmentBlueprintsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_environment_blueprint(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentBlueprintsRequest | V2DomainsEnvironmentBlueprintsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentBlueprintOutput, CreateEnvironmentBlueprintErrorBody]:
        """Creates a Amazon DataZone blueprint.

        Args:
            domain_identifier: The identifier of the domain in which this blueprint is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsEnvironmentBlueprintsRequest | V2DomainsEnvironmentBlueprintsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEnvironmentBlueprintOutput],
            error_mapper=create_environment_blueprint_error_mapper,
            request_options=request_options,
        )

    async def delete_environment_blueprint(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteEnvironmentBlueprintErrorBody]:
        """Deletes a blueprint in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the blueprint is deleted.
            identifier: The ID of the blueprint that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_environment_blueprint_error_mapper,
            request_options=request_options,
        )

    async def get_environment_blueprint(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEnvironmentBlueprintOutput, GetEnvironmentBlueprintErrorBody]:
        """Gets an Amazon DataZone blueprint.

        Args:
            domain_identifier: The identifier of the domain in which this blueprint exists.
            identifier: The ID of this Amazon DataZone blueprint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnvironmentBlueprintOutput],
            error_mapper=get_environment_blueprint_error_mapper,
            request_options=request_options,
        )

    async def list_environment_blueprints(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        name: str | None = None,
        managed: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentBlueprintsOutput, ListEnvironmentBlueprintsErrorBody]:
        """Lists blueprints in an Amazon DataZone environment.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            max_results: The maximum number of blueprints to return in a single call to ListEnvironmentBlueprints. When
                the number of blueprints to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListEnvironmentBlueprints to list the next set
                of blueprints.
            next_token: When the number of blueprints in the environment is greater than the default value for the
                MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number
                of blueprints in the environment, the response includes a pagination token named NextToken. You can
                specify this NextToken value in a subsequent call to ListEnvironmentBlueprintsto list the next set of
                blueprints.
            name: The name of the Amazon DataZone environment.
            managed: Specifies whether the environment blueprint is managed by Amazon DataZone.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("name", name),
                param[bool | None]("managed", managed),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnvironmentBlueprintsOutput],
            error_mapper=list_environment_blueprints_error_mapper,
            request_options=request_options,
        )

    async def update_environment_blueprint(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint
            | V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentBlueprintOutput, UpdateEnvironmentBlueprintErrorBody]:
        """Updates an environment blueprint in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which an environment blueprint is to be
                updated.
            identifier: The identifier of the environment blueprint to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-blueprints/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint
                    | V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEnvironmentBlueprintOutput],
            error_mapper=update_environment_blueprint_error_mapper,
            request_options=request_options,
        )
