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
from ..errors.list_data_source_runs_error import ListDataSourceRunsErrorBody, list_data_source_runs_error_mapper
from ..errors.list_job_runs_error import ListJobRunsErrorBody, list_job_runs_error_mapper
from ..errors.start_data_source_run_error import StartDataSourceRunErrorBody, start_data_source_run_error_mapper
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_list_data_source_runs import StatusListDataSourceRunsOrStr
from ..models.enums.status_list_job_runs import StatusListJobRunsOrStr
from ..models.list_data_source_runs_output import ListDataSourceRunsOutput
from ..models.list_job_runs_output import ListJobRunsOutput
from ..models.start_data_source_run_output import StartDataSourceRunOutput
from ..models.v2_domains_data_sources_runs_request import (
    V2DomainsDataSourcesRunsRequest,
    V2DomainsDataSourcesRunsRequestDict,
)
from ..server.server import Server


class Runs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RunsWithRawResponse(client, server, auth)

    def list_data_source_runs(
        self,
        domain_identifier: str,
        data_source_identifier: str,
        *,
        status: StatusListDataSourceRunsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSourceRunsOutput:
        """Lists data source runs in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to invoke the ListDataSourceRuns
                action.
            data_source_identifier: The identifier of the data source.
            status: The status of the data source.
            next_token: When the number of runs is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of runs, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListDataSourceRuns to list the next set of runs.
            max_results: The maximum number of runs to return in a single call to ListDataSourceRuns. When the number of
                runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that
                you can use in a subsequent call to ListDataSourceRuns to list the next set of runs.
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
            self._with_raw_response.list_data_source_runs(
                domain_identifier,
                data_source_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_job_runs(
        self,
        domain_identifier: str,
        job_identifier: str,
        *,
        status: StatusListJobRunsOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobRunsOutput:
        """Lists job runs.

        Args:
            domain_identifier: The ID of the domain where you want to list job runs.
            job_identifier: The ID of the job run.
            status: The status of a job run.
            sort_order: Specifies the order in which job runs are to be sorted.
            next_token: When the number of job runs is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of job runs, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListJobRuns to list the next set of job runs.
            max_results: The maximum number of job runs to return in a single call to ListJobRuns. When the number of
                job runs to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListJobRuns to list the next set of job runs.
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
            self._with_raw_response.list_job_runs(
                domain_identifier,
                job_identifier,
                status=status,
                sort_order=sort_order,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def start_data_source_run(
        self,
        domain_identifier: str,
        data_source_identifier: str,
        *,
        body: V2DomainsDataSourcesRunsRequest | V2DomainsDataSourcesRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDataSourceRunOutput:
        """Start the run of the specified data source in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to start a data source run.
            data_source_identifier: The identifier of the data source.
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
            self._with_raw_response.start_data_source_run(
                domain_identifier, data_source_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RunsWithRawResponse:
        return self._with_raw_response


class AsyncRuns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRunsWithRawResponse(client, server, auth)

    async def list_data_source_runs(
        self,
        domain_identifier: str,
        data_source_identifier: str,
        *,
        status: StatusListDataSourceRunsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSourceRunsOutput:
        """Lists data source runs in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to invoke the ListDataSourceRuns
                action.
            data_source_identifier: The identifier of the data source.
            status: The status of the data source.
            next_token: When the number of runs is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of runs, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListDataSourceRuns to list the next set of runs.
            max_results: The maximum number of runs to return in a single call to ListDataSourceRuns. When the number of
                runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that
                you can use in a subsequent call to ListDataSourceRuns to list the next set of runs.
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
            await self._with_raw_response.list_data_source_runs(
                domain_identifier,
                data_source_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_job_runs(
        self,
        domain_identifier: str,
        job_identifier: str,
        *,
        status: StatusListJobRunsOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobRunsOutput:
        """Lists job runs.

        Args:
            domain_identifier: The ID of the domain where you want to list job runs.
            job_identifier: The ID of the job run.
            status: The status of a job run.
            sort_order: Specifies the order in which job runs are to be sorted.
            next_token: When the number of job runs is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of job runs, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListJobRuns to list the next set of job runs.
            max_results: The maximum number of job runs to return in a single call to ListJobRuns. When the number of
                job runs to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListJobRuns to list the next set of job runs.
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
            await self._with_raw_response.list_job_runs(
                domain_identifier,
                job_identifier,
                status=status,
                sort_order=sort_order,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def start_data_source_run(
        self,
        domain_identifier: str,
        data_source_identifier: str,
        *,
        body: V2DomainsDataSourcesRunsRequest | V2DomainsDataSourcesRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDataSourceRunOutput:
        """Start the run of the specified data source in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to start a data source run.
            data_source_identifier: The identifier of the data source.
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
            await self._with_raw_response.start_data_source_run(
                domain_identifier, data_source_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRunsWithRawResponse:
        return self._with_raw_response


class RunsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_data_source_runs(
        self,
        domain_identifier: str,
        data_source_identifier: str,
        *,
        status: StatusListDataSourceRunsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourceRunsOutput, ListDataSourceRunsErrorBody]:
        """Lists data source runs in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to invoke the ListDataSourceRuns
                action.
            data_source_identifier: The identifier of the data source.
            status: The status of the data source.
            next_token: When the number of runs is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of runs, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListDataSourceRuns to list the next set of runs.
            max_results: The maximum number of runs to return in a single call to ListDataSourceRuns. When the number of
                runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that
                you can use in a subsequent call to ListDataSourceRuns to list the next set of runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/data-sources/{dataSourceIdentifier}/runs"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("dataSourceIdentifier", data_source_identifier),
            ],
            query_params=[
                param[StatusListDataSourceRunsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSourceRunsOutput],
            error_mapper=list_data_source_runs_error_mapper,
            request_options=request_options,
        )

    def list_job_runs(
        self,
        domain_identifier: str,
        job_identifier: str,
        *,
        status: StatusListJobRunsOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobRunsOutput, ListJobRunsErrorBody]:
        """Lists job runs.

        Args:
            domain_identifier: The ID of the domain where you want to list job runs.
            job_identifier: The ID of the job run.
            status: The status of a job run.
            sort_order: Specifies the order in which job runs are to be sorted.
            next_token: When the number of job runs is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of job runs, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListJobRuns to list the next set of job runs.
            max_results: The maximum number of job runs to return in a single call to ListJobRuns. When the number of
                job runs to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListJobRuns to list the next set of job runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/jobs/{jobIdentifier}/runs"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("jobIdentifier", job_identifier),
            ],
            query_params=[
                param[StatusListJobRunsOrStr | None]("status", status),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobRunsOutput],
            error_mapper=list_job_runs_error_mapper,
            request_options=request_options,
        )

    def start_data_source_run(
        self,
        domain_identifier: str,
        data_source_identifier: str,
        *,
        body: V2DomainsDataSourcesRunsRequest | V2DomainsDataSourcesRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDataSourceRunOutput, StartDataSourceRunErrorBody]:
        """Start the run of the specified data source in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to start a data source run.
            data_source_identifier: The identifier of the data source.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/data-sources/{dataSourceIdentifier}/runs"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("dataSourceIdentifier", data_source_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDataSourcesRunsRequest | V2DomainsDataSourcesRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDataSourceRunOutput],
            error_mapper=start_data_source_run_error_mapper,
            request_options=request_options,
        )


class AsyncRunsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_data_source_runs(
        self,
        domain_identifier: str,
        data_source_identifier: str,
        *,
        status: StatusListDataSourceRunsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourceRunsOutput, ListDataSourceRunsErrorBody]:
        """Lists data source runs in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to invoke the ListDataSourceRuns
                action.
            data_source_identifier: The identifier of the data source.
            status: The status of the data source.
            next_token: When the number of runs is greater than the default value for the MaxResults parameter, or if
                you explicitly specify a value for MaxResults that is less than the number of runs, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListDataSourceRuns to list the next set of runs.
            max_results: The maximum number of runs to return in a single call to ListDataSourceRuns. When the number of
                runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that
                you can use in a subsequent call to ListDataSourceRuns to list the next set of runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/data-sources/{dataSourceIdentifier}/runs"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("dataSourceIdentifier", data_source_identifier),
            ],
            query_params=[
                param[StatusListDataSourceRunsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSourceRunsOutput],
            error_mapper=list_data_source_runs_error_mapper,
            request_options=request_options,
        )

    async def list_job_runs(
        self,
        domain_identifier: str,
        job_identifier: str,
        *,
        status: StatusListJobRunsOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobRunsOutput, ListJobRunsErrorBody]:
        """Lists job runs.

        Args:
            domain_identifier: The ID of the domain where you want to list job runs.
            job_identifier: The ID of the job run.
            status: The status of a job run.
            sort_order: Specifies the order in which job runs are to be sorted.
            next_token: When the number of job runs is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of job runs, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListJobRuns to list the next set of job runs.
            max_results: The maximum number of job runs to return in a single call to ListJobRuns. When the number of
                job runs to be listed is greater than the value of MaxResults, the response contains a NextToken value
                that you can use in a subsequent call to ListJobRuns to list the next set of job runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/jobs/{jobIdentifier}/runs"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("jobIdentifier", job_identifier),
            ],
            query_params=[
                param[StatusListJobRunsOrStr | None]("status", status),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobRunsOutput],
            error_mapper=list_job_runs_error_mapper,
            request_options=request_options,
        )

    async def start_data_source_run(
        self,
        domain_identifier: str,
        data_source_identifier: str,
        *,
        body: V2DomainsDataSourcesRunsRequest | V2DomainsDataSourcesRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDataSourceRunOutput, StartDataSourceRunErrorBody]:
        """Start the run of the specified data source in Amazon DataZone.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which to start a data source run.
            data_source_identifier: The identifier of the data source.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/data-sources/{dataSourceIdentifier}/runs"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("dataSourceIdentifier", data_source_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDataSourcesRunsRequest | V2DomainsDataSourcesRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDataSourceRunOutput],
            error_mapper=start_data_source_run_error_mapper,
            request_options=request_options,
        )
