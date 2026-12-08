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
from ..errors.create_project_profile_error import CreateProjectProfileErrorBody, create_project_profile_error_mapper
from ..errors.delete_project_profile_error import DeleteProjectProfileErrorBody, delete_project_profile_error_mapper
from ..errors.get_project_profile_error import GetProjectProfileErrorBody, get_project_profile_error_mapper
from ..errors.list_project_profiles_error import ListProjectProfilesErrorBody, list_project_profiles_error_mapper
from ..errors.update_project_profile_error import UpdateProjectProfileErrorBody, update_project_profile_error_mapper
from ..models.create_project_profile_output import CreateProjectProfileOutput
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.get_project_profile_output import GetProjectProfileOutput
from ..models.list_project_profiles_output import ListProjectProfilesOutput
from ..models.update_project_profile_output import UpdateProjectProfileOutput
from ..models.v2_domains_project_profiles_request import (
    V2DomainsProjectProfilesRequest,
    V2DomainsProjectProfilesRequestDict,
)
from ..models.v2_domains_project_profiles_request_update_project_profile import (
    V2DomainsProjectProfilesRequestUpdateProjectProfile,
    V2DomainsProjectProfilesRequestUpdateProjectProfileDict,
)
from ..server.server import Server


class ProjectProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProjectProfilesWithRawResponse(client, server, auth)

    def create_project_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsProjectProfilesRequest | V2DomainsProjectProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProjectProfileOutput:
        """Creates a project profile.

        Args:
            domain_identifier: A domain ID of the project profile.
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
            self._with_raw_response.create_project_profile(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    def delete_project_profile(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a project profile.

        Args:
            domain_identifier: The ID of the domain where a project profile is deleted.
            identifier: The ID of the project profile that is deleted.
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
            self._with_raw_response.delete_project_profile(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    def get_project_profile(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetProjectProfileOutput:
        """The details of the project profile.

        Args:
            domain_identifier: The ID of the domain.
            identifier: The ID of the project profile.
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
            self._with_raw_response.get_project_profile(domain_identifier, identifier, request_options=request_options)
        )

    def list_project_profiles(
        self,
        domain_identifier: str,
        *,
        name: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProjectProfilesOutput:
        """Lists project profiles.

        Args:
            domain_identifier: The ID of the domain where you want to list project profiles.
            name: The name of a project profile.
            sort_by: Specifies by what to sort project profiles.
            sort_order: Specifies the sort order of the project profiles.
            next_token: When the number of project profiles is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of project
                profiles, the response includes a pagination token named NextToken. You can specify this NextToken value
                in a subsequent call to ListProjectProfiles to list the next set of project profiles.
            max_results: The maximum number of project profiles to return in a single call to ListProjectProfiles. When
                the number of project profiles to be listed is greater than the value of MaxResults, the response
                contains a NextToken value that you can use in a subsequent call to ListProjectProfiles to list the next
                set of project profiles.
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
            self._with_raw_response.list_project_profiles(
                domain_identifier,
                name=name,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_project_profile(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsProjectProfilesRequestUpdateProjectProfile
            | V2DomainsProjectProfilesRequestUpdateProjectProfileDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProjectProfileOutput:
        """Updates a project profile.

        Args:
            domain_identifier: The ID of the domain where a project profile is to be updated.
            identifier: The ID of a project profile that is to be updated.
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
            self._with_raw_response.update_project_profile(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ProjectProfilesWithRawResponse:
        return self._with_raw_response


class AsyncProjectProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProjectProfilesWithRawResponse(client, server, auth)

    async def create_project_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsProjectProfilesRequest | V2DomainsProjectProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProjectProfileOutput:
        """Creates a project profile.

        Args:
            domain_identifier: A domain ID of the project profile.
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
            await self._with_raw_response.create_project_profile(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_project_profile(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a project profile.

        Args:
            domain_identifier: The ID of the domain where a project profile is deleted.
            identifier: The ID of the project profile that is deleted.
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
            await self._with_raw_response.delete_project_profile(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_project_profile(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetProjectProfileOutput:
        """The details of the project profile.

        Args:
            domain_identifier: The ID of the domain.
            identifier: The ID of the project profile.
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
            await self._with_raw_response.get_project_profile(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_project_profiles(
        self,
        domain_identifier: str,
        *,
        name: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProjectProfilesOutput:
        """Lists project profiles.

        Args:
            domain_identifier: The ID of the domain where you want to list project profiles.
            name: The name of a project profile.
            sort_by: Specifies by what to sort project profiles.
            sort_order: Specifies the sort order of the project profiles.
            next_token: When the number of project profiles is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of project
                profiles, the response includes a pagination token named NextToken. You can specify this NextToken value
                in a subsequent call to ListProjectProfiles to list the next set of project profiles.
            max_results: The maximum number of project profiles to return in a single call to ListProjectProfiles. When
                the number of project profiles to be listed is greater than the value of MaxResults, the response
                contains a NextToken value that you can use in a subsequent call to ListProjectProfiles to list the next
                set of project profiles.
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
            await self._with_raw_response.list_project_profiles(
                domain_identifier,
                name=name,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_project_profile(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsProjectProfilesRequestUpdateProjectProfile
            | V2DomainsProjectProfilesRequestUpdateProjectProfileDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProjectProfileOutput:
        """Updates a project profile.

        Args:
            domain_identifier: The ID of the domain where a project profile is to be updated.
            identifier: The ID of a project profile that is to be updated.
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
            await self._with_raw_response.update_project_profile(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProjectProfilesWithRawResponse:
        return self._with_raw_response


class ProjectProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_project_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsProjectProfilesRequest | V2DomainsProjectProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProjectProfileOutput, CreateProjectProfileErrorBody]:
        """Creates a project profile.

        Args:
            domain_identifier: A domain ID of the project profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsProjectProfilesRequest | V2DomainsProjectProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProjectProfileOutput],
            error_mapper=create_project_profile_error_mapper,
            request_options=request_options,
        )

    def delete_project_profile(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteProjectProfileErrorBody]:
        """Deletes a project profile.

        Args:
            domain_identifier: The ID of the domain where a project profile is deleted.
            identifier: The ID of the project profile that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_project_profile_error_mapper,
            request_options=request_options,
        )

    def get_project_profile(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetProjectProfileOutput, GetProjectProfileErrorBody]:
        """The details of the project profile.

        Args:
            domain_identifier: The ID of the domain.
            identifier: The ID of the project profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProjectProfileOutput],
            error_mapper=get_project_profile_error_mapper,
            request_options=request_options,
        )

    def list_project_profiles(
        self,
        domain_identifier: str,
        *,
        name: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectProfilesOutput, ListProjectProfilesErrorBody]:
        """Lists project profiles.

        Args:
            domain_identifier: The ID of the domain where you want to list project profiles.
            name: The name of a project profile.
            sort_by: Specifies by what to sort project profiles.
            sort_order: Specifies the sort order of the project profiles.
            next_token: When the number of project profiles is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of project
                profiles, the response includes a pagination token named NextToken. You can specify this NextToken value
                in a subsequent call to ListProjectProfiles to list the next set of project profiles.
            max_results: The maximum number of project profiles to return in a single call to ListProjectProfiles. When
                the number of project profiles to be listed is greater than the value of MaxResults, the response
                contains a NextToken value that you can use in a subsequent call to ListProjectProfiles to list the next
                set of project profiles.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("name", name),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProjectProfilesOutput],
            error_mapper=list_project_profiles_error_mapper,
            request_options=request_options,
        )

    def update_project_profile(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsProjectProfilesRequestUpdateProjectProfile
            | V2DomainsProjectProfilesRequestUpdateProjectProfileDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProjectProfileOutput, UpdateProjectProfileErrorBody]:
        """Updates a project profile.

        Args:
            domain_identifier: The ID of the domain where a project profile is to be updated.
            identifier: The ID of a project profile that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsProjectProfilesRequestUpdateProjectProfile
                    | V2DomainsProjectProfilesRequestUpdateProjectProfileDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProjectProfileOutput],
            error_mapper=update_project_profile_error_mapper,
            request_options=request_options,
        )


class AsyncProjectProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_project_profile(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsProjectProfilesRequest | V2DomainsProjectProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProjectProfileOutput, CreateProjectProfileErrorBody]:
        """Creates a project profile.

        Args:
            domain_identifier: A domain ID of the project profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsProjectProfilesRequest | V2DomainsProjectProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProjectProfileOutput],
            error_mapper=create_project_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_project_profile(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteProjectProfileErrorBody]:
        """Deletes a project profile.

        Args:
            domain_identifier: The ID of the domain where a project profile is deleted.
            identifier: The ID of the project profile that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_project_profile_error_mapper,
            request_options=request_options,
        )

    async def get_project_profile(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetProjectProfileOutput, GetProjectProfileErrorBody]:
        """The details of the project profile.

        Args:
            domain_identifier: The ID of the domain.
            identifier: The ID of the project profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProjectProfileOutput],
            error_mapper=get_project_profile_error_mapper,
            request_options=request_options,
        )

    async def list_project_profiles(
        self,
        domain_identifier: str,
        *,
        name: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectProfilesOutput, ListProjectProfilesErrorBody]:
        """Lists project profiles.

        Args:
            domain_identifier: The ID of the domain where you want to list project profiles.
            name: The name of a project profile.
            sort_by: Specifies by what to sort project profiles.
            sort_order: Specifies the sort order of the project profiles.
            next_token: When the number of project profiles is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of project
                profiles, the response includes a pagination token named NextToken. You can specify this NextToken value
                in a subsequent call to ListProjectProfiles to list the next set of project profiles.
            max_results: The maximum number of project profiles to return in a single call to ListProjectProfiles. When
                the number of project profiles to be listed is greater than the value of MaxResults, the response
                contains a NextToken value that you can use in a subsequent call to ListProjectProfiles to list the next
                set of project profiles.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("name", name),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProjectProfilesOutput],
            error_mapper=list_project_profiles_error_mapper,
            request_options=request_options,
        )

    async def update_project_profile(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsProjectProfilesRequestUpdateProjectProfile
            | V2DomainsProjectProfilesRequestUpdateProjectProfileDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProjectProfileOutput, UpdateProjectProfileErrorBody]:
        """Updates a project profile.

        Args:
            domain_identifier: The ID of the domain where a project profile is to be updated.
            identifier: The ID of a project profile that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/project-profiles/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsProjectProfilesRequestUpdateProjectProfile
                    | V2DomainsProjectProfilesRequestUpdateProjectProfileDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProjectProfileOutput],
            error_mapper=update_project_profile_error_mapper,
            request_options=request_options,
        )
