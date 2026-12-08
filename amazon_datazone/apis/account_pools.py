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
from ..errors.create_account_pool_error import CreateAccountPoolErrorBody, create_account_pool_error_mapper
from ..errors.delete_account_pool_error import DeleteAccountPoolErrorBody, delete_account_pool_error_mapper
from ..errors.get_account_pool_error import GetAccountPoolErrorBody, get_account_pool_error_mapper
from ..errors.list_account_pools_error import ListAccountPoolsErrorBody, list_account_pools_error_mapper
from ..errors.update_account_pool_error import UpdateAccountPoolErrorBody, update_account_pool_error_mapper
from ..models.create_account_pool_output import CreateAccountPoolOutput
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.get_account_pool_output import GetAccountPoolOutput
from ..models.list_account_pools_output import ListAccountPoolsOutput
from ..models.update_account_pool_output import UpdateAccountPoolOutput
from ..models.v2_domains_account_pools_request import V2DomainsAccountPoolsRequest, V2DomainsAccountPoolsRequestDict
from ..models.v2_domains_account_pools_request_update_account_pool import (
    V2DomainsAccountPoolsRequestUpdateAccountPool,
    V2DomainsAccountPoolsRequestUpdateAccountPoolDict,
)
from ..server.server import Server


class AccountPools:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountPoolsWithRawResponse(client, server, auth)

    def create_account_pool(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAccountPoolsRequest | V2DomainsAccountPoolsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAccountPoolOutput:
        """Creates an account pool.

        Args:
            domain_identifier: The ID of the domain where the account pool is created.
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
            self._with_raw_response.create_account_pool(domain_identifier, body=body, request_options=request_options)
        )

    def delete_account_pool(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an account pool.

        Args:
            domain_identifier: The ID of the domain where the account pool is deleted.
            identifier: The ID of the account pool to be deleted.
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
            self._with_raw_response.delete_account_pool(domain_identifier, identifier, request_options=request_options)
        )

    def get_account_pool(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAccountPoolOutput:
        """Gets the details of the account pool.

        Args:
            domain_identifier: The ID of the domain in which the account pool lives whose details are to be displayed.
            identifier: The ID of the account pool whose details are to be displayed.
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
            self._with_raw_response.get_account_pool(domain_identifier, identifier, request_options=request_options)
        )

    def list_account_pools(
        self,
        domain_identifier: str,
        *,
        name: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccountPoolsOutput:
        """Lists existing account pools.

        Args:
            domain_identifier: The ID of the domain where exsting account pools are to be listed.
            name: The name of the account pool to be listed.
            sort_by: The sort by mechanism in which the existing account pools are to be listed.
            sort_order: The sort order in which the existing account pools are to be listed.
            next_token: When the number of account pools is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of account pools, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListAccountPools to list the next set of account pools.
            max_results: The maximum number of account pools to return in a single call to ListAccountPools. When the
                number of account pools to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAccountPools to list the next set of
                account pools.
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
            self._with_raw_response.list_account_pools(
                domain_identifier,
                name=name,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_account_pool(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsAccountPoolsRequestUpdateAccountPool | V2DomainsAccountPoolsRequestUpdateAccountPoolDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAccountPoolOutput:
        """Updates the account pool.

        Args:
            domain_identifier: The domain ID where the account pool that is to be updated lives.
            identifier: The ID of the account pool that is to be updated.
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
            self._with_raw_response.update_account_pool(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AccountPoolsWithRawResponse:
        return self._with_raw_response


class AsyncAccountPools:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountPoolsWithRawResponse(client, server, auth)

    async def create_account_pool(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAccountPoolsRequest | V2DomainsAccountPoolsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAccountPoolOutput:
        """Creates an account pool.

        Args:
            domain_identifier: The ID of the domain where the account pool is created.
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
            await self._with_raw_response.create_account_pool(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_account_pool(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an account pool.

        Args:
            domain_identifier: The ID of the domain where the account pool is deleted.
            identifier: The ID of the account pool to be deleted.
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
            await self._with_raw_response.delete_account_pool(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_account_pool(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAccountPoolOutput:
        """Gets the details of the account pool.

        Args:
            domain_identifier: The ID of the domain in which the account pool lives whose details are to be displayed.
            identifier: The ID of the account pool whose details are to be displayed.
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
            await self._with_raw_response.get_account_pool(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_account_pools(
        self,
        domain_identifier: str,
        *,
        name: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccountPoolsOutput:
        """Lists existing account pools.

        Args:
            domain_identifier: The ID of the domain where exsting account pools are to be listed.
            name: The name of the account pool to be listed.
            sort_by: The sort by mechanism in which the existing account pools are to be listed.
            sort_order: The sort order in which the existing account pools are to be listed.
            next_token: When the number of account pools is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of account pools, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListAccountPools to list the next set of account pools.
            max_results: The maximum number of account pools to return in a single call to ListAccountPools. When the
                number of account pools to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAccountPools to list the next set of
                account pools.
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
            await self._with_raw_response.list_account_pools(
                domain_identifier,
                name=name,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_account_pool(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsAccountPoolsRequestUpdateAccountPool | V2DomainsAccountPoolsRequestUpdateAccountPoolDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAccountPoolOutput:
        """Updates the account pool.

        Args:
            domain_identifier: The domain ID where the account pool that is to be updated lives.
            identifier: The ID of the account pool that is to be updated.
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
            await self._with_raw_response.update_account_pool(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccountPoolsWithRawResponse:
        return self._with_raw_response


class AccountPoolsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_account_pool(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAccountPoolsRequest | V2DomainsAccountPoolsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAccountPoolOutput, CreateAccountPoolErrorBody]:
        """Creates an account pool.

        Args:
            domain_identifier: The ID of the domain where the account pool is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAccountPoolsRequest | V2DomainsAccountPoolsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAccountPoolOutput],
            error_mapper=create_account_pool_error_mapper,
            request_options=request_options,
        )

    def delete_account_pool(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAccountPoolErrorBody]:
        """Deletes an account pool.

        Args:
            domain_identifier: The ID of the domain where the account pool is deleted.
            identifier: The ID of the account pool to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_account_pool_error_mapper,
            request_options=request_options,
        )

    def get_account_pool(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAccountPoolOutput, GetAccountPoolErrorBody]:
        """Gets the details of the account pool.

        Args:
            domain_identifier: The ID of the domain in which the account pool lives whose details are to be displayed.
            identifier: The ID of the account pool whose details are to be displayed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAccountPoolOutput],
            error_mapper=get_account_pool_error_mapper,
            request_options=request_options,
        )

    def list_account_pools(
        self,
        domain_identifier: str,
        *,
        name: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountPoolsOutput, ListAccountPoolsErrorBody]:
        """Lists existing account pools.

        Args:
            domain_identifier: The ID of the domain where exsting account pools are to be listed.
            name: The name of the account pool to be listed.
            sort_by: The sort by mechanism in which the existing account pools are to be listed.
            sort_order: The sort order in which the existing account pools are to be listed.
            next_token: When the number of account pools is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of account pools, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListAccountPools to list the next set of account pools.
            max_results: The maximum number of account pools to return in a single call to ListAccountPools. When the
                number of account pools to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAccountPools to list the next set of
                account pools.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("name", name),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAccountPoolsOutput],
            error_mapper=list_account_pools_error_mapper,
            request_options=request_options,
        )

    def update_account_pool(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsAccountPoolsRequestUpdateAccountPool | V2DomainsAccountPoolsRequestUpdateAccountPoolDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAccountPoolOutput, UpdateAccountPoolErrorBody]:
        """Updates the account pool.

        Args:
            domain_identifier: The domain ID where the account pool that is to be updated lives.
            identifier: The ID of the account pool that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsAccountPoolsRequestUpdateAccountPool | V2DomainsAccountPoolsRequestUpdateAccountPoolDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAccountPoolOutput],
            error_mapper=update_account_pool_error_mapper,
            request_options=request_options,
        )


class AsyncAccountPoolsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_account_pool(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAccountPoolsRequest | V2DomainsAccountPoolsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAccountPoolOutput, CreateAccountPoolErrorBody]:
        """Creates an account pool.

        Args:
            domain_identifier: The ID of the domain where the account pool is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAccountPoolsRequest | V2DomainsAccountPoolsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAccountPoolOutput],
            error_mapper=create_account_pool_error_mapper,
            request_options=request_options,
        )

    async def delete_account_pool(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAccountPoolErrorBody]:
        """Deletes an account pool.

        Args:
            domain_identifier: The ID of the domain where the account pool is deleted.
            identifier: The ID of the account pool to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_account_pool_error_mapper,
            request_options=request_options,
        )

    async def get_account_pool(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAccountPoolOutput, GetAccountPoolErrorBody]:
        """Gets the details of the account pool.

        Args:
            domain_identifier: The ID of the domain in which the account pool lives whose details are to be displayed.
            identifier: The ID of the account pool whose details are to be displayed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAccountPoolOutput],
            error_mapper=get_account_pool_error_mapper,
            request_options=request_options,
        )

    async def list_account_pools(
        self,
        domain_identifier: str,
        *,
        name: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountPoolsOutput, ListAccountPoolsErrorBody]:
        """Lists existing account pools.

        Args:
            domain_identifier: The ID of the domain where exsting account pools are to be listed.
            name: The name of the account pool to be listed.
            sort_by: The sort by mechanism in which the existing account pools are to be listed.
            sort_order: The sort order in which the existing account pools are to be listed.
            next_token: When the number of account pools is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of account pools, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListAccountPools to list the next set of account pools.
            max_results: The maximum number of account pools to return in a single call to ListAccountPools. When the
                number of account pools to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAccountPools to list the next set of
                account pools.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("name", name),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAccountPoolsOutput],
            error_mapper=list_account_pools_error_mapper,
            request_options=request_options,
        )

    async def update_account_pool(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsAccountPoolsRequestUpdateAccountPool | V2DomainsAccountPoolsRequestUpdateAccountPoolDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAccountPoolOutput, UpdateAccountPoolErrorBody]:
        """Updates the account pool.

        Args:
            domain_identifier: The domain ID where the account pool that is to be updated lives.
            identifier: The ID of the account pool that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/account-pools/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsAccountPoolsRequestUpdateAccountPool | V2DomainsAccountPoolsRequestUpdateAccountPoolDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAccountPoolOutput],
            error_mapper=update_account_pool_error_mapper,
            request_options=request_options,
        )
