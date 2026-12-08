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
from ..errors.create_project_error import CreateProjectErrorBody, create_project_error_mapper
from ..errors.delete_project_error import DeleteProjectErrorBody, delete_project_error_mapper
from ..errors.get_project_error import GetProjectErrorBody, get_project_error_mapper
from ..errors.list_projects_error import ListProjectsErrorBody, list_projects_error_mapper
from ..errors.update_project_error import UpdateProjectErrorBody, update_project_error_mapper
from ..models.create_project_output import CreateProjectOutput
from ..models.get_project_output import GetProjectOutput
from ..models.list_projects_output import ListProjectsOutput
from ..models.update_project_output import UpdateProjectOutput
from ..models.v2_domains_projects_request import V2DomainsProjectsRequest, V2DomainsProjectsRequestDict
from ..models.v2_domains_projects_request_update_project import (
    V2DomainsProjectsRequestUpdateProject,
    V2DomainsProjectsRequestUpdateProjectDict,
)
from ..server.server import Server


class Projects:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProjectsWithRawResponse(client, server, auth)

    def create_project(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsProjectsRequest | V2DomainsProjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProjectOutput:
        """Creates an Amazon DataZone project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this project is created.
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
            self._with_raw_response.create_project(domain_identifier, body=body, request_options=request_options)
        )

    def delete_project(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        skip_deletion_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the project is deleted.
            identifier: The identifier of the project that is to be deleted.
            skip_deletion_check: Specifies the optional flag to delete all child entities within the project.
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
            self._with_raw_response.delete_project(
                domain_identifier, identifier, skip_deletion_check=skip_deletion_check, request_options=request_options
            ),
        )

    def get_project(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetProjectOutput:
        """Gets a project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the project exists.
            identifier: The ID of the project.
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
            self._with_raw_response.get_project(domain_identifier, identifier, request_options=request_options)
        )

    def list_projects(
        self,
        domain_identifier: str,
        *,
        user_identifier: str | None = None,
        group_identifier: str | None = None,
        name: str | None = None,
        project_category: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProjectsOutput:
        """Lists Amazon DataZone projects.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            user_identifier: The identifier of the Amazon DataZone user.
            group_identifier: The identifier of a group.
            name: The name of the project.
            project_category: A parameter to filter projects by their category.
            next_token: When the number of projects is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of projects, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListProjects to list the next set of projects.
            max_results: The maximum number of projects to return in a single call to ListProjects. When the number of
                projects to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListProjects to list the next set of projects.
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
            self._with_raw_response.list_projects(
                domain_identifier,
                user_identifier=user_identifier,
                group_identifier=group_identifier,
                name=name,
                project_category=project_category,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_project(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsProjectsRequestUpdateProject | V2DomainsProjectsRequestUpdateProjectDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProjectOutput:
        """Updates the specified project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where a project is being updated.
            identifier: The identifier of the project that is to be updated.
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
            self._with_raw_response.update_project(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ProjectsWithRawResponse:
        return self._with_raw_response


class AsyncProjects:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProjectsWithRawResponse(client, server, auth)

    async def create_project(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsProjectsRequest | V2DomainsProjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProjectOutput:
        """Creates an Amazon DataZone project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this project is created.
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
            await self._with_raw_response.create_project(domain_identifier, body=body, request_options=request_options)
        )

    async def delete_project(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        skip_deletion_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the project is deleted.
            identifier: The identifier of the project that is to be deleted.
            skip_deletion_check: Specifies the optional flag to delete all child entities within the project.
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
            await self._with_raw_response.delete_project(
                domain_identifier, identifier, skip_deletion_check=skip_deletion_check, request_options=request_options
            ),
        )

    async def get_project(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetProjectOutput:
        """Gets a project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the project exists.
            identifier: The ID of the project.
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
            await self._with_raw_response.get_project(domain_identifier, identifier, request_options=request_options)
        )

    async def list_projects(
        self,
        domain_identifier: str,
        *,
        user_identifier: str | None = None,
        group_identifier: str | None = None,
        name: str | None = None,
        project_category: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProjectsOutput:
        """Lists Amazon DataZone projects.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            user_identifier: The identifier of the Amazon DataZone user.
            group_identifier: The identifier of a group.
            name: The name of the project.
            project_category: A parameter to filter projects by their category.
            next_token: When the number of projects is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of projects, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListProjects to list the next set of projects.
            max_results: The maximum number of projects to return in a single call to ListProjects. When the number of
                projects to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListProjects to list the next set of projects.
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
            await self._with_raw_response.list_projects(
                domain_identifier,
                user_identifier=user_identifier,
                group_identifier=group_identifier,
                name=name,
                project_category=project_category,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_project(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsProjectsRequestUpdateProject | V2DomainsProjectsRequestUpdateProjectDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProjectOutput:
        """Updates the specified project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where a project is being updated.
            identifier: The identifier of the project that is to be updated.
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
            await self._with_raw_response.update_project(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProjectsWithRawResponse:
        return self._with_raw_response


class ProjectsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_project(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsProjectsRequest | V2DomainsProjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProjectOutput, CreateProjectErrorBody]:
        """Creates an Amazon DataZone project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this project is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsProjectsRequest | V2DomainsProjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProjectOutput],
            error_mapper=create_project_error_mapper,
            request_options=request_options,
        )

    def delete_project(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        skip_deletion_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteProjectErrorBody]:
        """Deletes a project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the project is deleted.
            identifier: The identifier of the project that is to be deleted.
            skip_deletion_check: Specifies the optional flag to delete all child entities within the project.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[bool | None]("skipDeletionCheck", skip_deletion_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_project_error_mapper,
            request_options=request_options,
        )

    def get_project(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetProjectOutput, GetProjectErrorBody]:
        """Gets a project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the project exists.
            identifier: The ID of the project.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProjectOutput],
            error_mapper=get_project_error_mapper,
            request_options=request_options,
        )

    def list_projects(
        self,
        domain_identifier: str,
        *,
        user_identifier: str | None = None,
        group_identifier: str | None = None,
        name: str | None = None,
        project_category: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectsOutput, ListProjectsErrorBody]:
        """Lists Amazon DataZone projects.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            user_identifier: The identifier of the Amazon DataZone user.
            group_identifier: The identifier of a group.
            name: The name of the project.
            project_category: A parameter to filter projects by their category.
            next_token: When the number of projects is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of projects, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListProjects to list the next set of projects.
            max_results: The maximum number of projects to return in a single call to ListProjects. When the number of
                projects to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListProjects to list the next set of projects.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("userIdentifier", user_identifier),
                param[str | None]("groupIdentifier", group_identifier),
                param[str | None]("name", name),
                param[str | None]("projectCategory", project_category),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProjectsOutput],
            error_mapper=list_projects_error_mapper,
            request_options=request_options,
        )

    def update_project(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsProjectsRequestUpdateProject | V2DomainsProjectsRequestUpdateProjectDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProjectOutput, UpdateProjectErrorBody]:
        """Updates the specified project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where a project is being updated.
            identifier: The identifier of the project that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsProjectsRequestUpdateProject | V2DomainsProjectsRequestUpdateProjectDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProjectOutput],
            error_mapper=update_project_error_mapper,
            request_options=request_options,
        )


class AsyncProjectsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_project(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsProjectsRequest | V2DomainsProjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProjectOutput, CreateProjectErrorBody]:
        """Creates an Amazon DataZone project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this project is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsProjectsRequest | V2DomainsProjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProjectOutput],
            error_mapper=create_project_error_mapper,
            request_options=request_options,
        )

    async def delete_project(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        skip_deletion_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteProjectErrorBody]:
        """Deletes a project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the project is deleted.
            identifier: The identifier of the project that is to be deleted.
            skip_deletion_check: Specifies the optional flag to delete all child entities within the project.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[bool | None]("skipDeletionCheck", skip_deletion_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_project_error_mapper,
            request_options=request_options,
        )

    async def get_project(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetProjectOutput, GetProjectErrorBody]:
        """Gets a project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the project exists.
            identifier: The ID of the project.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProjectOutput],
            error_mapper=get_project_error_mapper,
            request_options=request_options,
        )

    async def list_projects(
        self,
        domain_identifier: str,
        *,
        user_identifier: str | None = None,
        group_identifier: str | None = None,
        name: str | None = None,
        project_category: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProjectsOutput, ListProjectsErrorBody]:
        """Lists Amazon DataZone projects.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain.
            user_identifier: The identifier of the Amazon DataZone user.
            group_identifier: The identifier of a group.
            name: The name of the project.
            project_category: A parameter to filter projects by their category.
            next_token: When the number of projects is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of projects, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListProjects to list the next set of projects.
            max_results: The maximum number of projects to return in a single call to ListProjects. When the number of
                projects to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListProjects to list the next set of projects.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str | None]("userIdentifier", user_identifier),
                param[str | None]("groupIdentifier", group_identifier),
                param[str | None]("name", name),
                param[str | None]("projectCategory", project_category),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProjectsOutput],
            error_mapper=list_projects_error_mapper,
            request_options=request_options,
        )

    async def update_project(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsProjectsRequestUpdateProject | V2DomainsProjectsRequestUpdateProjectDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProjectOutput, UpdateProjectErrorBody]:
        """Updates the specified project in Amazon DataZone.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where a project is being updated.
            identifier: The identifier of the project that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/projects/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsProjectsRequestUpdateProject | V2DomainsProjectsRequestUpdateProjectDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProjectOutput],
            error_mapper=update_project_error_mapper,
            request_options=request_options,
        )
