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
from ..errors.create_user_profile_error import CreateUserProfileErrorBody, create_user_profile_error_mapper
from ..errors.get_user_profile_error import GetUserProfileErrorBody, get_user_profile_error_mapper
from ..errors.update_user_profile_error import UpdateUserProfileErrorBody, update_user_profile_error_mapper
from ..models.create_user_profile_output import CreateUserProfileOutput
from ..models.enums.type_get_user_profile import TypeGetUserProfileOrStr
from ..models.get_user_profile_output import GetUserProfileOutput
from ..models.update_user_profile_output import UpdateUserProfileOutput
from ..models.v2_domains_user_profiles_request import V2DomainsUserProfilesRequest, V2DomainsUserProfilesRequestDict
from ..models.v2_domains_user_profiles_request_update_user_profile import (
    V2DomainsUserProfilesRequestUpdateUserProfile,
    V2DomainsUserProfilesRequestUpdateUserProfileDict,
)
from ..server.server import Server


class UserProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserProfilesWithRawResponse(client, server, auth)

    def create_user_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsUserProfilesRequest | V2DomainsUserProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateUserProfileOutput:
        """Creates a user profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a user profile is created.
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
            self._with_raw_response.create_user_profile(domain_identifier, body=body, request_options=request_options)
        )

    def get_user_profile(
        self,
        domain_identifier: str,
        user_identifier: str,
        *,
        type_: TypeGetUserProfileOrStr | None = None,
        session_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetUserProfileOutput:
        """Gets a user profile in Amazon DataZone.

        Args:
            domain_identifier: the ID of the Amazon DataZone domain the data portal of which you want to get.
            user_identifier: The identifier of the user for which you want to get the user profile.
            type_: The type of the user profile.
            session_name: The session name for IAM role sessions.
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
            self._with_raw_response.get_user_profile(
                domain_identifier,
                user_identifier,
                type_=type_,
                session_name=session_name,
                request_options=request_options,
            ),
        )

    def update_user_profile(
        self,
        domain_identifier: str,
        user_identifier: str,
        *,
        body: (
            V2DomainsUserProfilesRequestUpdateUserProfile | V2DomainsUserProfilesRequestUpdateUserProfileDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateUserProfileOutput:
        """Updates the specified user profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a user profile is updated.
            user_identifier: The identifier of the user whose user profile is to be updated.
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
            self._with_raw_response.update_user_profile(
                domain_identifier, user_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> UserProfilesWithRawResponse:
        return self._with_raw_response


class AsyncUserProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserProfilesWithRawResponse(client, server, auth)

    async def create_user_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsUserProfilesRequest | V2DomainsUserProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateUserProfileOutput:
        """Creates a user profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a user profile is created.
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
            await self._with_raw_response.create_user_profile(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def get_user_profile(
        self,
        domain_identifier: str,
        user_identifier: str,
        *,
        type_: TypeGetUserProfileOrStr | None = None,
        session_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetUserProfileOutput:
        """Gets a user profile in Amazon DataZone.

        Args:
            domain_identifier: the ID of the Amazon DataZone domain the data portal of which you want to get.
            user_identifier: The identifier of the user for which you want to get the user profile.
            type_: The type of the user profile.
            session_name: The session name for IAM role sessions.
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
            await self._with_raw_response.get_user_profile(
                domain_identifier,
                user_identifier,
                type_=type_,
                session_name=session_name,
                request_options=request_options,
            ),
        )

    async def update_user_profile(
        self,
        domain_identifier: str,
        user_identifier: str,
        *,
        body: (
            V2DomainsUserProfilesRequestUpdateUserProfile | V2DomainsUserProfilesRequestUpdateUserProfileDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateUserProfileOutput:
        """Updates the specified user profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a user profile is updated.
            user_identifier: The identifier of the user whose user profile is to be updated.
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
            await self._with_raw_response.update_user_profile(
                domain_identifier, user_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUserProfilesWithRawResponse:
        return self._with_raw_response


class UserProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_user_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsUserProfilesRequest | V2DomainsUserProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUserProfileOutput, CreateUserProfileErrorBody]:
        """Creates a user profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a user profile is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/user-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsUserProfilesRequest | V2DomainsUserProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateUserProfileOutput],
            error_mapper=create_user_profile_error_mapper,
            request_options=request_options,
        )

    def get_user_profile(
        self,
        domain_identifier: str,
        user_identifier: str,
        *,
        type_: TypeGetUserProfileOrStr | None = None,
        session_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUserProfileOutput, GetUserProfileErrorBody]:
        """Gets a user profile in Amazon DataZone.

        Args:
            domain_identifier: the ID of the Amazon DataZone domain the data portal of which you want to get.
            user_identifier: The identifier of the user for which you want to get the user profile.
            type_: The type of the user profile.
            session_name: The session name for IAM role sessions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/user-profiles/{userIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("userIdentifier", user_identifier),
            ],
            query_params=[
                param[TypeGetUserProfileOrStr | None]("type", type_),
                param[str | None]("sessionName", session_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUserProfileOutput],
            error_mapper=get_user_profile_error_mapper,
            request_options=request_options,
        )

    def update_user_profile(
        self,
        domain_identifier: str,
        user_identifier: str,
        *,
        body: (
            V2DomainsUserProfilesRequestUpdateUserProfile | V2DomainsUserProfilesRequestUpdateUserProfileDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateUserProfileOutput, UpdateUserProfileErrorBody]:
        """Updates the specified user profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a user profile is updated.
            user_identifier: The identifier of the user whose user profile is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/user-profiles/{userIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("userIdentifier", user_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsUserProfilesRequestUpdateUserProfile | V2DomainsUserProfilesRequestUpdateUserProfileDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateUserProfileOutput],
            error_mapper=update_user_profile_error_mapper,
            request_options=request_options,
        )


class AsyncUserProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_user_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsUserProfilesRequest | V2DomainsUserProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUserProfileOutput, CreateUserProfileErrorBody]:
        """Creates a user profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a user profile is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/user-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsUserProfilesRequest | V2DomainsUserProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateUserProfileOutput],
            error_mapper=create_user_profile_error_mapper,
            request_options=request_options,
        )

    async def get_user_profile(
        self,
        domain_identifier: str,
        user_identifier: str,
        *,
        type_: TypeGetUserProfileOrStr | None = None,
        session_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUserProfileOutput, GetUserProfileErrorBody]:
        """Gets a user profile in Amazon DataZone.

        Args:
            domain_identifier: the ID of the Amazon DataZone domain the data portal of which you want to get.
            user_identifier: The identifier of the user for which you want to get the user profile.
            type_: The type of the user profile.
            session_name: The session name for IAM role sessions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/user-profiles/{userIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("userIdentifier", user_identifier),
            ],
            query_params=[
                param[TypeGetUserProfileOrStr | None]("type", type_),
                param[str | None]("sessionName", session_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUserProfileOutput],
            error_mapper=get_user_profile_error_mapper,
            request_options=request_options,
        )

    async def update_user_profile(
        self,
        domain_identifier: str,
        user_identifier: str,
        *,
        body: (
            V2DomainsUserProfilesRequestUpdateUserProfile | V2DomainsUserProfilesRequestUpdateUserProfileDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateUserProfileOutput, UpdateUserProfileErrorBody]:
        """Updates the specified user profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a user profile is updated.
            user_identifier: The identifier of the user whose user profile is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/user-profiles/{userIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("userIdentifier", user_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsUserProfilesRequestUpdateUserProfile | V2DomainsUserProfilesRequestUpdateUserProfileDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateUserProfileOutput],
            error_mapper=update_user_profile_error_mapper,
            request_options=request_options,
        )
