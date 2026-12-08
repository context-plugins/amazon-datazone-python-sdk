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
from ..errors.create_connection_error import CreateConnectionErrorBody, create_connection_error_mapper
from ..errors.delete_connection_error import DeleteConnectionErrorBody, delete_connection_error_mapper
from ..errors.get_connection_error import GetConnectionErrorBody, get_connection_error_mapper
from ..errors.list_connections_error import ListConnectionsErrorBody, list_connections_error_mapper
from ..errors.update_connection_error import UpdateConnectionErrorBody, update_connection_error_mapper
from ..models.create_connection_output import CreateConnectionOutput
from ..models.delete_connection_output import DeleteConnectionOutput
from ..models.enums.scope_list_connections import ScopeListConnectionsOrStr
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.type_list_connections import TypeListConnectionsOrStr
from ..models.get_connection_output import GetConnectionOutput
from ..models.list_connections_output import ListConnectionsOutput
from ..models.update_connection_output import UpdateConnectionOutput
from ..models.v2_domains_connections_request import V2DomainsConnectionsRequest, V2DomainsConnectionsRequestDict
from ..models.v2_domains_connections_request_update_connection import (
    V2DomainsConnectionsRequestUpdateConnection,
    V2DomainsConnectionsRequestUpdateConnectionDict,
)
from ..server.server import Server


class Connections:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectionsWithRawResponse(client, server, auth)

    def create_connection(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsConnectionsRequest | V2DomainsConnectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConnectionOutput:
        """Creates a new connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where the connection is created.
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
            self._with_raw_response.create_connection(domain_identifier, body=body, request_options=request_options)
        )

    def delete_connection(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteConnectionOutput:
        """Deletes and connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where the connection is deleted.
            identifier: The ID of the connection that is deleted.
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
            self._with_raw_response.delete_connection(domain_identifier, identifier, request_options=request_options)
        )

    def get_connection(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        with_secret: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConnectionOutput:
        """Gets a connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects,
        and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where we get the connection.
            identifier: The connection ID.
            with_secret: Specifies whether a connection has a secret.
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
            self._with_raw_response.get_connection(
                domain_identifier, identifier, with_secret=with_secret, request_options=request_options
            ),
        )

    def list_connections(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        name: str | None = None,
        environment_identifier: str | None = None,
        project_identifier: str | None = None,
        type_: TypeListConnectionsOrStr | None = None,
        scope: ScopeListConnectionsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectionsOutput:
        """Lists connections. In Amazon DataZone, a connection enables you to connect your resources (domains, projects,
        and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where you want to list connections.
            max_results: The maximum number of connections to return in a single call to ListConnections. When the
                number of connections to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListConnections to list the next set of
                connections.
            next_token: When the number of connections is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of connections, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListConnections to list the next set of connections.
            sort_by: Specifies how you want to sort the listed connections.
            sort_order: Specifies the sort order for the listed connections.
            name: The name of the connection.
            environment_identifier: The ID of the environment where you want to list connections.
            project_identifier: The ID of the project where you want to list connections.
            type_: The type of connection.
            scope: The scope of the connection.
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
            self._with_raw_response.list_connections(
                domain_identifier,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                name=name,
                environment_identifier=environment_identifier,
                project_identifier=project_identifier,
                type_=type_,
                scope=scope,
                request_options=request_options,
            ),
        )

    def update_connection(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsConnectionsRequestUpdateConnection | V2DomainsConnectionsRequestUpdateConnectionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConnectionOutput:
        """Updates a connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where a connection is to be updated.
            identifier: The ID of the connection to be updated.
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
            self._with_raw_response.update_connection(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ConnectionsWithRawResponse:
        return self._with_raw_response


class AsyncConnections:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectionsWithRawResponse(client, server, auth)

    async def create_connection(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsConnectionsRequest | V2DomainsConnectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConnectionOutput:
        """Creates a new connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where the connection is created.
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
            await self._with_raw_response.create_connection(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_connection(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteConnectionOutput:
        """Deletes and connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where the connection is deleted.
            identifier: The ID of the connection that is deleted.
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
            await self._with_raw_response.delete_connection(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_connection(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        with_secret: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConnectionOutput:
        """Gets a connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects,
        and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where we get the connection.
            identifier: The connection ID.
            with_secret: Specifies whether a connection has a secret.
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
            await self._with_raw_response.get_connection(
                domain_identifier, identifier, with_secret=with_secret, request_options=request_options
            ),
        )

    async def list_connections(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        name: str | None = None,
        environment_identifier: str | None = None,
        project_identifier: str | None = None,
        type_: TypeListConnectionsOrStr | None = None,
        scope: ScopeListConnectionsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectionsOutput:
        """Lists connections. In Amazon DataZone, a connection enables you to connect your resources (domains, projects,
        and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where you want to list connections.
            max_results: The maximum number of connections to return in a single call to ListConnections. When the
                number of connections to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListConnections to list the next set of
                connections.
            next_token: When the number of connections is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of connections, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListConnections to list the next set of connections.
            sort_by: Specifies how you want to sort the listed connections.
            sort_order: Specifies the sort order for the listed connections.
            name: The name of the connection.
            environment_identifier: The ID of the environment where you want to list connections.
            project_identifier: The ID of the project where you want to list connections.
            type_: The type of connection.
            scope: The scope of the connection.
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
            await self._with_raw_response.list_connections(
                domain_identifier,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                name=name,
                environment_identifier=environment_identifier,
                project_identifier=project_identifier,
                type_=type_,
                scope=scope,
                request_options=request_options,
            ),
        )

    async def update_connection(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsConnectionsRequestUpdateConnection | V2DomainsConnectionsRequestUpdateConnectionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConnectionOutput:
        """Updates a connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where a connection is to be updated.
            identifier: The ID of the connection to be updated.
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
            await self._with_raw_response.update_connection(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConnectionsWithRawResponse:
        return self._with_raw_response


class ConnectionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_connection(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsConnectionsRequest | V2DomainsConnectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectionOutput, CreateConnectionErrorBody]:
        """Creates a new connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where the connection is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsConnectionsRequest | V2DomainsConnectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConnectionOutput],
            error_mapper=create_connection_error_mapper,
            request_options=request_options,
        )

    def delete_connection(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteConnectionOutput, DeleteConnectionErrorBody]:
        """Deletes and connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where the connection is deleted.
            identifier: The ID of the connection that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteConnectionOutput],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    def get_connection(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        with_secret: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectionOutput, GetConnectionErrorBody]:
        """Gets a connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects,
        and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where we get the connection.
            identifier: The connection ID.
            with_secret: Specifies whether a connection has a secret.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[bool | None]("withSecret", with_secret)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectionOutput],
            error_mapper=get_connection_error_mapper,
            request_options=request_options,
        )

    def list_connections(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        name: str | None = None,
        environment_identifier: str | None = None,
        project_identifier: str | None = None,
        type_: TypeListConnectionsOrStr | None = None,
        scope: ScopeListConnectionsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectionsOutput, ListConnectionsErrorBody]:
        """Lists connections. In Amazon DataZone, a connection enables you to connect your resources (domains, projects,
        and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where you want to list connections.
            max_results: The maximum number of connections to return in a single call to ListConnections. When the
                number of connections to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListConnections to list the next set of
                connections.
            next_token: When the number of connections is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of connections, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListConnections to list the next set of connections.
            sort_by: Specifies how you want to sort the listed connections.
            sort_order: Specifies the sort order for the listed connections.
            name: The name of the connection.
            environment_identifier: The ID of the environment where you want to list connections.
            project_identifier: The ID of the project where you want to list connections.
            type_: The type of connection.
            scope: The scope of the connection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("name", name),
                param[str | None]("environmentIdentifier", environment_identifier),
                param[str | None]("projectIdentifier", project_identifier),
                param[TypeListConnectionsOrStr | None]("type", type_),
                param[ScopeListConnectionsOrStr | None]("scope", scope),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectionsOutput],
            error_mapper=list_connections_error_mapper,
            request_options=request_options,
        )

    def update_connection(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsConnectionsRequestUpdateConnection | V2DomainsConnectionsRequestUpdateConnectionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectionOutput, UpdateConnectionErrorBody]:
        """Updates a connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where a connection is to be updated.
            identifier: The ID of the connection to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsConnectionsRequestUpdateConnection | V2DomainsConnectionsRequestUpdateConnectionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConnectionOutput],
            error_mapper=update_connection_error_mapper,
            request_options=request_options,
        )


class AsyncConnectionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_connection(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsConnectionsRequest | V2DomainsConnectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectionOutput, CreateConnectionErrorBody]:
        """Creates a new connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where the connection is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsConnectionsRequest | V2DomainsConnectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConnectionOutput],
            error_mapper=create_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_connection(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteConnectionOutput, DeleteConnectionErrorBody]:
        """Deletes and connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where the connection is deleted.
            identifier: The ID of the connection that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteConnectionOutput],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    async def get_connection(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        with_secret: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectionOutput, GetConnectionErrorBody]:
        """Gets a connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects,
        and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where we get the connection.
            identifier: The connection ID.
            with_secret: Specifies whether a connection has a secret.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[bool | None]("withSecret", with_secret)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectionOutput],
            error_mapper=get_connection_error_mapper,
            request_options=request_options,
        )

    async def list_connections(
        self,
        domain_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        name: str | None = None,
        environment_identifier: str | None = None,
        project_identifier: str | None = None,
        type_: TypeListConnectionsOrStr | None = None,
        scope: ScopeListConnectionsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectionsOutput, ListConnectionsErrorBody]:
        """Lists connections. In Amazon DataZone, a connection enables you to connect your resources (domains, projects,
        and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where you want to list connections.
            max_results: The maximum number of connections to return in a single call to ListConnections. When the
                number of connections to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListConnections to list the next set of
                connections.
            next_token: When the number of connections is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of connections, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListConnections to list the next set of connections.
            sort_by: Specifies how you want to sort the listed connections.
            sort_order: Specifies the sort order for the listed connections.
            name: The name of the connection.
            environment_identifier: The ID of the environment where you want to list connections.
            project_identifier: The ID of the project where you want to list connections.
            type_: The type of connection.
            scope: The scope of the connection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("name", name),
                param[str | None]("environmentIdentifier", environment_identifier),
                param[str | None]("projectIdentifier", project_identifier),
                param[TypeListConnectionsOrStr | None]("type", type_),
                param[ScopeListConnectionsOrStr | None]("scope", scope),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectionsOutput],
            error_mapper=list_connections_error_mapper,
            request_options=request_options,
        )

    async def update_connection(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsConnectionsRequestUpdateConnection | V2DomainsConnectionsRequestUpdateConnectionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectionOutput, UpdateConnectionErrorBody]:
        """Updates a connection. In Amazon DataZone, a connection enables you to connect your resources (domains,
        projects, and environments) to external resources and services.

        Args:
            domain_identifier: The ID of the domain where a connection is to be updated.
            identifier: The ID of the connection to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/connections/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsConnectionsRequestUpdateConnection | V2DomainsConnectionsRequestUpdateConnectionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConnectionOutput],
            error_mapper=update_connection_error_mapper,
            request_options=request_options,
        )
