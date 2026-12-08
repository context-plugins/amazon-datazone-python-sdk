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
from ..errors.create_data_source_error import CreateDataSourceErrorBody, create_data_source_error_mapper
from ..errors.delete_data_source_error import DeleteDataSourceErrorBody, delete_data_source_error_mapper
from ..errors.get_data_source_error import GetDataSourceErrorBody, get_data_source_error_mapper
from ..errors.list_data_sources_error import ListDataSourcesErrorBody, list_data_sources_error_mapper
from ..errors.update_data_source_error import UpdateDataSourceErrorBody, update_data_source_error_mapper
from ..models.create_data_source_output import CreateDataSourceOutput
from ..models.delete_data_source_output import DeleteDataSourceOutput
from ..models.enums.status_list_data_sources import StatusListDataSourcesOrStr
from ..models.get_data_source_output import GetDataSourceOutput
from ..models.list_data_sources_output import ListDataSourcesOutput
from ..models.update_data_source_output import UpdateDataSourceOutput
from ..models.v2_domains_data_sources_request import V2DomainsDataSourcesRequest, V2DomainsDataSourcesRequestDict
from ..models.v2_domains_data_sources_request_update_data_source import (
    V2DomainsDataSourcesRequestUpdateDataSource,
    V2DomainsDataSourcesRequestUpdateDataSourceDict,
)
from ..server.server import Server


class DataSources:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataSourcesWithRawResponse(client, server, auth)

    def create_data_source(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataSourcesRequest | V2DomainsDataSourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataSourceOutput:
        """Creates an Amazon DataZone data source.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the data source is created.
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
            self._with_raw_response.create_data_source(domain_identifier, body=body, request_options=request_options)
        )

    def delete_data_source(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        client_token: str | None = None,
        retain_permissions_on_revoke_failure: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDataSourceOutput:
        """Deletes a data source in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data source is deleted.
            identifier: The identifier of the data source that is deleted.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            retain_permissions_on_revoke_failure: Specifies that the granted permissions are retained in case of a
                self-subscribe functionality failure for a data source.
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
            self._with_raw_response.delete_data_source(
                domain_identifier,
                identifier,
                client_token=client_token,
                retain_permissions_on_revoke_failure=retain_permissions_on_revoke_failure,
                request_options=request_options,
            ),
        )

    def get_data_source(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataSourceOutput:
        """Gets an Amazon DataZone data source.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data source exists.
            identifier: The ID of the Amazon DataZone data source.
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
            self._with_raw_response.get_data_source(domain_identifier, identifier, request_options=request_options)
        )

    def list_data_sources(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        environment_identifier: str | None = None,
        connection_identifier: str | None = None,
        type_: str | None = None,
        status: StatusListDataSourcesOrStr | None = None,
        name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSourcesOutput:
        """Lists data sources in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to list the data sources.
            project_identifier: The identifier of the project in which to list data sources.
            environment_identifier: The identifier of the environment in which to list the data sources.
            connection_identifier: The ID of the connection.
            type_: The type of the data source.
            status: The status of the data source.
            name: The name of the data source.
            next_token: When the number of data sources is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of data sources, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDataSources to list the next set of data sources.
            max_results: The maximum number of data sources to return in a single call to ListDataSources. When the
                number of data sources to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListDataSources to list the next set of data
                sources.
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
            self._with_raw_response.list_data_sources(
                domain_identifier,
                project_identifier,
                environment_identifier=environment_identifier,
                connection_identifier=connection_identifier,
                type_=type_,
                status=status,
                name=name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_data_source(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDataSourcesRequestUpdateDataSource | V2DomainsDataSourcesRequestUpdateDataSourceDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataSourceOutput:
        """Updates the specified data source in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the domain in which to update a data source.
            identifier: The identifier of the data source to be updated.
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
            self._with_raw_response.update_data_source(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataSourcesWithRawResponse:
        return self._with_raw_response


class AsyncDataSources:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataSourcesWithRawResponse(client, server, auth)

    async def create_data_source(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataSourcesRequest | V2DomainsDataSourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataSourceOutput:
        """Creates an Amazon DataZone data source.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the data source is created.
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
            await self._with_raw_response.create_data_source(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_data_source(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        client_token: str | None = None,
        retain_permissions_on_revoke_failure: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDataSourceOutput:
        """Deletes a data source in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data source is deleted.
            identifier: The identifier of the data source that is deleted.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            retain_permissions_on_revoke_failure: Specifies that the granted permissions are retained in case of a
                self-subscribe functionality failure for a data source.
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
            await self._with_raw_response.delete_data_source(
                domain_identifier,
                identifier,
                client_token=client_token,
                retain_permissions_on_revoke_failure=retain_permissions_on_revoke_failure,
                request_options=request_options,
            ),
        )

    async def get_data_source(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataSourceOutput:
        """Gets an Amazon DataZone data source.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data source exists.
            identifier: The ID of the Amazon DataZone data source.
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
            await self._with_raw_response.get_data_source(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_data_sources(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        environment_identifier: str | None = None,
        connection_identifier: str | None = None,
        type_: str | None = None,
        status: StatusListDataSourcesOrStr | None = None,
        name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSourcesOutput:
        """Lists data sources in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to list the data sources.
            project_identifier: The identifier of the project in which to list data sources.
            environment_identifier: The identifier of the environment in which to list the data sources.
            connection_identifier: The ID of the connection.
            type_: The type of the data source.
            status: The status of the data source.
            name: The name of the data source.
            next_token: When the number of data sources is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of data sources, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDataSources to list the next set of data sources.
            max_results: The maximum number of data sources to return in a single call to ListDataSources. When the
                number of data sources to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListDataSources to list the next set of data
                sources.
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
            await self._with_raw_response.list_data_sources(
                domain_identifier,
                project_identifier,
                environment_identifier=environment_identifier,
                connection_identifier=connection_identifier,
                type_=type_,
                status=status,
                name=name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_data_source(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDataSourcesRequestUpdateDataSource | V2DomainsDataSourcesRequestUpdateDataSourceDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataSourceOutput:
        """Updates the specified data source in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the domain in which to update a data source.
            identifier: The identifier of the data source to be updated.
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
            await self._with_raw_response.update_data_source(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataSourcesWithRawResponse:
        return self._with_raw_response


class DataSourcesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_source(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataSourcesRequest | V2DomainsDataSourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSourceOutput, CreateDataSourceErrorBody]:
        """Creates an Amazon DataZone data source.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the data source is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDataSourcesRequest | V2DomainsDataSourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataSourceOutput],
            error_mapper=create_data_source_error_mapper,
            request_options=request_options,
        )

    def delete_data_source(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        client_token: str | None = None,
        retain_permissions_on_revoke_failure: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDataSourceOutput, DeleteDataSourceErrorBody]:
        """Deletes a data source in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data source is deleted.
            identifier: The identifier of the data source that is deleted.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            retain_permissions_on_revoke_failure: Specifies that the granted permissions are retained in case of a
                self-subscribe functionality failure for a data source.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[
                param[str | None]("clientToken", client_token),
                param[bool | None]("retainPermissionsOnRevokeFailure", retain_permissions_on_revoke_failure),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDataSourceOutput],
            error_mapper=delete_data_source_error_mapper,
            request_options=request_options,
        )

    def get_data_source(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSourceOutput, GetDataSourceErrorBody]:
        """Gets an Amazon DataZone data source.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data source exists.
            identifier: The ID of the Amazon DataZone data source.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataSourceOutput],
            error_mapper=get_data_source_error_mapper,
            request_options=request_options,
        )

    def list_data_sources(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        environment_identifier: str | None = None,
        connection_identifier: str | None = None,
        type_: str | None = None,
        status: StatusListDataSourcesOrStr | None = None,
        name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourcesOutput, ListDataSourcesErrorBody]:
        """Lists data sources in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to list the data sources.
            project_identifier: The identifier of the project in which to list data sources.
            environment_identifier: The identifier of the environment in which to list the data sources.
            connection_identifier: The ID of the connection.
            type_: The type of the data source.
            status: The status of the data source.
            name: The name of the data source.
            next_token: When the number of data sources is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of data sources, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDataSources to list the next set of data sources.
            max_results: The maximum number of data sources to return in a single call to ListDataSources. When the
                number of data sources to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListDataSources to list the next set of data
                sources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("projectIdentifier", project_identifier),
                param[str | None]("environmentIdentifier", environment_identifier),
                param[str | None]("connectionIdentifier", connection_identifier),
                param[str | None]("type", type_),
                param[StatusListDataSourcesOrStr | None]("status", status),
                param[str | None]("name", name),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSourcesOutput],
            error_mapper=list_data_sources_error_mapper,
            request_options=request_options,
        )

    def update_data_source(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDataSourcesRequestUpdateDataSource | V2DomainsDataSourcesRequestUpdateDataSourceDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataSourceOutput, UpdateDataSourceErrorBody]:
        """Updates the specified data source in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the domain in which to update a data source.
            identifier: The identifier of the data source to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsDataSourcesRequestUpdateDataSource | V2DomainsDataSourcesRequestUpdateDataSourceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataSourceOutput],
            error_mapper=update_data_source_error_mapper,
            request_options=request_options,
        )


class AsyncDataSourcesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_source(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataSourcesRequest | V2DomainsDataSourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSourceOutput, CreateDataSourceErrorBody]:
        """Creates an Amazon DataZone data source.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where the data source is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDataSourcesRequest | V2DomainsDataSourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataSourceOutput],
            error_mapper=create_data_source_error_mapper,
            request_options=request_options,
        )

    async def delete_data_source(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        client_token: str | None = None,
        retain_permissions_on_revoke_failure: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDataSourceOutput, DeleteDataSourceErrorBody]:
        """Deletes a data source in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data source is deleted.
            identifier: The identifier of the data source that is deleted.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            retain_permissions_on_revoke_failure: Specifies that the granted permissions are retained in case of a
                self-subscribe functionality failure for a data source.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[
                param[str | None]("clientToken", client_token),
                param[bool | None]("retainPermissionsOnRevokeFailure", retain_permissions_on_revoke_failure),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDataSourceOutput],
            error_mapper=delete_data_source_error_mapper,
            request_options=request_options,
        )

    async def get_data_source(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSourceOutput, GetDataSourceErrorBody]:
        """Gets an Amazon DataZone data source.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data source exists.
            identifier: The ID of the Amazon DataZone data source.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataSourceOutput],
            error_mapper=get_data_source_error_mapper,
            request_options=request_options,
        )

    async def list_data_sources(
        self,
        domain_identifier: str,
        project_identifier: str,
        *,
        environment_identifier: str | None = None,
        connection_identifier: str | None = None,
        type_: str | None = None,
        status: StatusListDataSourcesOrStr | None = None,
        name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourcesOutput, ListDataSourcesErrorBody]:
        """Lists data sources in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to list the data sources.
            project_identifier: The identifier of the project in which to list data sources.
            environment_identifier: The identifier of the environment in which to list the data sources.
            connection_identifier: The ID of the connection.
            type_: The type of the data source.
            status: The status of the data source.
            name: The name of the data source.
            next_token: When the number of data sources is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of data sources, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDataSources to list the next set of data sources.
            max_results: The maximum number of data sources to return in a single call to ListDataSources. When the
                number of data sources to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListDataSources to list the next set of data
                sources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("projectIdentifier", project_identifier),
                param[str | None]("environmentIdentifier", environment_identifier),
                param[str | None]("connectionIdentifier", connection_identifier),
                param[str | None]("type", type_),
                param[StatusListDataSourcesOrStr | None]("status", status),
                param[str | None]("name", name),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSourcesOutput],
            error_mapper=list_data_sources_error_mapper,
            request_options=request_options,
        )

    async def update_data_source(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDataSourcesRequestUpdateDataSource | V2DomainsDataSourcesRequestUpdateDataSourceDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataSourceOutput, UpdateDataSourceErrorBody]:
        """Updates the specified data source in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the domain in which to update a data source.
            identifier: The identifier of the data source to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-sources/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsDataSourcesRequestUpdateDataSource | V2DomainsDataSourcesRequestUpdateDataSourceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataSourceOutput],
            error_mapper=update_data_source_error_mapper,
            request_options=request_options,
        )
