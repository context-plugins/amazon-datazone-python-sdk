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
from ..errors.delete_time_series_data_points_error import (
    DeleteTimeSeriesDataPointsErrorBody,
    delete_time_series_data_points_error_mapper,
)
from ..errors.get_time_series_data_point_error import (
    GetTimeSeriesDataPointErrorBody,
    get_time_series_data_point_error_mapper,
)
from ..errors.list_time_series_data_points_error import (
    ListTimeSeriesDataPointsErrorBody,
    list_time_series_data_points_error_mapper,
)
from ..errors.post_time_series_data_points_error import (
    PostTimeSeriesDataPointsErrorBody,
    post_time_series_data_points_error_mapper,
)
from ..models.enums.entity_type_variant_ebmuhk import EntityTypeVariantEbmuhkOrStr
from ..models.get_time_series_data_point_output import GetTimeSeriesDataPointOutput
from ..models.list_time_series_data_points_output import ListTimeSeriesDataPointsOutput
from ..models.post_time_series_data_points_output import PostTimeSeriesDataPointsOutput
from ..models.v2_domains_entities_entity_identifier_time_series_data_points_request import (
    V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest,
    V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict,
)
from ..server.server import Server


class TimeSeriesDataPoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TimeSeriesDataPointsWithRawResponse(client, server, auth)

    def delete_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        form_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified time series form for the specified asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the asset for which you want to delete a
                time series form.
            entity_identifier: The ID of the asset for which you want to delete a time series form.
            entity_type: The type of the asset for which you want to delete a time series form.
            form_name: The name of the time series form that you want to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request. This field is
                automatically populated if not provided.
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
            self._with_raw_response.delete_time_series_data_points(
                domain_identifier,
                entity_identifier,
                entity_type,
                form_name,
                client_token=client_token,
                request_options=request_options,
            ),
        )

    def get_time_series_data_point(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        identifier: str,
        form_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTimeSeriesDataPointOutput:
        """Gets the existing data point for the asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the asset for which you want to get the
                data point.
            entity_identifier: The ID of the asset for which you want to get the data point.
            entity_type: The type of the asset for which you want to get the data point.
            identifier: The ID of the data point that you want to get.
            form_name: The name of the time series form that houses the data point that you want to get.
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
            self._with_raw_response.get_time_series_data_point(
                domain_identifier,
                entity_identifier,
                entity_type,
                identifier,
                form_name,
                request_options=request_options,
            ),
        )

    def list_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        form_name: str,
        *,
        started_at: str | None = None,
        ended_at: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTimeSeriesDataPointsOutput:
        """Lists time series data points.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the assets for which you want to list
                time series data points.
            entity_identifier: The ID of the asset for which you want to list data points.
            entity_type: The type of the asset for which you want to list data points.
            form_name: The name of the time series data points form.
            started_at: The timestamp at which the data points that you want to list started.
            ended_at: The timestamp at which the data points that you wanted to list ended.
            next_token: When the number of data points is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of data points, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListTimeSeriesDataPoints to list the next set of data points.
            max_results: The maximum number of data points to return in a single call to ListTimeSeriesDataPoints. When
                the number of data points to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListTimeSeriesDataPoints to list the next set
                of data points.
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
            self._with_raw_response.list_time_series_data_points(
                domain_identifier,
                entity_identifier,
                entity_type,
                form_name,
                started_at=started_at,
                ended_at=ended_at,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def post_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest
            | V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PostTimeSeriesDataPointsOutput:
        """Posts time series data points to Amazon DataZone for the specified asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which you want to post time series data points.
            entity_identifier: The ID of the asset for which you want to post time series data points.
            entity_type: The type of the asset for which you want to post data points.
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
            self._with_raw_response.post_time_series_data_points(
                domain_identifier, entity_identifier, entity_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TimeSeriesDataPointsWithRawResponse:
        return self._with_raw_response


class AsyncTimeSeriesDataPoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTimeSeriesDataPointsWithRawResponse(client, server, auth)

    async def delete_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        form_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified time series form for the specified asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the asset for which you want to delete a
                time series form.
            entity_identifier: The ID of the asset for which you want to delete a time series form.
            entity_type: The type of the asset for which you want to delete a time series form.
            form_name: The name of the time series form that you want to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request. This field is
                automatically populated if not provided.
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
            await self._with_raw_response.delete_time_series_data_points(
                domain_identifier,
                entity_identifier,
                entity_type,
                form_name,
                client_token=client_token,
                request_options=request_options,
            ),
        )

    async def get_time_series_data_point(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        identifier: str,
        form_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTimeSeriesDataPointOutput:
        """Gets the existing data point for the asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the asset for which you want to get the
                data point.
            entity_identifier: The ID of the asset for which you want to get the data point.
            entity_type: The type of the asset for which you want to get the data point.
            identifier: The ID of the data point that you want to get.
            form_name: The name of the time series form that houses the data point that you want to get.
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
            await self._with_raw_response.get_time_series_data_point(
                domain_identifier,
                entity_identifier,
                entity_type,
                identifier,
                form_name,
                request_options=request_options,
            ),
        )

    async def list_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        form_name: str,
        *,
        started_at: str | None = None,
        ended_at: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTimeSeriesDataPointsOutput:
        """Lists time series data points.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the assets for which you want to list
                time series data points.
            entity_identifier: The ID of the asset for which you want to list data points.
            entity_type: The type of the asset for which you want to list data points.
            form_name: The name of the time series data points form.
            started_at: The timestamp at which the data points that you want to list started.
            ended_at: The timestamp at which the data points that you wanted to list ended.
            next_token: When the number of data points is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of data points, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListTimeSeriesDataPoints to list the next set of data points.
            max_results: The maximum number of data points to return in a single call to ListTimeSeriesDataPoints. When
                the number of data points to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListTimeSeriesDataPoints to list the next set
                of data points.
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
            await self._with_raw_response.list_time_series_data_points(
                domain_identifier,
                entity_identifier,
                entity_type,
                form_name,
                started_at=started_at,
                ended_at=ended_at,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def post_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest
            | V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PostTimeSeriesDataPointsOutput:
        """Posts time series data points to Amazon DataZone for the specified asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which you want to post time series data points.
            entity_identifier: The ID of the asset for which you want to post time series data points.
            entity_type: The type of the asset for which you want to post data points.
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
            await self._with_raw_response.post_time_series_data_points(
                domain_identifier, entity_identifier, entity_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTimeSeriesDataPointsWithRawResponse:
        return self._with_raw_response


class TimeSeriesDataPointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        form_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteTimeSeriesDataPointsErrorBody]:
        """Deletes the specified time series form for the specified asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the asset for which you want to delete a
                time series form.
            entity_identifier: The ID of the asset for which you want to delete a time series form.
            entity_type: The type of the asset for which you want to delete a time series form.
            form_name: The name of the time series form that you want to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request. This field is
                automatically populated if not provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeVariantEbmuhkOrStr]("entityType", entity_type),
            ],
            query_params=[param[str]("formName", form_name), param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_time_series_data_points_error_mapper,
            request_options=request_options,
        )

    def get_time_series_data_point(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        identifier: str,
        form_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTimeSeriesDataPointOutput, GetTimeSeriesDataPointErrorBody]:
        """Gets the existing data point for the asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the asset for which you want to get the
                data point.
            entity_identifier: The ID of the asset for which you want to get the data point.
            entity_type: The type of the asset for which you want to get the data point.
            identifier: The ID of the data point that you want to get.
            form_name: The name of the time series form that houses the data point that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points/{identifier}",
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeVariantEbmuhkOrStr]("entityType", entity_type),
                param[str]("identifier", identifier),
            ],
            query_params=[param[str]("formName", form_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTimeSeriesDataPointOutput],
            error_mapper=get_time_series_data_point_error_mapper,
            request_options=request_options,
        )

    def list_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        form_name: str,
        *,
        started_at: str | None = None,
        ended_at: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTimeSeriesDataPointsOutput, ListTimeSeriesDataPointsErrorBody]:
        """Lists time series data points.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the assets for which you want to list
                time series data points.
            entity_identifier: The ID of the asset for which you want to list data points.
            entity_type: The type of the asset for which you want to list data points.
            form_name: The name of the time series data points form.
            started_at: The timestamp at which the data points that you want to list started.
            ended_at: The timestamp at which the data points that you wanted to list ended.
            next_token: When the number of data points is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of data points, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListTimeSeriesDataPoints to list the next set of data points.
            max_results: The maximum number of data points to return in a single call to ListTimeSeriesDataPoints. When
                the number of data points to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListTimeSeriesDataPoints to list the next set
                of data points.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeVariantEbmuhkOrStr]("entityType", entity_type),
            ],
            query_params=[
                param[str]("formName", form_name),
                param[str | None]("startedAt", started_at),
                param[str | None]("endedAt", ended_at),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTimeSeriesDataPointsOutput],
            error_mapper=list_time_series_data_points_error_mapper,
            request_options=request_options,
        )

    def post_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest
            | V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PostTimeSeriesDataPointsOutput, PostTimeSeriesDataPointsErrorBody]:
        """Posts time series data points to Amazon DataZone for the specified asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which you want to post time series data points.
            entity_identifier: The ID of the asset for which you want to post time series data points.
            entity_type: The type of the asset for which you want to post data points.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeVariantEbmuhkOrStr]("entityType", entity_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest
                    | V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PostTimeSeriesDataPointsOutput],
            error_mapper=post_time_series_data_points_error_mapper,
            request_options=request_options,
        )


class AsyncTimeSeriesDataPointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        form_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteTimeSeriesDataPointsErrorBody]:
        """Deletes the specified time series form for the specified asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the asset for which you want to delete a
                time series form.
            entity_identifier: The ID of the asset for which you want to delete a time series form.
            entity_type: The type of the asset for which you want to delete a time series form.
            form_name: The name of the time series form that you want to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request. This field is
                automatically populated if not provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeVariantEbmuhkOrStr]("entityType", entity_type),
            ],
            query_params=[param[str]("formName", form_name), param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_time_series_data_points_error_mapper,
            request_options=request_options,
        )

    async def get_time_series_data_point(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        identifier: str,
        form_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTimeSeriesDataPointOutput, GetTimeSeriesDataPointErrorBody]:
        """Gets the existing data point for the asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the asset for which you want to get the
                data point.
            entity_identifier: The ID of the asset for which you want to get the data point.
            entity_type: The type of the asset for which you want to get the data point.
            identifier: The ID of the data point that you want to get.
            form_name: The name of the time series form that houses the data point that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points/{identifier}",
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeVariantEbmuhkOrStr]("entityType", entity_type),
                param[str]("identifier", identifier),
            ],
            query_params=[param[str]("formName", form_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTimeSeriesDataPointOutput],
            error_mapper=get_time_series_data_point_error_mapper,
            request_options=request_options,
        )

    async def list_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        form_name: str,
        *,
        started_at: str | None = None,
        ended_at: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTimeSeriesDataPointsOutput, ListTimeSeriesDataPointsErrorBody]:
        """Lists time series data points.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain that houses the assets for which you want to list
                time series data points.
            entity_identifier: The ID of the asset for which you want to list data points.
            entity_type: The type of the asset for which you want to list data points.
            form_name: The name of the time series data points form.
            started_at: The timestamp at which the data points that you want to list started.
            ended_at: The timestamp at which the data points that you wanted to list ended.
            next_token: When the number of data points is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of data points, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListTimeSeriesDataPoints to list the next set of data points.
            max_results: The maximum number of data points to return in a single call to ListTimeSeriesDataPoints. When
                the number of data points to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListTimeSeriesDataPoints to list the next set
                of data points.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeVariantEbmuhkOrStr]("entityType", entity_type),
            ],
            query_params=[
                param[str]("formName", form_name),
                param[str | None]("startedAt", started_at),
                param[str | None]("endedAt", ended_at),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTimeSeriesDataPointsOutput],
            error_mapper=list_time_series_data_points_error_mapper,
            request_options=request_options,
        )

    async def post_time_series_data_points(
        self,
        domain_identifier: str,
        entity_identifier: str,
        entity_type: EntityTypeVariantEbmuhkOrStr,
        *,
        body: (
            V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest
            | V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PostTimeSeriesDataPointsOutput, PostTimeSeriesDataPointsErrorBody]:
        """Posts time series data points to Amazon DataZone for the specified asset.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which you want to post time series data points.
            entity_identifier: The ID of the asset for which you want to post time series data points.
            entity_type: The type of the asset for which you want to post data points.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("entityIdentifier", entity_identifier),
                param[EntityTypeVariantEbmuhkOrStr]("entityType", entity_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest
                    | V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PostTimeSeriesDataPointsOutput],
            error_mapper=post_time_series_data_points_error_mapper,
            request_options=request_options,
        )
