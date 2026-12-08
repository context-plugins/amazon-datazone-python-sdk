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
from ..errors.create_environment_profile_error import (
    CreateEnvironmentProfileErrorBody,
    create_environment_profile_error_mapper,
)
from ..errors.delete_environment_profile_error import (
    DeleteEnvironmentProfileErrorBody,
    delete_environment_profile_error_mapper,
)
from ..errors.get_environment_profile_error import GetEnvironmentProfileErrorBody, get_environment_profile_error_mapper
from ..errors.list_environment_profiles_error import (
    ListEnvironmentProfilesErrorBody,
    list_environment_profiles_error_mapper,
)
from ..errors.update_environment_profile_error import (
    UpdateEnvironmentProfileErrorBody,
    update_environment_profile_error_mapper,
)
from ..models.create_environment_profile_output import CreateEnvironmentProfileOutput
from ..models.get_environment_profile_output import GetEnvironmentProfileOutput
from ..models.list_environment_profiles_output import ListEnvironmentProfilesOutput
from ..models.update_environment_profile_output import UpdateEnvironmentProfileOutput
from ..models.v2_domains_environment_profiles_request import (
    V2DomainsEnvironmentProfilesRequest,
    V2DomainsEnvironmentProfilesRequestDict,
)
from ..models.v2_domains_environment_profiles_request_update_environment_profile import (
    V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile,
    V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict,
)
from ..server.server import Server


class EnvironmentProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnvironmentProfilesWithRawResponse(client, server, auth)

    def create_environment_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentProfilesRequest | V2DomainsEnvironmentProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentProfileOutput:
        """Creates an Amazon DataZone environment profile.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment profile is created.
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
            self._with_raw_response.create_environment_profile(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    def delete_environment_profile(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an environment profile in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment profile is deleted.
            identifier: The ID of the environment profile that is deleted.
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
            self._with_raw_response.delete_environment_profile(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def get_environment_profile(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEnvironmentProfileOutput:
        """Gets an evinronment profile in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment profile exists.
            identifier: The ID of the environment profile.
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
            self._with_raw_response.get_environment_profile(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def list_environment_profiles(
        self,
        domain_identifier: str,
        *,
        aws_account_id: str | None = None,
        aws_account_region: str | None = None,
        environment_blueprint_identifier: str | None = None,
        project_identifier: str | None = None,
        name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEnvironmentProfilesOutput:
        """Lists Amazon DataZone environment profiles.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            aws_account_id: The identifier of the Amazon Web Services account where you want to list environment
                profiles.
            aws_account_region: The Amazon Web Services region where you want to list environment profiles.
            environment_blueprint_identifier: The identifier of the blueprint that was used to create the environment
                profiles that you want to list.
            project_identifier: The identifier of the Amazon DataZone project.
            name: Value sent with the request.
            next_token: When the number of environment profiles is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                environment profiles, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListEnvironmentProfiles to list the next set of environment
                profiles.
            max_results: The maximum number of environment profiles to return in a single call to
                ListEnvironmentProfiles. When the number of environment profiles to be listed is greater than the value
                of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListEnvironmentProfiles to list the next set of environment profiles.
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
            self._with_raw_response.list_environment_profiles(
                domain_identifier,
                aws_account_id=aws_account_id,
                aws_account_region=aws_account_region,
                environment_blueprint_identifier=environment_blueprint_identifier,
                project_identifier=project_identifier,
                name=name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_environment_profile(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile
            | V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentProfileOutput:
        """Updates the specified environment profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which an environment profile is to be
                updated.
            identifier: The identifier of the environment profile that is to be updated.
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
            self._with_raw_response.update_environment_profile(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EnvironmentProfilesWithRawResponse:
        return self._with_raw_response


class AsyncEnvironmentProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnvironmentProfilesWithRawResponse(client, server, auth)

    async def create_environment_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentProfilesRequest | V2DomainsEnvironmentProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentProfileOutput:
        """Creates an Amazon DataZone environment profile.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment profile is created.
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
            await self._with_raw_response.create_environment_profile(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_environment_profile(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an environment profile in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment profile is deleted.
            identifier: The ID of the environment profile that is deleted.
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
            await self._with_raw_response.delete_environment_profile(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_environment_profile(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEnvironmentProfileOutput:
        """Gets an evinronment profile in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment profile exists.
            identifier: The ID of the environment profile.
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
            await self._with_raw_response.get_environment_profile(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_environment_profiles(
        self,
        domain_identifier: str,
        *,
        aws_account_id: str | None = None,
        aws_account_region: str | None = None,
        environment_blueprint_identifier: str | None = None,
        project_identifier: str | None = None,
        name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEnvironmentProfilesOutput:
        """Lists Amazon DataZone environment profiles.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            aws_account_id: The identifier of the Amazon Web Services account where you want to list environment
                profiles.
            aws_account_region: The Amazon Web Services region where you want to list environment profiles.
            environment_blueprint_identifier: The identifier of the blueprint that was used to create the environment
                profiles that you want to list.
            project_identifier: The identifier of the Amazon DataZone project.
            name: Value sent with the request.
            next_token: When the number of environment profiles is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                environment profiles, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListEnvironmentProfiles to list the next set of environment
                profiles.
            max_results: The maximum number of environment profiles to return in a single call to
                ListEnvironmentProfiles. When the number of environment profiles to be listed is greater than the value
                of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListEnvironmentProfiles to list the next set of environment profiles.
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
            await self._with_raw_response.list_environment_profiles(
                domain_identifier,
                aws_account_id=aws_account_id,
                aws_account_region=aws_account_region,
                environment_blueprint_identifier=environment_blueprint_identifier,
                project_identifier=project_identifier,
                name=name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_environment_profile(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile
            | V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentProfileOutput:
        """Updates the specified environment profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which an environment profile is to be
                updated.
            identifier: The identifier of the environment profile that is to be updated.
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
            await self._with_raw_response.update_environment_profile(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEnvironmentProfilesWithRawResponse:
        return self._with_raw_response


class EnvironmentProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_environment_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentProfilesRequest | V2DomainsEnvironmentProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentProfileOutput, CreateEnvironmentProfileErrorBody]:
        """Creates an Amazon DataZone environment profile.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment profile is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsEnvironmentProfilesRequest | V2DomainsEnvironmentProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEnvironmentProfileOutput],
            error_mapper=create_environment_profile_error_mapper,
            request_options=request_options,
        )

    def delete_environment_profile(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteEnvironmentProfileErrorBody]:
        """Deletes an environment profile in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment profile is deleted.
            identifier: The ID of the environment profile that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_environment_profile_error_mapper,
            request_options=request_options,
        )

    def get_environment_profile(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEnvironmentProfileOutput, GetEnvironmentProfileErrorBody]:
        """Gets an evinronment profile in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment profile exists.
            identifier: The ID of the environment profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnvironmentProfileOutput],
            error_mapper=get_environment_profile_error_mapper,
            request_options=request_options,
        )

    def list_environment_profiles(
        self,
        domain_identifier: str,
        *,
        aws_account_id: str | None = None,
        aws_account_region: str | None = None,
        environment_blueprint_identifier: str | None = None,
        project_identifier: str | None = None,
        name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentProfilesOutput, ListEnvironmentProfilesErrorBody]:
        """Lists Amazon DataZone environment profiles.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            aws_account_id: The identifier of the Amazon Web Services account where you want to list environment
                profiles.
            aws_account_region: The Amazon Web Services region where you want to list environment profiles.
            environment_blueprint_identifier: The identifier of the blueprint that was used to create the environment
                profiles that you want to list.
            project_identifier: The identifier of the Amazon DataZone project.
            name: Value sent with the request.
            next_token: When the number of environment profiles is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                environment profiles, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListEnvironmentProfiles to list the next set of environment
                profiles.
            max_results: The maximum number of environment profiles to return in a single call to
                ListEnvironmentProfiles. When the number of environment profiles to be listed is greater than the value
                of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListEnvironmentProfiles to list the next set of environment profiles.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("awsAccountId", aws_account_id),
                param[str | None]("awsAccountRegion", aws_account_region),
                param[str | None]("environmentBlueprintIdentifier", environment_blueprint_identifier),
                param[str | None]("projectIdentifier", project_identifier),
                param[str | None]("name", name),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnvironmentProfilesOutput],
            error_mapper=list_environment_profiles_error_mapper,
            request_options=request_options,
        )

    def update_environment_profile(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile
            | V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentProfileOutput, UpdateEnvironmentProfileErrorBody]:
        """Updates the specified environment profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which an environment profile is to be
                updated.
            identifier: The identifier of the environment profile that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile
                    | V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEnvironmentProfileOutput],
            error_mapper=update_environment_profile_error_mapper,
            request_options=request_options,
        )


class AsyncEnvironmentProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_environment_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsEnvironmentProfilesRequest | V2DomainsEnvironmentProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentProfileOutput, CreateEnvironmentProfileErrorBody]:
        """Creates an Amazon DataZone environment profile.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment profile is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsEnvironmentProfilesRequest | V2DomainsEnvironmentProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEnvironmentProfileOutput],
            error_mapper=create_environment_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_environment_profile(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteEnvironmentProfileErrorBody]:
        """Deletes an environment profile in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the environment profile is deleted.
            identifier: The ID of the environment profile that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_environment_profile_error_mapper,
            request_options=request_options,
        )

    async def get_environment_profile(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEnvironmentProfileOutput, GetEnvironmentProfileErrorBody]:
        """Gets an evinronment profile in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this environment profile exists.
            identifier: The ID of the environment profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnvironmentProfileOutput],
            error_mapper=get_environment_profile_error_mapper,
            request_options=request_options,
        )

    async def list_environment_profiles(
        self,
        domain_identifier: str,
        *,
        aws_account_id: str | None = None,
        aws_account_region: str | None = None,
        environment_blueprint_identifier: str | None = None,
        project_identifier: str | None = None,
        name: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentProfilesOutput, ListEnvironmentProfilesErrorBody]:
        """Lists Amazon DataZone environment profiles.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            aws_account_id: The identifier of the Amazon Web Services account where you want to list environment
                profiles.
            aws_account_region: The Amazon Web Services region where you want to list environment profiles.
            environment_blueprint_identifier: The identifier of the blueprint that was used to create the environment
                profiles that you want to list.
            project_identifier: The identifier of the Amazon DataZone project.
            name: Value sent with the request.
            next_token: When the number of environment profiles is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of
                environment profiles, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListEnvironmentProfiles to list the next set of environment
                profiles.
            max_results: The maximum number of environment profiles to return in a single call to
                ListEnvironmentProfiles. When the number of environment profiles to be listed is greater than the value
                of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListEnvironmentProfiles to list the next set of environment profiles.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("awsAccountId", aws_account_id),
                param[str | None]("awsAccountRegion", aws_account_region),
                param[str | None]("environmentBlueprintIdentifier", environment_blueprint_identifier),
                param[str | None]("projectIdentifier", project_identifier),
                param[str | None]("name", name),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnvironmentProfilesOutput],
            error_mapper=list_environment_profiles_error_mapper,
            request_options=request_options,
        )

    async def update_environment_profile(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile
            | V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentProfileOutput, UpdateEnvironmentProfileErrorBody]:
        """Updates the specified environment profile in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which an environment profile is to be
                updated.
            identifier: The identifier of the environment profile that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/environment-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile
                    | V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEnvironmentProfileOutput],
            error_mapper=update_environment_profile_error_mapper,
            request_options=request_options,
        )
