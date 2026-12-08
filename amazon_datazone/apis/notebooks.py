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
from ..errors.create_notebook_error import CreateNotebookErrorBody, create_notebook_error_mapper
from ..errors.delete_notebook_error import DeleteNotebookErrorBody, delete_notebook_error_mapper
from ..errors.get_notebook_error import GetNotebookErrorBody, get_notebook_error_mapper
from ..errors.list_notebooks_error import ListNotebooksErrorBody, list_notebooks_error_mapper
from ..errors.update_notebook_error import UpdateNotebookErrorBody, update_notebook_error_mapper
from ..models.create_notebook_output import CreateNotebookOutput
from ..models.enums.sort_by_amazon_data_zone_notebooks_api import SortByAmazonDataZoneNotebooksApiOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_list_notebooks import StatusListNotebooksOrStr
from ..models.enums.type_list_notebooks import TypeListNotebooksOrStr
from ..models.get_notebook_output import GetNotebookOutput
from ..models.list_notebooks_output import ListNotebooksOutput
from ..models.update_notebook_output import UpdateNotebookOutput
from ..models.v2_domains_notebooks_request import V2DomainsNotebooksRequest, V2DomainsNotebooksRequestDict
from ..models.v2_domains_notebooks_request_update_notebook import (
    V2DomainsNotebooksRequestUpdateNotebook,
    V2DomainsNotebooksRequestUpdateNotebookDict,
)
from ..server.server import Server


class Notebooks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotebooksWithRawResponse(client, server, auth)

    def create_notebook(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebooksRequest | V2DomainsNotebooksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateNotebookOutput:
        """Creates a notebook in Amazon SageMaker Unified Studio. A notebook is a collaborative document within a
        project that contains code cells for interactive computing.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to create the
                notebook.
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
            self._with_raw_response.create_notebook(domain_identifier, body=body, request_options=request_options)
        )

    def delete_notebook(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_notebook(domain_identifier, identifier, request_options=request_options)
        )

    def get_notebook(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetNotebookOutput:
        """Gets the details of a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook.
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
            self._with_raw_response.get_notebook(domain_identifier, identifier, request_options=request_options)
        )

    def list_notebooks(
        self,
        domain_identifier: str,
        owning_project_identifier: str,
        *,
        max_results: int | None = None,
        sort_order: SortOrderOrStr | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        status: StatusListNotebooksOrStr | None = None,
        type_: TypeListNotebooksOrStr | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNotebooksOutput:
        """Lists notebooks in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to list notebooks.
            owning_project_identifier: The identifier of the project that owns the notebooks.
            max_results: The maximum number of notebooks to return in a single call. When the number of notebooks
                exceeds the value of MaxResults, the response contains a NextToken value.
            sort_order: The sort order for the results.
            sort_by: The field to sort the results by.
            status: The status to filter notebooks by.
            type_: The type to filter notebooks by.
            next_token: When the number of notebooks is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of notebooks, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListNotebooks to list the next set of notebooks.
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
            self._with_raw_response.list_notebooks(
                domain_identifier,
                owning_project_identifier,
                max_results=max_results,
                sort_order=sort_order,
                sort_by=sort_by,
                status=status,
                type_=type_,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_notebook(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsNotebooksRequestUpdateNotebook | V2DomainsNotebooksRequestUpdateNotebookDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateNotebookOutput:
        """Updates a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook to update.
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
            self._with_raw_response.update_notebook(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> NotebooksWithRawResponse:
        return self._with_raw_response


class AsyncNotebooks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotebooksWithRawResponse(client, server, auth)

    async def create_notebook(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebooksRequest | V2DomainsNotebooksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateNotebookOutput:
        """Creates a notebook in Amazon SageMaker Unified Studio. A notebook is a collaborative document within a
        project that contains code cells for interactive computing.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to create the
                notebook.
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
            await self._with_raw_response.create_notebook(domain_identifier, body=body, request_options=request_options)
        )

    async def delete_notebook(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ThrottlingException; ThrottlingException ValidationException UnauthorizedException ``error`` is
                ``ValidationException | UnauthorizedException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_notebook(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_notebook(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetNotebookOutput:
        """Gets the details of a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook.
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
            await self._with_raw_response.get_notebook(domain_identifier, identifier, request_options=request_options)
        )

    async def list_notebooks(
        self,
        domain_identifier: str,
        owning_project_identifier: str,
        *,
        max_results: int | None = None,
        sort_order: SortOrderOrStr | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        status: StatusListNotebooksOrStr | None = None,
        type_: TypeListNotebooksOrStr | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNotebooksOutput:
        """Lists notebooks in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to list notebooks.
            owning_project_identifier: The identifier of the project that owns the notebooks.
            max_results: The maximum number of notebooks to return in a single call. When the number of notebooks
                exceeds the value of MaxResults, the response contains a NextToken value.
            sort_order: The sort order for the results.
            sort_by: The field to sort the results by.
            status: The status to filter notebooks by.
            type_: The type to filter notebooks by.
            next_token: When the number of notebooks is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of notebooks, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListNotebooks to list the next set of notebooks.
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
            await self._with_raw_response.list_notebooks(
                domain_identifier,
                owning_project_identifier,
                max_results=max_results,
                sort_order=sort_order,
                sort_by=sort_by,
                status=status,
                type_=type_,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_notebook(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsNotebooksRequestUpdateNotebook | V2DomainsNotebooksRequestUpdateNotebookDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateNotebookOutput:
        """Updates a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook to update.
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
            await self._with_raw_response.update_notebook(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNotebooksWithRawResponse:
        return self._with_raw_response


class NotebooksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_notebook(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebooksRequest | V2DomainsNotebooksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateNotebookOutput, CreateNotebookErrorBody]:
        """Creates a notebook in Amazon SageMaker Unified Studio. A notebook is a collaborative document within a
        project that contains code cells for interactive computing.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to create the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebooksRequest | V2DomainsNotebooksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateNotebookOutput],
            error_mapper=create_notebook_error_mapper,
            request_options=request_options,
        )

    def delete_notebook(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteNotebookErrorBody]:
        """Deletes a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_notebook_error_mapper,
            request_options=request_options,
        )

    def get_notebook(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetNotebookOutput, GetNotebookErrorBody]:
        """Gets the details of a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNotebookOutput],
            error_mapper=get_notebook_error_mapper,
            request_options=request_options,
        )

    def list_notebooks(
        self,
        domain_identifier: str,
        owning_project_identifier: str,
        *,
        max_results: int | None = None,
        sort_order: SortOrderOrStr | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        status: StatusListNotebooksOrStr | None = None,
        type_: TypeListNotebooksOrStr | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotebooksOutput, ListNotebooksErrorBody]:
        """Lists notebooks in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to list notebooks.
            owning_project_identifier: The identifier of the project that owns the notebooks.
            max_results: The maximum number of notebooks to return in a single call. When the number of notebooks
                exceeds the value of MaxResults, the response contains a NextToken value.
            sort_order: The sort order for the results.
            sort_by: The field to sort the results by.
            status: The status to filter notebooks by.
            type_: The type to filter notebooks by.
            next_token: When the number of notebooks is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of notebooks, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListNotebooks to list the next set of notebooks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("owningProjectIdentifier", owning_project_identifier),
                param[int | None]("maxResults", max_results),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[SortByAmazonDataZoneNotebooksApiOrStr | None]("sortBy", sort_by),
                param[StatusListNotebooksOrStr | None]("status", status),
                param[TypeListNotebooksOrStr | None]("type", type_),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNotebooksOutput],
            error_mapper=list_notebooks_error_mapper,
            request_options=request_options,
        )

    def update_notebook(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsNotebooksRequestUpdateNotebook | V2DomainsNotebooksRequestUpdateNotebookDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateNotebookOutput, UpdateNotebookErrorBody]:
        """Updates a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsNotebooksRequestUpdateNotebook | V2DomainsNotebooksRequestUpdateNotebookDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateNotebookOutput],
            error_mapper=update_notebook_error_mapper,
            request_options=request_options,
        )


class AsyncNotebooksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_notebook(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsNotebooksRequest | V2DomainsNotebooksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateNotebookOutput, CreateNotebookErrorBody]:
        """Creates a notebook in Amazon SageMaker Unified Studio. A notebook is a collaborative document within a
        project that contains code cells for interactive computing.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to create the
                notebook.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsNotebooksRequest | V2DomainsNotebooksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateNotebookOutput],
            error_mapper=create_notebook_error_mapper,
            request_options=request_options,
        )

    async def delete_notebook(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteNotebookErrorBody]:
        """Deletes a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_notebook_error_mapper,
            request_options=request_options,
        )

    async def get_notebook(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetNotebookOutput, GetNotebookErrorBody]:
        """Gets the details of a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNotebookOutput],
            error_mapper=get_notebook_error_mapper,
            request_options=request_options,
        )

    async def list_notebooks(
        self,
        domain_identifier: str,
        owning_project_identifier: str,
        *,
        max_results: int | None = None,
        sort_order: SortOrderOrStr | None = None,
        sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None,
        status: StatusListNotebooksOrStr | None = None,
        type_: TypeListNotebooksOrStr | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotebooksOutput, ListNotebooksErrorBody]:
        """Lists notebooks in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which to list notebooks.
            owning_project_identifier: The identifier of the project that owns the notebooks.
            max_results: The maximum number of notebooks to return in a single call. When the number of notebooks
                exceeds the value of MaxResults, the response contains a NextToken value.
            sort_order: The sort order for the results.
            sort_by: The field to sort the results by.
            status: The status to filter notebooks by.
            type_: The type to filter notebooks by.
            next_token: When the number of notebooks is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of notebooks, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListNotebooks to list the next set of notebooks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[str]("owningProjectIdentifier", owning_project_identifier),
                param[int | None]("maxResults", max_results),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[SortByAmazonDataZoneNotebooksApiOrStr | None]("sortBy", sort_by),
                param[StatusListNotebooksOrStr | None]("status", status),
                param[TypeListNotebooksOrStr | None]("type", type_),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNotebooksOutput],
            error_mapper=list_notebooks_error_mapper,
            request_options=request_options,
        )

    async def update_notebook(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsNotebooksRequestUpdateNotebook | V2DomainsNotebooksRequestUpdateNotebookDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateNotebookOutput, UpdateNotebookErrorBody]:
        """Updates a notebook in Amazon SageMaker Unified Studio.

        Args:
            domain_identifier: The identifier of the Amazon SageMaker Unified Studio domain in which the notebook
                exists.
            identifier: The identifier of the notebook to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/notebooks/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsNotebooksRequestUpdateNotebook | V2DomainsNotebooksRequestUpdateNotebookDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateNotebookOutput],
            error_mapper=update_notebook_error_mapper,
            request_options=request_options,
        )
