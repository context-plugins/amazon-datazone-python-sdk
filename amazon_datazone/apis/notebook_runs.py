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
from ..errors.get_notebook_run_error import GetNotebookRunErrorBody, get_notebook_run_error_mapper
from ..errors.list_notebook_runs_error import ListNotebookRunsErrorBody, list_notebook_runs_error_mapper
from ..errors.start_notebook_run_error import StartNotebookRunErrorBody, start_notebook_run_error_mapper
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_list_notebook_runs import StatusListNotebookRunsOrStr
from ..models.get_notebook_run_output import GetNotebookRunOutput
from ..models.list_notebook_runs_output import ListNotebookRunsOutput
from ..models.start_notebook_run_output import StartNotebookRunOutput
from ..models.v2_domains_notebook_runs_request import V2DomainsNotebookRunsRequest, V2DomainsNotebookRunsRequestDict
from ..server.server import Server


class NotebookRuns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotebookRunsWithRawResponse(client, server, auth)

    def get_notebook_run(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetNotebookRunOutput:
        """Gets the details of a notebook run in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run
                exists.
            identifier: The identifier of the notebook run.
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
            self._with_raw_response.get_notebook_run(domain_identifier, identifier, request_options=request_options)
        )

    def list_notebook_runs(
        self,
        domain_identifier: str,
        owning_project_identifier: str,
        *,
        notebook_identifier: str | None = None,
        status: StatusListNotebookRunsOrStr | None = None,
        schedule_identifier: str | None = None,
        max_results: int | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNotebookRunsOutput:
        """Lists notebook runs in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to list notebook
                runs.
            owning_project_identifier: The identifier of the project that owns the notebook runs.
            notebook_identifier: The identifier of the notebook to filter runs by.
            status: The status to filter notebook runs by.
            schedule_identifier: The identifier of the schedule to filter notebook runs by.
            max_results: The maximum number of notebook runs to return in a single call. When the number of notebook
                runs exceeds the value of MaxResults, the response contains a NextToken value.
            sort_order: The sort order for the results.
            next_token: When the number of notebook runs is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of notebook runs, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListNotebookRuns to list the next set of notebook runs.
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
            self._with_raw_response.list_notebook_runs(
                domain_identifier,
                owning_project_identifier,
                notebook_identifier=notebook_identifier,
                status=status,
                schedule_identifier=schedule_identifier,
                max_results=max_results,
                sort_order=sort_order,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def start_notebook_run(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookRunsRequest | V2DomainsNotebookRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNotebookRunOutput:
        """Starts a notebook run in Amazon SageMaker Unified Studio. A notebook run represents the execution of an
        Amazon SageMaker notebook within a project. You can configure compute, network, timeout, and environment
        settings for the run.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is
                started.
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
            self._with_raw_response.start_notebook_run(domain_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> NotebookRunsWithRawResponse:
        return self._with_raw_response


class AsyncNotebookRuns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotebookRunsWithRawResponse(client, server, auth)

    async def get_notebook_run(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetNotebookRunOutput:
        """Gets the details of a notebook run in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run
                exists.
            identifier: The identifier of the notebook run.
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
            await self._with_raw_response.get_notebook_run(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def list_notebook_runs(
        self,
        domain_identifier: str,
        owning_project_identifier: str,
        *,
        notebook_identifier: str | None = None,
        status: StatusListNotebookRunsOrStr | None = None,
        schedule_identifier: str | None = None,
        max_results: int | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNotebookRunsOutput:
        """Lists notebook runs in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to list notebook
                runs.
            owning_project_identifier: The identifier of the project that owns the notebook runs.
            notebook_identifier: The identifier of the notebook to filter runs by.
            status: The status to filter notebook runs by.
            schedule_identifier: The identifier of the schedule to filter notebook runs by.
            max_results: The maximum number of notebook runs to return in a single call. When the number of notebook
                runs exceeds the value of MaxResults, the response contains a NextToken value.
            sort_order: The sort order for the results.
            next_token: When the number of notebook runs is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of notebook runs, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListNotebookRuns to list the next set of notebook runs.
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
            await self._with_raw_response.list_notebook_runs(
                domain_identifier,
                owning_project_identifier,
                notebook_identifier=notebook_identifier,
                status=status,
                schedule_identifier=schedule_identifier,
                max_results=max_results,
                sort_order=sort_order,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def start_notebook_run(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookRunsRequest | V2DomainsNotebookRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNotebookRunOutput:
        """Starts a notebook run in Amazon SageMaker Unified Studio. A notebook run represents the execution of an
        Amazon SageMaker notebook within a project. You can configure compute, network, timeout, and environment
        settings for the run.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is
                started.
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
            await self._with_raw_response.start_notebook_run(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNotebookRunsWithRawResponse:
        return self._with_raw_response


class NotebookRunsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_notebook_run(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetNotebookRunOutput, GetNotebookRunErrorBody]:
        """Gets the details of a notebook run in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run
                exists.
            identifier: The identifier of the notebook run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-runs/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNotebookRunOutput],
            error_mapper=get_notebook_run_error_mapper,
            request_options=request_options,
        )

    def list_notebook_runs(
        self,
        domain_identifier: str,
        owning_project_identifier: str,
        *,
        notebook_identifier: str | None = None,
        status: StatusListNotebookRunsOrStr | None = None,
        schedule_identifier: str | None = None,
        max_results: int | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotebookRunsOutput, ListNotebookRunsErrorBody]:
        """Lists notebook runs in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to list notebook
                runs.
            owning_project_identifier: The identifier of the project that owns the notebook runs.
            notebook_identifier: The identifier of the notebook to filter runs by.
            status: The status to filter notebook runs by.
            schedule_identifier: The identifier of the schedule to filter notebook runs by.
            max_results: The maximum number of notebook runs to return in a single call. When the number of notebook
                runs exceeds the value of MaxResults, the response contains a NextToken value.
            sort_order: The sort order for the results.
            next_token: When the number of notebook runs is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of notebook runs, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListNotebookRuns to list the next set of notebook runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-runs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("owningProjectIdentifier", owning_project_identifier),
                param[str | None]("notebookIdentifier", notebook_identifier),
                param[StatusListNotebookRunsOrStr | None]("status", status),
                param[str | None]("scheduleIdentifier", schedule_identifier),
                param[int | None]("maxResults", max_results),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNotebookRunsOutput],
            error_mapper=list_notebook_runs_error_mapper,
            request_options=request_options,
        )

    def start_notebook_run(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookRunsRequest | V2DomainsNotebookRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNotebookRunOutput, StartNotebookRunErrorBody]:
        """Starts a notebook run in Amazon SageMaker Unified Studio. A notebook run represents the execution of an
        Amazon SageMaker notebook within a project. You can configure compute, network, timeout, and environment
        settings for the run.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is
                started.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-runs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookRunsRequest | V2DomainsNotebookRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNotebookRunOutput],
            error_mapper=start_notebook_run_error_mapper,
            request_options=request_options,
        )


class AsyncNotebookRunsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_notebook_run(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetNotebookRunOutput, GetNotebookRunErrorBody]:
        """Gets the details of a notebook run in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run
                exists.
            identifier: The identifier of the notebook run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-runs/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNotebookRunOutput],
            error_mapper=get_notebook_run_error_mapper,
            request_options=request_options,
        )

    async def list_notebook_runs(
        self,
        domain_identifier: str,
        owning_project_identifier: str,
        *,
        notebook_identifier: str | None = None,
        status: StatusListNotebookRunsOrStr | None = None,
        schedule_identifier: str | None = None,
        max_results: int | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotebookRunsOutput, ListNotebookRunsErrorBody]:
        """Lists notebook runs in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to list notebook
                runs.
            owning_project_identifier: The identifier of the project that owns the notebook runs.
            notebook_identifier: The identifier of the notebook to filter runs by.
            status: The status to filter notebook runs by.
            schedule_identifier: The identifier of the schedule to filter notebook runs by.
            max_results: The maximum number of notebook runs to return in a single call. When the number of notebook
                runs exceeds the value of MaxResults, the response contains a NextToken value.
            sort_order: The sort order for the results.
            next_token: When the number of notebook runs is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of notebook runs, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListNotebookRuns to list the next set of notebook runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-runs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("owningProjectIdentifier", owning_project_identifier),
                param[str | None]("notebookIdentifier", notebook_identifier),
                param[StatusListNotebookRunsOrStr | None]("status", status),
                param[str | None]("scheduleIdentifier", schedule_identifier),
                param[int | None]("maxResults", max_results),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNotebookRunsOutput],
            error_mapper=list_notebook_runs_error_mapper,
            request_options=request_options,
        )

    async def start_notebook_run(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebookRunsRequest | V2DomainsNotebookRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNotebookRunOutput, StartNotebookRunErrorBody]:
        """Starts a notebook run in Amazon SageMaker Unified Studio. A notebook run represents the execution of an
        Amazon SageMaker notebook within a project. You can configure compute, network, timeout, and environment
        settings for the run.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is
                started.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebook-runs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebookRunsRequest | V2DomainsNotebookRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNotebookRunOutput],
            error_mapper=start_notebook_run_error_mapper,
            request_options=request_options,
        )
