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
from ..errors.create_domain_error import CreateDomainErrorBody, create_domain_error_mapper
from ..errors.delete_domain_error import DeleteDomainErrorBody, delete_domain_error_mapper
from ..errors.get_domain_error import GetDomainErrorBody, get_domain_error_mapper
from ..errors.list_domains_error import ListDomainsErrorBody, list_domains_error_mapper
from ..errors.update_domain_error import UpdateDomainErrorBody, update_domain_error_mapper
from ..models.create_domain_output import CreateDomainOutput
from ..models.delete_domain_output import DeleteDomainOutput
from ..models.enums.status_list_domains import StatusListDomainsOrStr
from ..models.get_domain_output import GetDomainOutput
from ..models.list_domains_output import ListDomainsOutput
from ..models.update_domain_output import UpdateDomainOutput
from ..models.v2_domains_request import V2DomainsRequest, V2DomainsRequestDict
from ..models.v2_domains_request_update_domain import V2DomainsRequestUpdateDomain, V2DomainsRequestUpdateDomainDict
from ..server.server import Server


class Domains:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainsWithRawResponse(client, server, auth)

    def create_domain(
        self,
        *,
        body: V2DomainsRequest | V2DomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainOutput:
        """Creates an Amazon DataZone domain.

        Args:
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
        return unwrap(self._with_raw_response.create_domain(body=body, request_options=request_options))

    def delete_domain(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        skip_deletion_check: bool | None = None,
        cascade_delete: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDomainOutput:
        """Deletes a Amazon DataZone domain.

        Args:
            identifier: The identifier of the Amazon Web Services domain that is to be deleted.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            skip_deletion_check: Specifies whether to skip the check that prevents deletion of a domain that still
                contains resources. When you use this parameter, Amazon DataZone deletes the domain but might not remove
                its associated resources, which can leave orphaned resources behind. To delete a domain and fully clean
                up its associated resources, use cascadeDelete instead. You can't use this parameter together with
                cascadeDelete.
            cascade_delete: Specifies whether to delete the domain along with all of its associated resources. When you
                use this parameter, Amazon DataZone deletes the domain and cleanly removes its associated resources
                without leaving orphaned resources behind. Amazon DataZone reports deletion progress in the
                deleteProgress field. Amazon DataZone reports any resources that it can't delete in the failureReasons
                field of the GetDomain response. You can't use this parameter together with skipDeletionCheck. If you
                don't specify a value, the default is false.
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
            self._with_raw_response.delete_domain(
                identifier,
                client_token=client_token,
                skip_deletion_check=skip_deletion_check,
                cascade_delete=cascade_delete,
                request_options=request_options,
            ),
        )

    def get_domain(self, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDomainOutput:
        """Gets an Amazon DataZone domain.

        Args:
            identifier: The identifier of the specified Amazon DataZone domain.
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
        return unwrap(self._with_raw_response.get_domain(identifier, request_options=request_options))

    def list_domains(
        self,
        *,
        status: StatusListDomainsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainsOutput:
        """Lists Amazon DataZone domains.

        Args:
            status: The status of the data source.
            max_results: The maximum number of domains to return in a single call to ListDomains. When the number of
                domains to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListDomains to list the next set of domains.
            next_token: When the number of domains is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of domains, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListDomains to list the next set of domains.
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
            self._with_raw_response.list_domains(
                status=status, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_domain(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        body: V2DomainsRequestUpdateDomain | V2DomainsRequestUpdateDomainDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDomainOutput:
        """Updates a Amazon DataZone domain.

        Args:
            identifier: The ID of the Amazon Web Services domain that is to be updated.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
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
            self._with_raw_response.update_domain(
                identifier, client_token=client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainsWithRawResponse:
        return self._with_raw_response


class AsyncDomains:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainsWithRawResponse(client, server, auth)

    async def create_domain(
        self,
        *,
        body: V2DomainsRequest | V2DomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainOutput:
        """Creates an Amazon DataZone domain.

        Args:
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
        return unwrap(await self._with_raw_response.create_domain(body=body, request_options=request_options))

    async def delete_domain(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        skip_deletion_check: bool | None = None,
        cascade_delete: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDomainOutput:
        """Deletes a Amazon DataZone domain.

        Args:
            identifier: The identifier of the Amazon Web Services domain that is to be deleted.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            skip_deletion_check: Specifies whether to skip the check that prevents deletion of a domain that still
                contains resources. When you use this parameter, Amazon DataZone deletes the domain but might not remove
                its associated resources, which can leave orphaned resources behind. To delete a domain and fully clean
                up its associated resources, use cascadeDelete instead. You can't use this parameter together with
                cascadeDelete.
            cascade_delete: Specifies whether to delete the domain along with all of its associated resources. When you
                use this parameter, Amazon DataZone deletes the domain and cleanly removes its associated resources
                without leaving orphaned resources behind. Amazon DataZone reports deletion progress in the
                deleteProgress field. Amazon DataZone reports any resources that it can't delete in the failureReasons
                field of the GetDomain response. You can't use this parameter together with skipDeletionCheck. If you
                don't specify a value, the default is false.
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
            await self._with_raw_response.delete_domain(
                identifier,
                client_token=client_token,
                skip_deletion_check=skip_deletion_check,
                cascade_delete=cascade_delete,
                request_options=request_options,
            ),
        )

    async def get_domain(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainOutput:
        """Gets an Amazon DataZone domain.

        Args:
            identifier: The identifier of the specified Amazon DataZone domain.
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
        return unwrap(await self._with_raw_response.get_domain(identifier, request_options=request_options))

    async def list_domains(
        self,
        *,
        status: StatusListDomainsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainsOutput:
        """Lists Amazon DataZone domains.

        Args:
            status: The status of the data source.
            max_results: The maximum number of domains to return in a single call to ListDomains. When the number of
                domains to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListDomains to list the next set of domains.
            next_token: When the number of domains is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of domains, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListDomains to list the next set of domains.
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
            await self._with_raw_response.list_domains(
                status=status, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_domain(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        body: V2DomainsRequestUpdateDomain | V2DomainsRequestUpdateDomainDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDomainOutput:
        """Updates a Amazon DataZone domain.

        Args:
            identifier: The ID of the Amazon Web Services domain that is to be updated.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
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
            await self._with_raw_response.update_domain(
                identifier, client_token=client_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainsWithRawResponse:
        return self._with_raw_response


class DomainsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain(
        self,
        *,
        body: V2DomainsRequest | V2DomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainOutput, CreateDomainErrorBody]:
        """Creates an Amazon DataZone domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRequest | V2DomainsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainOutput],
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    def delete_domain(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        skip_deletion_check: bool | None = None,
        cascade_delete: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDomainOutput, DeleteDomainErrorBody]:
        """Deletes a Amazon DataZone domain.

        Args:
            identifier: The identifier of the Amazon Web Services domain that is to be deleted.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            skip_deletion_check: Specifies whether to skip the check that prevents deletion of a domain that still
                contains resources. When you use this parameter, Amazon DataZone deletes the domain but might not remove
                its associated resources, which can leave orphaned resources behind. To delete a domain and fully clean
                up its associated resources, use cascadeDelete instead. You can't use this parameter together with
                cascadeDelete.
            cascade_delete: Specifies whether to delete the domain along with all of its associated resources. When you
                use this parameter, Amazon DataZone deletes the domain and cleanly removes its associated resources
                without leaving orphaned resources behind. Amazon DataZone reports deletion progress in the
                deleteProgress field. Amazon DataZone reports any resources that it can't delete in the failureReasons
                field of the GetDomain response. You can't use this parameter together with skipDeletionCheck. If you
                don't specify a value, the default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            query_params=[
                param[str | None]("clientToken", client_token),
                param[bool | None]("skipDeletionCheck", skip_deletion_check),
                param[bool | None]("cascadeDelete", cascade_delete),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDomainOutput],
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    def get_domain(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainOutput, GetDomainErrorBody]:
        """Gets an Amazon DataZone domain.

        Args:
            identifier: The identifier of the specified Amazon DataZone domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainOutput],
            error_mapper=get_domain_error_mapper,
            request_options=request_options,
        )

    def list_domains(
        self,
        *,
        status: StatusListDomainsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainsOutput, ListDomainsErrorBody]:
        """Lists Amazon DataZone domains.

        Args:
            status: The status of the data source.
            max_results: The maximum number of domains to return in a single call to ListDomains. When the number of
                domains to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListDomains to list the next set of domains.
            next_token: When the number of domains is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of domains, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListDomains to list the next set of domains.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains"),
            query_params=[
                param[StatusListDomainsOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainsOutput],
            error_mapper=list_domains_error_mapper,
            request_options=request_options,
        )

    def update_domain(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        body: V2DomainsRequestUpdateDomain | V2DomainsRequestUpdateDomainDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainOutput, UpdateDomainErrorBody]:
        """Updates a Amazon DataZone domain.

        Args:
            identifier: The ID of the Amazon Web Services domain that is to be updated.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRequestUpdateDomain | V2DomainsRequestUpdateDomainDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDomainOutput],
            error_mapper=update_domain_error_mapper,
            request_options=request_options,
        )


class AsyncDomainsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain(
        self,
        *,
        body: V2DomainsRequest | V2DomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainOutput, CreateDomainErrorBody]:
        """Creates an Amazon DataZone domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRequest | V2DomainsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainOutput],
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    async def delete_domain(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        skip_deletion_check: bool | None = None,
        cascade_delete: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDomainOutput, DeleteDomainErrorBody]:
        """Deletes a Amazon DataZone domain.

        Args:
            identifier: The identifier of the Amazon Web Services domain that is to be deleted.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            skip_deletion_check: Specifies whether to skip the check that prevents deletion of a domain that still
                contains resources. When you use this parameter, Amazon DataZone deletes the domain but might not remove
                its associated resources, which can leave orphaned resources behind. To delete a domain and fully clean
                up its associated resources, use cascadeDelete instead. You can't use this parameter together with
                cascadeDelete.
            cascade_delete: Specifies whether to delete the domain along with all of its associated resources. When you
                use this parameter, Amazon DataZone deletes the domain and cleanly removes its associated resources
                without leaving orphaned resources behind. Amazon DataZone reports deletion progress in the
                deleteProgress field. Amazon DataZone reports any resources that it can't delete in the failureReasons
                field of the GetDomain response. You can't use this parameter together with skipDeletionCheck. If you
                don't specify a value, the default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            query_params=[
                param[str | None]("clientToken", client_token),
                param[bool | None]("skipDeletionCheck", skip_deletion_check),
                param[bool | None]("cascadeDelete", cascade_delete),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDomainOutput],
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    async def get_domain(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainOutput, GetDomainErrorBody]:
        """Gets an Amazon DataZone domain.

        Args:
            identifier: The identifier of the specified Amazon DataZone domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainOutput],
            error_mapper=get_domain_error_mapper,
            request_options=request_options,
        )

    async def list_domains(
        self,
        *,
        status: StatusListDomainsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainsOutput, ListDomainsErrorBody]:
        """Lists Amazon DataZone domains.

        Args:
            status: The status of the data source.
            max_results: The maximum number of domains to return in a single call to ListDomains. When the number of
                domains to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListDomains to list the next set of domains.
            next_token: When the number of domains is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of domains, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListDomains to list the next set of domains.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains"),
            query_params=[
                param[StatusListDomainsOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainsOutput],
            error_mapper=list_domains_error_mapper,
            request_options=request_options,
        )

    async def update_domain(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        body: V2DomainsRequestUpdateDomain | V2DomainsRequestUpdateDomainDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainOutput, UpdateDomainErrorBody]:
        """Updates a Amazon DataZone domain.

        Args:
            identifier: The ID of the Amazon Web Services domain that is to be updated.
            client_token: A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRequestUpdateDomain | V2DomainsRequestUpdateDomainDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDomainOutput],
            error_mapper=update_domain_error_mapper,
            request_options=request_options,
        )
