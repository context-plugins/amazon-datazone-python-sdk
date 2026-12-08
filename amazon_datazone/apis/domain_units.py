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
from ..errors.create_domain_unit_error import CreateDomainUnitErrorBody, create_domain_unit_error_mapper
from ..errors.delete_domain_unit_error import DeleteDomainUnitErrorBody, delete_domain_unit_error_mapper
from ..errors.get_domain_unit_error import GetDomainUnitErrorBody, get_domain_unit_error_mapper
from ..errors.list_domain_units_for_parent_error import (
    ListDomainUnitsForParentErrorBody,
    list_domain_units_for_parent_error_mapper,
)
from ..errors.update_domain_unit_error import UpdateDomainUnitErrorBody, update_domain_unit_error_mapper
from ..models.create_domain_unit_output import CreateDomainUnitOutput
from ..models.get_domain_unit_output import GetDomainUnitOutput
from ..models.list_domain_units_for_parent_output import ListDomainUnitsForParentOutput
from ..models.update_domain_unit_output import UpdateDomainUnitOutput
from ..models.v2_domains_domain_units_request import V2DomainsDomainUnitsRequest, V2DomainsDomainUnitsRequestDict
from ..models.v2_domains_domain_units_request_update_domain_unit import (
    V2DomainsDomainUnitsRequestUpdateDomainUnit,
    V2DomainsDomainUnitsRequestUpdateDomainUnitDict,
)
from ..server.server import Server


class DomainUnits:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainUnitsWithRawResponse(client, server, auth)

    def create_domain_unit(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDomainUnitsRequest | V2DomainsDomainUnitsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainUnitOutput:
        """Creates a domain unit in Amazon DataZone.

        Args:
            domain_identifier: The ID of the domain where you want to crate a domain unit.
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
            self._with_raw_response.create_domain_unit(domain_identifier, body=body, request_options=request_options)
        )

    def delete_domain_unit(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to delete a domain unit.
            identifier: The ID of the domain unit that you want to delete.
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
            self._with_raw_response.delete_domain_unit(domain_identifier, identifier, request_options=request_options)
        )

    def get_domain_unit(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDomainUnitOutput:
        """Gets the details of the specified domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to get a domain unit.
            identifier: The identifier of the domain unit that you want to get.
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
            self._with_raw_response.get_domain_unit(domain_identifier, identifier, request_options=request_options)
        )

    def list_domain_units_for_parent(
        self,
        domain_identifier: str,
        parent_domain_unit_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainUnitsForParentOutput:
        """Lists child domain units for the specified parent domain unit.

        Args:
            domain_identifier: The ID of the domain in which you want to list domain units for a parent domain unit.
            parent_domain_unit_identifier: The ID of the parent domain unit.
            max_results: The maximum number of domain units to return in a single call to ListDomainUnitsForParent. When
                the number of domain units to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListDomainUnitsForParent to list the next set
                of domain units.
            next_token: When the number of domain units is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of domain units, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDomainUnitsForParent to list the next set of domain units.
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
            self._with_raw_response.list_domain_units_for_parent(
                domain_identifier,
                parent_domain_unit_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_domain_unit(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDomainUnitsRequestUpdateDomainUnit | V2DomainsDomainUnitsRequestUpdateDomainUnitDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDomainUnitOutput:
        """Updates the domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to update a domain unit.
            identifier: The ID of the domain unit that you want to update.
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
            self._with_raw_response.update_domain_unit(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainUnitsWithRawResponse:
        return self._with_raw_response


class AsyncDomainUnits:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainUnitsWithRawResponse(client, server, auth)

    async def create_domain_unit(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDomainUnitsRequest | V2DomainsDomainUnitsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainUnitOutput:
        """Creates a domain unit in Amazon DataZone.

        Args:
            domain_identifier: The ID of the domain where you want to crate a domain unit.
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
            await self._with_raw_response.create_domain_unit(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_domain_unit(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to delete a domain unit.
            identifier: The ID of the domain unit that you want to delete.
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
            await self._with_raw_response.delete_domain_unit(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_domain_unit(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainUnitOutput:
        """Gets the details of the specified domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to get a domain unit.
            identifier: The identifier of the domain unit that you want to get.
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
            await self._with_raw_response.get_domain_unit(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_domain_units_for_parent(
        self,
        domain_identifier: str,
        parent_domain_unit_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainUnitsForParentOutput:
        """Lists child domain units for the specified parent domain unit.

        Args:
            domain_identifier: The ID of the domain in which you want to list domain units for a parent domain unit.
            parent_domain_unit_identifier: The ID of the parent domain unit.
            max_results: The maximum number of domain units to return in a single call to ListDomainUnitsForParent. When
                the number of domain units to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListDomainUnitsForParent to list the next set
                of domain units.
            next_token: When the number of domain units is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of domain units, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDomainUnitsForParent to list the next set of domain units.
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
            await self._with_raw_response.list_domain_units_for_parent(
                domain_identifier,
                parent_domain_unit_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_domain_unit(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDomainUnitsRequestUpdateDomainUnit | V2DomainsDomainUnitsRequestUpdateDomainUnitDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDomainUnitOutput:
        """Updates the domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to update a domain unit.
            identifier: The ID of the domain unit that you want to update.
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
            await self._with_raw_response.update_domain_unit(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainUnitsWithRawResponse:
        return self._with_raw_response


class DomainUnitsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain_unit(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDomainUnitsRequest | V2DomainsDomainUnitsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainUnitOutput, CreateDomainUnitErrorBody]:
        """Creates a domain unit in Amazon DataZone.

        Args:
            domain_identifier: The ID of the domain where you want to crate a domain unit.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDomainUnitsRequest | V2DomainsDomainUnitsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainUnitOutput],
            error_mapper=create_domain_unit_error_mapper,
            request_options=request_options,
        )

    def delete_domain_unit(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDomainUnitErrorBody]:
        """Deletes a domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to delete a domain unit.
            identifier: The ID of the domain unit that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_domain_unit_error_mapper,
            request_options=request_options,
        )

    def get_domain_unit(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainUnitOutput, GetDomainUnitErrorBody]:
        """Gets the details of the specified domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to get a domain unit.
            identifier: The identifier of the domain unit that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainUnitOutput],
            error_mapper=get_domain_unit_error_mapper,
            request_options=request_options,
        )

    def list_domain_units_for_parent(
        self,
        domain_identifier: str,
        parent_domain_unit_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainUnitsForParentOutput, ListDomainUnitsForParentErrorBody]:
        """Lists child domain units for the specified parent domain unit.

        Args:
            domain_identifier: The ID of the domain in which you want to list domain units for a parent domain unit.
            parent_domain_unit_identifier: The ID of the parent domain unit.
            max_results: The maximum number of domain units to return in a single call to ListDomainUnitsForParent. When
                the number of domain units to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListDomainUnitsForParent to list the next set
                of domain units.
            next_token: When the number of domain units is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of domain units, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDomainUnitsForParent to list the next set of domain units.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("parentDomainUnitIdentifier", parent_domain_unit_identifier),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainUnitsForParentOutput],
            error_mapper=list_domain_units_for_parent_error_mapper,
            request_options=request_options,
        )

    def update_domain_unit(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDomainUnitsRequestUpdateDomainUnit | V2DomainsDomainUnitsRequestUpdateDomainUnitDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainUnitOutput, UpdateDomainUnitErrorBody]:
        """Updates the domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to update a domain unit.
            identifier: The ID of the domain unit that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsDomainUnitsRequestUpdateDomainUnit | V2DomainsDomainUnitsRequestUpdateDomainUnitDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDomainUnitOutput],
            error_mapper=update_domain_unit_error_mapper,
            request_options=request_options,
        )


class AsyncDomainUnitsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain_unit(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDomainUnitsRequest | V2DomainsDomainUnitsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainUnitOutput, CreateDomainUnitErrorBody]:
        """Creates a domain unit in Amazon DataZone.

        Args:
            domain_identifier: The ID of the domain where you want to crate a domain unit.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDomainUnitsRequest | V2DomainsDomainUnitsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainUnitOutput],
            error_mapper=create_domain_unit_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_unit(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDomainUnitErrorBody]:
        """Deletes a domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to delete a domain unit.
            identifier: The ID of the domain unit that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_domain_unit_error_mapper,
            request_options=request_options,
        )

    async def get_domain_unit(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainUnitOutput, GetDomainUnitErrorBody]:
        """Gets the details of the specified domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to get a domain unit.
            identifier: The identifier of the domain unit that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainUnitOutput],
            error_mapper=get_domain_unit_error_mapper,
            request_options=request_options,
        )

    async def list_domain_units_for_parent(
        self,
        domain_identifier: str,
        parent_domain_unit_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainUnitsForParentOutput, ListDomainUnitsForParentErrorBody]:
        """Lists child domain units for the specified parent domain unit.

        Args:
            domain_identifier: The ID of the domain in which you want to list domain units for a parent domain unit.
            parent_domain_unit_identifier: The ID of the parent domain unit.
            max_results: The maximum number of domain units to return in a single call to ListDomainUnitsForParent. When
                the number of domain units to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListDomainUnitsForParent to list the next set
                of domain units.
            next_token: When the number of domain units is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of domain units, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListDomainUnitsForParent to list the next set of domain units.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("parentDomainUnitIdentifier", parent_domain_unit_identifier),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainUnitsForParentOutput],
            error_mapper=list_domain_units_for_parent_error_mapper,
            request_options=request_options,
        )

    async def update_domain_unit(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDomainUnitsRequestUpdateDomainUnit | V2DomainsDomainUnitsRequestUpdateDomainUnitDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainUnitOutput, UpdateDomainUnitErrorBody]:
        """Updates the domain unit.

        Args:
            domain_identifier: The ID of the domain where you want to update a domain unit.
            identifier: The ID of the domain unit that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/domain-units/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsDomainUnitsRequestUpdateDomainUnit | V2DomainsDomainUnitsRequestUpdateDomainUnitDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDomainUnitOutput],
            error_mapper=update_domain_unit_error_mapper,
            request_options=request_options,
        )
