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
from ..errors.create_designation_error import CreateDesignationErrorBody, create_designation_error_mapper
from ..errors.delete_designation_error import DeleteDesignationErrorBody, delete_designation_error_mapper
from ..errors.get_designation_error import GetDesignationErrorBody, get_designation_error_mapper
from ..errors.list_designations_error import ListDesignationsErrorBody, list_designations_error_mapper
from ..errors.update_designation_error import UpdateDesignationErrorBody, update_designation_error_mapper
from ..models.create_designation_output import CreateDesignationOutput
from ..models.get_designation_output import GetDesignationOutput
from ..models.list_designations_output import ListDesignationsOutput
from ..models.update_designation_output import UpdateDesignationOutput
from ..models.v2_domains_designations_request import V2DomainsDesignationsRequest, V2DomainsDesignationsRequestDict
from ..models.v2_domains_designations_request_update_designation import (
    V2DomainsDesignationsRequestUpdateDesignation,
    V2DomainsDesignationsRequestUpdateDesignationDict,
)
from ..server.server import Server


class Designations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DesignationsWithRawResponse(client, server, auth)

    def create_designation(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDesignationsRequest | V2DomainsDesignationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDesignationOutput:
        """Creates a new user-defined designation with a Cedar permit policy. The designation defines a named role that
        can be assigned to project members through CreateProjectMembership or granted through AddPolicyGrant.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the designation is created.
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
            self._with_raw_response.create_designation(domain_identifier, body=body, request_options=request_options)
        )

    def delete_designation(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a user-created designation. Managed designations cannot be deleted. The call fails if the designation
        has deletionProtection enabled or if any project member still holds it. This operation is idempotent.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation to delete.
            identifier: The unique ID of the designation to delete.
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
            self._with_raw_response.delete_designation(domain_identifier, identifier, request_options=request_options)
        )

    def get_designation(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDesignationOutput:
        """Gets the details of a designation, including its Cedar permit policy. Returns the full designation record for
        both system-managed and user-created designations.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation.
            identifier: The unique ID of the designation to retrieve.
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
            self._with_raw_response.get_designation(domain_identifier, identifier, request_options=request_options)
        )

    def list_designations(
        self,
        domain_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDesignationsOutput:
        """Lists the designations in a domain. The response returns system-managed designations first, followed by
        user-created designations in alphabetical order by name. Results are paginated. Use nextToken to retrieve
        additional pages of results.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designations to list.
            next_token: If the results exceed the value of MaxResults, the previous call returns a pagination token.
                Specify this token in a subsequent call to ListDesignations to retrieve the next set of results. If not
                specified, the operation returns the first page of results.
            max_results: The maximum number of designations to return in a single call to ListDesignations. If the
                number of designations exceeds MaxResults, the response includes a NextToken value. Use that token in a
                subsequent call to ListDesignations to retrieve the next set of designations. The default value is 20.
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
            self._with_raw_response.list_designations(
                domain_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_designation(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDesignationsRequestUpdateDesignation | V2DomainsDesignationsRequestUpdateDesignationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDesignationOutput:
        """Updates an existing user-created designation. Managed designations cannot be modified. Omit a field to leave
        its current value unchanged.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation to update.
            identifier: The unique ID of the designation to update.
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
            self._with_raw_response.update_designation(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DesignationsWithRawResponse:
        return self._with_raw_response


class AsyncDesignations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDesignationsWithRawResponse(client, server, auth)

    async def create_designation(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDesignationsRequest | V2DomainsDesignationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDesignationOutput:
        """Creates a new user-defined designation with a Cedar permit policy. The designation defines a named role that
        can be assigned to project members through CreateProjectMembership or granted through AddPolicyGrant.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the designation is created.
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
            await self._with_raw_response.create_designation(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_designation(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a user-created designation. Managed designations cannot be deleted. The call fails if the designation
        has deletionProtection enabled or if any project member still holds it. This operation is idempotent.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation to delete.
            identifier: The unique ID of the designation to delete.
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
            await self._with_raw_response.delete_designation(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_designation(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDesignationOutput:
        """Gets the details of a designation, including its Cedar permit policy. Returns the full designation record for
        both system-managed and user-created designations.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation.
            identifier: The unique ID of the designation to retrieve.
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
            await self._with_raw_response.get_designation(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_designations(
        self,
        domain_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDesignationsOutput:
        """Lists the designations in a domain. The response returns system-managed designations first, followed by
        user-created designations in alphabetical order by name. Results are paginated. Use nextToken to retrieve
        additional pages of results.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designations to list.
            next_token: If the results exceed the value of MaxResults, the previous call returns a pagination token.
                Specify this token in a subsequent call to ListDesignations to retrieve the next set of results. If not
                specified, the operation returns the first page of results.
            max_results: The maximum number of designations to return in a single call to ListDesignations. If the
                number of designations exceeds MaxResults, the response includes a NextToken value. Use that token in a
                subsequent call to ListDesignations to retrieve the next set of designations. The default value is 20.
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
            await self._with_raw_response.list_designations(
                domain_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_designation(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDesignationsRequestUpdateDesignation | V2DomainsDesignationsRequestUpdateDesignationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDesignationOutput:
        """Updates an existing user-created designation. Managed designations cannot be modified. Omit a field to leave
        its current value unchanged.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation to update.
            identifier: The unique ID of the designation to update.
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
            await self._with_raw_response.update_designation(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDesignationsWithRawResponse:
        return self._with_raw_response


class DesignationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_designation(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDesignationsRequest | V2DomainsDesignationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDesignationOutput, CreateDesignationErrorBody]:
        """Creates a new user-defined designation with a Cedar permit policy. The designation defines a named role that
        can be assigned to project members through CreateProjectMembership or granted through AddPolicyGrant.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the designation is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDesignationsRequest | V2DomainsDesignationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDesignationOutput],
            error_mapper=create_designation_error_mapper,
            request_options=request_options,
        )

    def delete_designation(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDesignationErrorBody]:
        """Deletes a user-created designation. Managed designations cannot be deleted. The call fails if the designation
        has deletionProtection enabled or if any project member still holds it. This operation is idempotent.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation to delete.
            identifier: The unique ID of the designation to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_designation_error_mapper,
            request_options=request_options,
        )

    def get_designation(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDesignationOutput, GetDesignationErrorBody]:
        """Gets the details of a designation, including its Cedar permit policy. Returns the full designation record for
        both system-managed and user-created designations.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation.
            identifier: The unique ID of the designation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDesignationOutput],
            error_mapper=get_designation_error_mapper,
            request_options=request_options,
        )

    def list_designations(
        self,
        domain_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDesignationsOutput, ListDesignationsErrorBody]:
        """Lists the designations in a domain. The response returns system-managed designations first, followed by
        user-created designations in alphabetical order by name. Results are paginated. Use nextToken to retrieve
        additional pages of results.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designations to list.
            next_token: If the results exceed the value of MaxResults, the previous call returns a pagination token.
                Specify this token in a subsequent call to ListDesignations to retrieve the next set of results. If not
                specified, the operation returns the first page of results.
            max_results: The maximum number of designations to return in a single call to ListDesignations. If the
                number of designations exceeds MaxResults, the response includes a NextToken value. Use that token in a
                subsequent call to ListDesignations to retrieve the next set of designations. The default value is 20.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDesignationsOutput],
            error_mapper=list_designations_error_mapper,
            request_options=request_options,
        )

    def update_designation(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDesignationsRequestUpdateDesignation | V2DomainsDesignationsRequestUpdateDesignationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDesignationOutput, UpdateDesignationErrorBody]:
        """Updates an existing user-created designation. Managed designations cannot be modified. Omit a field to leave
        its current value unchanged.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation to update.
            identifier: The unique ID of the designation to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsDesignationsRequestUpdateDesignation | V2DomainsDesignationsRequestUpdateDesignationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDesignationOutput],
            error_mapper=update_designation_error_mapper,
            request_options=request_options,
        )


class AsyncDesignationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_designation(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDesignationsRequest | V2DomainsDesignationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDesignationOutput, CreateDesignationErrorBody]:
        """Creates a new user-defined designation with a Cedar permit policy. The designation defines a named role that
        can be assigned to project members through CreateProjectMembership or granted through AddPolicyGrant.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the designation is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDesignationsRequest | V2DomainsDesignationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDesignationOutput],
            error_mapper=create_designation_error_mapper,
            request_options=request_options,
        )

    async def delete_designation(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDesignationErrorBody]:
        """Deletes a user-created designation. Managed designations cannot be deleted. The call fails if the designation
        has deletionProtection enabled or if any project member still holds it. This operation is idempotent.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation to delete.
            identifier: The unique ID of the designation to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_designation_error_mapper,
            request_options=request_options,
        )

    async def get_designation(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDesignationOutput, GetDesignationErrorBody]:
        """Gets the details of a designation, including its Cedar permit policy. Returns the full designation record for
        both system-managed and user-created designations.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation.
            identifier: The unique ID of the designation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDesignationOutput],
            error_mapper=get_designation_error_mapper,
            request_options=request_options,
        )

    async def list_designations(
        self,
        domain_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDesignationsOutput, ListDesignationsErrorBody]:
        """Lists the designations in a domain. The response returns system-managed designations first, followed by
        user-created designations in alphabetical order by name. Results are paginated. Use nextToken to retrieve
        additional pages of results.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designations to list.
            next_token: If the results exceed the value of MaxResults, the previous call returns a pagination token.
                Specify this token in a subsequent call to ListDesignations to retrieve the next set of results. If not
                specified, the operation returns the first page of results.
            max_results: The maximum number of designations to return in a single call to ListDesignations. If the
                number of designations exceeds MaxResults, the response includes a NextToken value. Use that token in a
                subsequent call to ListDesignations to retrieve the next set of designations. The default value is 20.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDesignationsOutput],
            error_mapper=list_designations_error_mapper,
            request_options=request_options,
        )

    async def update_designation(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsDesignationsRequestUpdateDesignation | V2DomainsDesignationsRequestUpdateDesignationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDesignationOutput, UpdateDesignationErrorBody]:
        """Updates an existing user-created designation. Managed designations cannot be modified. Omit a field to leave
        its current value unchanged.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain that contains the designation to update.
            identifier: The unique ID of the designation to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/designations/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsDesignationsRequestUpdateDesignation | V2DomainsDesignationsRequestUpdateDesignationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDesignationOutput],
            error_mapper=update_designation_error_mapper,
            request_options=request_options,
        )
