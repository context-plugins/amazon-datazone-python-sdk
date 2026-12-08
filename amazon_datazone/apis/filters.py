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
from ..errors.create_asset_filter_error import CreateAssetFilterErrorBody, create_asset_filter_error_mapper
from ..errors.delete_asset_filter_error import DeleteAssetFilterErrorBody, delete_asset_filter_error_mapper
from ..errors.get_asset_filter_error import GetAssetFilterErrorBody, get_asset_filter_error_mapper
from ..errors.list_asset_filters_error import ListAssetFiltersErrorBody, list_asset_filters_error_mapper
from ..errors.update_asset_filter_error import UpdateAssetFilterErrorBody, update_asset_filter_error_mapper
from ..models.create_asset_filter_output import CreateAssetFilterOutput
from ..models.enums.status_list_asset_filters import StatusListAssetFiltersOrStr
from ..models.get_asset_filter_output import GetAssetFilterOutput
from ..models.list_asset_filters_output import ListAssetFiltersOutput
from ..models.update_asset_filter_output import UpdateAssetFilterOutput
from ..models.v2_domains_assets_filters_identifier_request import (
    V2DomainsAssetsFiltersIdentifierRequest,
    V2DomainsAssetsFiltersIdentifierRequestDict,
)
from ..models.v2_domains_assets_filters_request import V2DomainsAssetsFiltersRequest, V2DomainsAssetsFiltersRequestDict
from ..server.server import Server


class Filters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FiltersWithRawResponse(client, server, auth)

    def create_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        *,
        body: V2DomainsAssetsFiltersRequest | V2DomainsAssetsFiltersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAssetFilterOutput:
        """Creates a data asset filter. Asset filters provide a sophisticated way to create controlled views of data
        assets by selecting specific columns or applying row-level filters. This capability is crucial for organizations
        that need to share data while maintaining security and privacy controls. For example, your database might be
        filtered to show only non-PII fields to certain users, or sales data might be filtered by region for different
        regional teams. Asset filters enable fine-grained access control while maintaining a single source of truth.
        Prerequisites: A valid domain (--domain-identifier) must exist. A data asset (--asset-identifier) must already
        be created under that domain. The asset must have the referenced columns available in its schema for
        column-based filtering. You cannot specify both (columnConfiguration, rowConfiguration)at the same time.

        Args:
            domain_identifier: The ID of the domain in which you want to create an asset filter.
            asset_identifier: The ID of the data asset.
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
            self._with_raw_response.create_asset_filter(
                domain_identifier, asset_identifier, body=body, request_options=request_options
            ),
        )

    def delete_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an asset filter. Prerequisites: The asset filter must exist. The domain and asset must not have been
        deleted. Ensure the --identifier refers to a valid filter ID.

        Args:
            domain_identifier: The ID of the domain where you want to delete an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter that you want to delete.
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
            self._with_raw_response.delete_asset_filter(
                domain_identifier, asset_identifier, identifier, request_options=request_options
            ),
        )

    def get_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAssetFilterOutput:
        """Gets an asset filter. Prerequisites: Domain (--domain-identifier), asset (--asset-identifier), and filter
        (--identifier) must all exist. The asset filter should not have been deleted. The asset must still exist (since
        the filter is linked to it).

        Args:
            domain_identifier: The ID of the domain where you want to get an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter.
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
            self._with_raw_response.get_asset_filter(
                domain_identifier, asset_identifier, identifier, request_options=request_options
            ),
        )

    def list_asset_filters(
        self,
        domain_identifier: str,
        asset_identifier: str,
        *,
        status: StatusListAssetFiltersOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssetFiltersOutput:
        """Lists asset filters. Prerequisites: A valid domain and asset must exist. The asset must have at least one
        filter created to return results.

        Args:
            domain_identifier: The ID of the domain where you want to list asset filters.
            asset_identifier: The ID of the data asset.
            status: The status of the asset filter.
            next_token: When the number of asset filters is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of asset filters, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListAssetFilters to list the next set of asset filters.
            max_results: The maximum number of asset filters to return in a single call to ListAssetFilters. When the
                number of asset filters to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAssetFilters to list the next set of asset
                filters.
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
            self._with_raw_response.list_asset_filters(
                domain_identifier,
                asset_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        body: V2DomainsAssetsFiltersIdentifierRequest | V2DomainsAssetsFiltersIdentifierRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAssetFilterOutput:
        """Updates an asset filter. Prerequisites: The domain, asset, and asset filter identifier must all exist. The
        asset must contain the columns being referenced in the update. If applying a row filter, ensure the column
        referenced in the expression exists in the asset schema.

        Args:
            domain_identifier: The ID of the domain where you want to update an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter.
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
            self._with_raw_response.update_asset_filter(
                domain_identifier, asset_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> FiltersWithRawResponse:
        return self._with_raw_response


class AsyncFilters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFiltersWithRawResponse(client, server, auth)

    async def create_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        *,
        body: V2DomainsAssetsFiltersRequest | V2DomainsAssetsFiltersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAssetFilterOutput:
        """Creates a data asset filter. Asset filters provide a sophisticated way to create controlled views of data
        assets by selecting specific columns or applying row-level filters. This capability is crucial for organizations
        that need to share data while maintaining security and privacy controls. For example, your database might be
        filtered to show only non-PII fields to certain users, or sales data might be filtered by region for different
        regional teams. Asset filters enable fine-grained access control while maintaining a single source of truth.
        Prerequisites: A valid domain (--domain-identifier) must exist. A data asset (--asset-identifier) must already
        be created under that domain. The asset must have the referenced columns available in its schema for
        column-based filtering. You cannot specify both (columnConfiguration, rowConfiguration)at the same time.

        Args:
            domain_identifier: The ID of the domain in which you want to create an asset filter.
            asset_identifier: The ID of the data asset.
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
            await self._with_raw_response.create_asset_filter(
                domain_identifier, asset_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an asset filter. Prerequisites: The asset filter must exist. The domain and asset must not have been
        deleted. Ensure the --identifier refers to a valid filter ID.

        Args:
            domain_identifier: The ID of the domain where you want to delete an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter that you want to delete.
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
            await self._with_raw_response.delete_asset_filter(
                domain_identifier, asset_identifier, identifier, request_options=request_options
            ),
        )

    async def get_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAssetFilterOutput:
        """Gets an asset filter. Prerequisites: Domain (--domain-identifier), asset (--asset-identifier), and filter
        (--identifier) must all exist. The asset filter should not have been deleted. The asset must still exist (since
        the filter is linked to it).

        Args:
            domain_identifier: The ID of the domain where you want to get an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter.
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
            await self._with_raw_response.get_asset_filter(
                domain_identifier, asset_identifier, identifier, request_options=request_options
            ),
        )

    async def list_asset_filters(
        self,
        domain_identifier: str,
        asset_identifier: str,
        *,
        status: StatusListAssetFiltersOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssetFiltersOutput:
        """Lists asset filters. Prerequisites: A valid domain and asset must exist. The asset must have at least one
        filter created to return results.

        Args:
            domain_identifier: The ID of the domain where you want to list asset filters.
            asset_identifier: The ID of the data asset.
            status: The status of the asset filter.
            next_token: When the number of asset filters is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of asset filters, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListAssetFilters to list the next set of asset filters.
            max_results: The maximum number of asset filters to return in a single call to ListAssetFilters. When the
                number of asset filters to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAssetFilters to list the next set of asset
                filters.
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
            await self._with_raw_response.list_asset_filters(
                domain_identifier,
                asset_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        body: V2DomainsAssetsFiltersIdentifierRequest | V2DomainsAssetsFiltersIdentifierRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAssetFilterOutput:
        """Updates an asset filter. Prerequisites: The domain, asset, and asset filter identifier must all exist. The
        asset must contain the columns being referenced in the update. If applying a row filter, ensure the column
        referenced in the expression exists in the asset schema.

        Args:
            domain_identifier: The ID of the domain where you want to update an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter.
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
            await self._with_raw_response.update_asset_filter(
                domain_identifier, asset_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFiltersWithRawResponse:
        return self._with_raw_response


class FiltersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        *,
        body: V2DomainsAssetsFiltersRequest | V2DomainsAssetsFiltersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssetFilterOutput, CreateAssetFilterErrorBody]:
        """Creates a data asset filter. Asset filters provide a sophisticated way to create controlled views of data
        assets by selecting specific columns or applying row-level filters. This capability is crucial for organizations
        that need to share data while maintaining security and privacy controls. For example, your database might be
        filtered to show only non-PII fields to certain users, or sales data might be filtered by region for different
        regional teams. Asset filters enable fine-grained access control while maintaining a single source of truth.
        Prerequisites: A valid domain (--domain-identifier) must exist. A data asset (--asset-identifier) must already
        be created under that domain. The asset must have the referenced columns available in its schema for
        column-based filtering. You cannot specify both (columnConfiguration, rowConfiguration)at the same time.

        Args:
            domain_identifier: The ID of the domain in which you want to create an asset filter.
            asset_identifier: The ID of the data asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAssetsFiltersRequest | V2DomainsAssetsFiltersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAssetFilterOutput],
            error_mapper=create_asset_filter_error_mapper,
            request_options=request_options,
        )

    def delete_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteAssetFilterErrorBody]:
        """Deletes an asset filter. Prerequisites: The asset filter must exist. The domain and asset must not have been
        deleted. Ensure the --identifier refers to a valid filter ID.

        Args:
            domain_identifier: The ID of the domain where you want to delete an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_asset_filter_error_mapper,
            request_options=request_options,
        )

    def get_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssetFilterOutput, GetAssetFilterErrorBody]:
        """Gets an asset filter. Prerequisites: Domain (--domain-identifier), asset (--asset-identifier), and filter
        (--identifier) must all exist. The asset filter should not have been deleted. The asset must still exist (since
        the filter is linked to it).

        Args:
            domain_identifier: The ID of the domain where you want to get an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
                param[str]("identifier", identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssetFilterOutput],
            error_mapper=get_asset_filter_error_mapper,
            request_options=request_options,
        )

    def list_asset_filters(
        self,
        domain_identifier: str,
        asset_identifier: str,
        *,
        status: StatusListAssetFiltersOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssetFiltersOutput, ListAssetFiltersErrorBody]:
        """Lists asset filters. Prerequisites: A valid domain and asset must exist. The asset must have at least one
        filter created to return results.

        Args:
            domain_identifier: The ID of the domain where you want to list asset filters.
            asset_identifier: The ID of the data asset.
            status: The status of the asset filter.
            next_token: When the number of asset filters is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of asset filters, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListAssetFilters to list the next set of asset filters.
            max_results: The maximum number of asset filters to return in a single call to ListAssetFilters. When the
                number of asset filters to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAssetFilters to list the next set of asset
                filters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
            ],
            query_params=[
                param[StatusListAssetFiltersOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssetFiltersOutput],
            error_mapper=list_asset_filters_error_mapper,
            request_options=request_options,
        )

    def update_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        body: V2DomainsAssetsFiltersIdentifierRequest | V2DomainsAssetsFiltersIdentifierRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssetFilterOutput, UpdateAssetFilterErrorBody]:
        """Updates an asset filter. Prerequisites: The domain, asset, and asset filter identifier must all exist. The
        asset must contain the columns being referenced in the update. If applying a row filter, ensure the column
        referenced in the expression exists in the asset schema.

        Args:
            domain_identifier: The ID of the domain where you want to update an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsAssetsFiltersIdentifierRequest | V2DomainsAssetsFiltersIdentifierRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAssetFilterOutput],
            error_mapper=update_asset_filter_error_mapper,
            request_options=request_options,
        )


class AsyncFiltersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        *,
        body: V2DomainsAssetsFiltersRequest | V2DomainsAssetsFiltersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssetFilterOutput, CreateAssetFilterErrorBody]:
        """Creates a data asset filter. Asset filters provide a sophisticated way to create controlled views of data
        assets by selecting specific columns or applying row-level filters. This capability is crucial for organizations
        that need to share data while maintaining security and privacy controls. For example, your database might be
        filtered to show only non-PII fields to certain users, or sales data might be filtered by region for different
        regional teams. Asset filters enable fine-grained access control while maintaining a single source of truth.
        Prerequisites: A valid domain (--domain-identifier) must exist. A data asset (--asset-identifier) must already
        be created under that domain. The asset must have the referenced columns available in its schema for
        column-based filtering. You cannot specify both (columnConfiguration, rowConfiguration)at the same time.

        Args:
            domain_identifier: The ID of the domain in which you want to create an asset filter.
            asset_identifier: The ID of the data asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAssetsFiltersRequest | V2DomainsAssetsFiltersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAssetFilterOutput],
            error_mapper=create_asset_filter_error_mapper,
            request_options=request_options,
        )

    async def delete_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteAssetFilterErrorBody]:
        """Deletes an asset filter. Prerequisites: The asset filter must exist. The domain and asset must not have been
        deleted. Ensure the --identifier refers to a valid filter ID.

        Args:
            domain_identifier: The ID of the domain where you want to delete an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_asset_filter_error_mapper,
            request_options=request_options,
        )

    async def get_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssetFilterOutput, GetAssetFilterErrorBody]:
        """Gets an asset filter. Prerequisites: Domain (--domain-identifier), asset (--asset-identifier), and filter
        (--identifier) must all exist. The asset filter should not have been deleted. The asset must still exist (since
        the filter is linked to it).

        Args:
            domain_identifier: The ID of the domain where you want to get an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
                param[str]("identifier", identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssetFilterOutput],
            error_mapper=get_asset_filter_error_mapper,
            request_options=request_options,
        )

    async def list_asset_filters(
        self,
        domain_identifier: str,
        asset_identifier: str,
        *,
        status: StatusListAssetFiltersOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssetFiltersOutput, ListAssetFiltersErrorBody]:
        """Lists asset filters. Prerequisites: A valid domain and asset must exist. The asset must have at least one
        filter created to return results.

        Args:
            domain_identifier: The ID of the domain where you want to list asset filters.
            asset_identifier: The ID of the data asset.
            status: The status of the asset filter.
            next_token: When the number of asset filters is greater than the default value for the MaxResults parameter,
                or if you explicitly specify a value for MaxResults that is less than the number of asset filters, the
                response includes a pagination token named NextToken. You can specify this NextToken value in a
                subsequent call to ListAssetFilters to list the next set of asset filters.
            max_results: The maximum number of asset filters to return in a single call to ListAssetFilters. When the
                number of asset filters to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAssetFilters to list the next set of asset
                filters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
            ],
            query_params=[
                param[StatusListAssetFiltersOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssetFiltersOutput],
            error_mapper=list_asset_filters_error_mapper,
            request_options=request_options,
        )

    async def update_asset_filter(
        self,
        domain_identifier: str,
        asset_identifier: str,
        identifier: str,
        *,
        body: V2DomainsAssetsFiltersIdentifierRequest | V2DomainsAssetsFiltersIdentifierRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssetFilterOutput, UpdateAssetFilterErrorBody]:
        """Updates an asset filter. Prerequisites: The domain, asset, and asset filter identifier must all exist. The
        asset must contain the columns being referenced in the update. If applying a row filter, ensure the column
        referenced in the expression exists in the asset schema.

        Args:
            domain_identifier: The ID of the domain where you want to update an asset filter.
            asset_identifier: The ID of the data asset.
            identifier: The ID of the asset filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}"
            ),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("assetIdentifier", asset_identifier),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsAssetsFiltersIdentifierRequest | V2DomainsAssetsFiltersIdentifierRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAssetFilterOutput],
            error_mapper=update_asset_filter_error_mapper,
            request_options=request_options,
        )
