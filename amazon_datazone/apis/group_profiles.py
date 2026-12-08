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
from ..errors.create_group_profile_error import CreateGroupProfileErrorBody, create_group_profile_error_mapper
from ..errors.get_group_profile_error import GetGroupProfileErrorBody, get_group_profile_error_mapper
from ..errors.update_group_profile_error import UpdateGroupProfileErrorBody, update_group_profile_error_mapper
from ..models.create_group_profile_output import CreateGroupProfileOutput
from ..models.get_group_profile_output import GetGroupProfileOutput
from ..models.update_group_profile_output import UpdateGroupProfileOutput
from ..models.v2_domains_group_profiles_request import V2DomainsGroupProfilesRequest, V2DomainsGroupProfilesRequestDict
from ..models.v2_domains_group_profiles_request_update_group_profile import (
    V2DomainsGroupProfilesRequestUpdateGroupProfile,
    V2DomainsGroupProfilesRequestUpdateGroupProfileDict,
)
from ..server.server import Server


class GroupProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroupProfilesWithRawResponse(client, server, auth)

    def create_group_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGroupProfilesRequest | V2DomainsGroupProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGroupProfileOutput:
        """Creates a group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the group profile is created.
            body: The request body.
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
            self._with_raw_response.create_group_profile(domain_identifier, body=body, request_options=request_options)
        )

    def get_group_profile(
        self, domain_identifier: str, group_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGroupProfileOutput:
        """Gets a group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the group profile exists.
            group_identifier: The identifier of the group profile.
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
            self._with_raw_response.get_group_profile(
                domain_identifier, group_identifier, request_options=request_options
            ),
        )

    def update_group_profile(
        self,
        domain_identifier: str,
        group_identifier: str,
        *,
        body: (
            V2DomainsGroupProfilesRequestUpdateGroupProfile | V2DomainsGroupProfilesRequestUpdateGroupProfileDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGroupProfileOutput:
        """Updates the specified group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a group profile is updated.
            group_identifier: The identifier of the group profile that is updated.
            body: The request body.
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
            self._with_raw_response.update_group_profile(
                domain_identifier, group_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GroupProfilesWithRawResponse:
        return self._with_raw_response


class AsyncGroupProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroupProfilesWithRawResponse(client, server, auth)

    async def create_group_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGroupProfilesRequest | V2DomainsGroupProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGroupProfileOutput:
        """Creates a group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the group profile is created.
            body: The request body.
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
            await self._with_raw_response.create_group_profile(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def get_group_profile(
        self, domain_identifier: str, group_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGroupProfileOutput:
        """Gets a group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the group profile exists.
            group_identifier: The identifier of the group profile.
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
            await self._with_raw_response.get_group_profile(
                domain_identifier, group_identifier, request_options=request_options
            ),
        )

    async def update_group_profile(
        self,
        domain_identifier: str,
        group_identifier: str,
        *,
        body: (
            V2DomainsGroupProfilesRequestUpdateGroupProfile | V2DomainsGroupProfilesRequestUpdateGroupProfileDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGroupProfileOutput:
        """Updates the specified group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a group profile is updated.
            group_identifier: The identifier of the group profile that is updated.
            body: The request body.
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
            await self._with_raw_response.update_group_profile(
                domain_identifier, group_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGroupProfilesWithRawResponse:
        return self._with_raw_response


class GroupProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_group_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGroupProfilesRequest | V2DomainsGroupProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupProfileOutput, CreateGroupProfileErrorBody]:
        """Creates a group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the group profile is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/group-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsGroupProfilesRequest | V2DomainsGroupProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGroupProfileOutput],
            error_mapper=create_group_profile_error_mapper,
            request_options=request_options,
        )

    def get_group_profile(
        self, domain_identifier: str, group_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupProfileOutput, GetGroupProfileErrorBody]:
        """Gets a group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the group profile exists.
            group_identifier: The identifier of the group profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/group-profiles/{groupIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("groupIdentifier", group_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGroupProfileOutput],
            error_mapper=get_group_profile_error_mapper,
            request_options=request_options,
        )

    def update_group_profile(
        self,
        domain_identifier: str,
        group_identifier: str,
        *,
        body: (
            V2DomainsGroupProfilesRequestUpdateGroupProfile | V2DomainsGroupProfilesRequestUpdateGroupProfileDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGroupProfileOutput, UpdateGroupProfileErrorBody]:
        """Updates the specified group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a group profile is updated.
            group_identifier: The identifier of the group profile that is updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/group-profiles/{groupIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("groupIdentifier", group_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsGroupProfilesRequestUpdateGroupProfile
                    | V2DomainsGroupProfilesRequestUpdateGroupProfileDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGroupProfileOutput],
            error_mapper=update_group_profile_error_mapper,
            request_options=request_options,
        )


class AsyncGroupProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_group_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGroupProfilesRequest | V2DomainsGroupProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupProfileOutput, CreateGroupProfileErrorBody]:
        """Creates a group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the group profile is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/group-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsGroupProfilesRequest | V2DomainsGroupProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGroupProfileOutput],
            error_mapper=create_group_profile_error_mapper,
            request_options=request_options,
        )

    async def get_group_profile(
        self, domain_identifier: str, group_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupProfileOutput, GetGroupProfileErrorBody]:
        """Gets a group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which the group profile exists.
            group_identifier: The identifier of the group profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/group-profiles/{groupIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("groupIdentifier", group_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGroupProfileOutput],
            error_mapper=get_group_profile_error_mapper,
            request_options=request_options,
        )

    async def update_group_profile(
        self,
        domain_identifier: str,
        group_identifier: str,
        *,
        body: (
            V2DomainsGroupProfilesRequestUpdateGroupProfile | V2DomainsGroupProfilesRequestUpdateGroupProfileDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGroupProfileOutput, UpdateGroupProfileErrorBody]:
        """Updates the specified group profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a group profile is updated.
            group_identifier: The identifier of the group profile that is updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/group-profiles/{groupIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("groupIdentifier", group_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsGroupProfilesRequestUpdateGroupProfile
                    | V2DomainsGroupProfilesRequestUpdateGroupProfileDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGroupProfileOutput],
            error_mapper=update_group_profile_error_mapper,
            request_options=request_options,
        )
