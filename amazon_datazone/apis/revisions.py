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
from ..errors.create_asset_revision_error import CreateAssetRevisionErrorBody, create_asset_revision_error_mapper
from ..errors.create_data_product_revision_error import (
    CreateDataProductRevisionErrorBody,
    create_data_product_revision_error_mapper,
)
from ..errors.list_asset_revisions_error import ListAssetRevisionsErrorBody, list_asset_revisions_error_mapper
from ..errors.list_data_product_revisions_error import (
    ListDataProductRevisionsErrorBody,
    list_data_product_revisions_error_mapper,
)
from ..models.create_asset_revision_output import CreateAssetRevisionOutput
from ..models.create_data_product_revision_output import CreateDataProductRevisionOutput
from ..models.list_asset_revisions_output import ListAssetRevisionsOutput
from ..models.list_data_product_revisions_output import ListDataProductRevisionsOutput
from ..models.v2_domains_assets_revisions_request import (
    V2DomainsAssetsRevisionsRequest,
    V2DomainsAssetsRevisionsRequestDict,
)
from ..models.v2_domains_data_products_revisions_request import (
    V2DomainsDataProductsRevisionsRequest,
    V2DomainsDataProductsRevisionsRequestDict,
)
from ..server.server import Server


class Revisions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RevisionsWithRawResponse(client, server, auth)

    def create_asset_revision(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsAssetsRevisionsRequest | V2DomainsAssetsRevisionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAssetRevisionOutput:
        """Creates a revision of the asset. Asset revisions represent new versions of existing assets, capturing changes
        to either the underlying data or its metadata. They maintain a historical record of how assets evolve over time,
        who made changes, and when those changes occurred. This versioning capability is crucial for governance and
        compliance, allowing organizations to track changes, understand their impact, and roll back if necessary.
        Prerequisites: Asset must already exist in the domain with identifier. formsInput is required when asset has the
        form type. typeRevision should be the latest version of form type. The form content must include all required
        fields (e.g., bucketArn for S3ObjectCollectionForm). The owning project of the original asset must still exist
        and be active. User must have write access to the project and domain.

        Args:
            domain_identifier: The unique identifier of the domain where the asset is being revised.
            identifier: The identifier of the asset.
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
            self._with_raw_response.create_asset_revision(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    def create_data_product_revision(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsDataProductsRevisionsRequest | V2DomainsDataProductsRevisionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataProductRevisionOutput:
        """Creates a data product revision. Prerequisites: The original data product must exist in the given domain.
        User must have permissions on the data product. The domain must be valid and accessible. The new revision name
        must comply with naming constraints (if required).

        Args:
            domain_identifier: The ID of the domain where the data product revision is created.
            identifier: The ID of the data product revision.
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
            self._with_raw_response.create_data_product_revision(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    def list_asset_revisions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssetRevisionsOutput:
        """Lists the revisions for the asset. Prerequisites: The asset must exist in the domain. There must be at least
        one revision of the asset (which happens automatically after creation). The domain must be valid and active.
        User must have permissions on the asset and domain.

        Args:
            domain_identifier: The identifier of the domain.
            identifier: The identifier of the asset.
            next_token: When the number of revisions is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of revisions, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListAssetRevisions to list the next set of revisions.
            max_results: The maximum number of revisions to return in a single call to ListAssetRevisions. When the
                number of revisions to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAssetRevisions to list the next set of
                revisions.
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
            self._with_raw_response.list_asset_revisions(
                domain_identifier,
                identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_data_product_revisions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataProductRevisionsOutput:
        """Lists data product revisions. Prerequisites: The data product ID must exist within the domain. User must have
        view permissions on the data product. The domain must be in a valid and accessible state.

        Args:
            domain_identifier: The ID of the domain of the data product revisions that you want to list.
            identifier: The ID of the data product revision.
            max_results: The maximum number of asset filters to return in a single call to ListDataProductRevisions.
                When the number of data product revisions to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListDataProductRevisions to
                list the next set of data product revisions.
            next_token: When the number of data product revisions is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of data
                product revisions, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListDataProductRevisions to list the next set of data product
                revisions.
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
            self._with_raw_response.list_data_product_revisions(
                domain_identifier,
                identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> RevisionsWithRawResponse:
        return self._with_raw_response


class AsyncRevisions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRevisionsWithRawResponse(client, server, auth)

    async def create_asset_revision(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsAssetsRevisionsRequest | V2DomainsAssetsRevisionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAssetRevisionOutput:
        """Creates a revision of the asset. Asset revisions represent new versions of existing assets, capturing changes
        to either the underlying data or its metadata. They maintain a historical record of how assets evolve over time,
        who made changes, and when those changes occurred. This versioning capability is crucial for governance and
        compliance, allowing organizations to track changes, understand their impact, and roll back if necessary.
        Prerequisites: Asset must already exist in the domain with identifier. formsInput is required when asset has the
        form type. typeRevision should be the latest version of form type. The form content must include all required
        fields (e.g., bucketArn for S3ObjectCollectionForm). The owning project of the original asset must still exist
        and be active. User must have write access to the project and domain.

        Args:
            domain_identifier: The unique identifier of the domain where the asset is being revised.
            identifier: The identifier of the asset.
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
            await self._with_raw_response.create_asset_revision(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    async def create_data_product_revision(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsDataProductsRevisionsRequest | V2DomainsDataProductsRevisionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataProductRevisionOutput:
        """Creates a data product revision. Prerequisites: The original data product must exist in the given domain.
        User must have permissions on the data product. The domain must be valid and accessible. The new revision name
        must comply with naming constraints (if required).

        Args:
            domain_identifier: The ID of the domain where the data product revision is created.
            identifier: The ID of the data product revision.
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
            await self._with_raw_response.create_data_product_revision(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    async def list_asset_revisions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssetRevisionsOutput:
        """Lists the revisions for the asset. Prerequisites: The asset must exist in the domain. There must be at least
        one revision of the asset (which happens automatically after creation). The domain must be valid and active.
        User must have permissions on the asset and domain.

        Args:
            domain_identifier: The identifier of the domain.
            identifier: The identifier of the asset.
            next_token: When the number of revisions is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of revisions, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListAssetRevisions to list the next set of revisions.
            max_results: The maximum number of revisions to return in a single call to ListAssetRevisions. When the
                number of revisions to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAssetRevisions to list the next set of
                revisions.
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
            await self._with_raw_response.list_asset_revisions(
                domain_identifier,
                identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_data_product_revisions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataProductRevisionsOutput:
        """Lists data product revisions. Prerequisites: The data product ID must exist within the domain. User must have
        view permissions on the data product. The domain must be in a valid and accessible state.

        Args:
            domain_identifier: The ID of the domain of the data product revisions that you want to list.
            identifier: The ID of the data product revision.
            max_results: The maximum number of asset filters to return in a single call to ListDataProductRevisions.
                When the number of data product revisions to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListDataProductRevisions to
                list the next set of data product revisions.
            next_token: When the number of data product revisions is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of data
                product revisions, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListDataProductRevisions to list the next set of data product
                revisions.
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
            await self._with_raw_response.list_data_product_revisions(
                domain_identifier,
                identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRevisionsWithRawResponse:
        return self._with_raw_response


class RevisionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_asset_revision(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsAssetsRevisionsRequest | V2DomainsAssetsRevisionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssetRevisionOutput, CreateAssetRevisionErrorBody]:
        """Creates a revision of the asset. Asset revisions represent new versions of existing assets, capturing changes
        to either the underlying data or its metadata. They maintain a historical record of how assets evolve over time,
        who made changes, and when those changes occurred. This versioning capability is crucial for governance and
        compliance, allowing organizations to track changes, understand their impact, and roll back if necessary.
        Prerequisites: Asset must already exist in the domain with identifier. formsInput is required when asset has the
        form type. typeRevision should be the latest version of form type. The form content must include all required
        fields (e.g., bucketArn for S3ObjectCollectionForm). The owning project of the original asset must still exist
        and be active. User must have write access to the project and domain.

        Args:
            domain_identifier: The unique identifier of the domain where the asset is being revised.
            identifier: The identifier of the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}/revisions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAssetsRevisionsRequest | V2DomainsAssetsRevisionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAssetRevisionOutput],
            error_mapper=create_asset_revision_error_mapper,
            request_options=request_options,
        )

    def create_data_product_revision(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsDataProductsRevisionsRequest | V2DomainsDataProductsRevisionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataProductRevisionOutput, CreateDataProductRevisionErrorBody]:
        """Creates a data product revision. Prerequisites: The original data product must exist in the given domain.
        User must have permissions on the data product. The domain must be valid and accessible. The new revision name
        must comply with naming constraints (if required).

        Args:
            domain_identifier: The ID of the domain where the data product revision is created.
            identifier: The ID of the data product revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products/{identifier}/revisions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDataProductsRevisionsRequest | V2DomainsDataProductsRevisionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataProductRevisionOutput],
            error_mapper=create_data_product_revision_error_mapper,
            request_options=request_options,
        )

    def list_asset_revisions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssetRevisionsOutput, ListAssetRevisionsErrorBody]:
        """Lists the revisions for the asset. Prerequisites: The asset must exist in the domain. There must be at least
        one revision of the asset (which happens automatically after creation). The domain must be valid and active.
        User must have permissions on the asset and domain.

        Args:
            domain_identifier: The identifier of the domain.
            identifier: The identifier of the asset.
            next_token: When the number of revisions is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of revisions, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListAssetRevisions to list the next set of revisions.
            max_results: The maximum number of revisions to return in a single call to ListAssetRevisions. When the
                number of revisions to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAssetRevisions to list the next set of
                revisions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}/revisions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssetRevisionsOutput],
            error_mapper=list_asset_revisions_error_mapper,
            request_options=request_options,
        )

    def list_data_product_revisions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataProductRevisionsOutput, ListDataProductRevisionsErrorBody]:
        """Lists data product revisions. Prerequisites: The data product ID must exist within the domain. User must have
        view permissions on the data product. The domain must be in a valid and accessible state.

        Args:
            domain_identifier: The ID of the domain of the data product revisions that you want to list.
            identifier: The ID of the data product revision.
            max_results: The maximum number of asset filters to return in a single call to ListDataProductRevisions.
                When the number of data product revisions to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListDataProductRevisions to
                list the next set of data product revisions.
            next_token: When the number of data product revisions is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of data
                product revisions, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListDataProductRevisions to list the next set of data product
                revisions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products/{identifier}/revisions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataProductRevisionsOutput],
            error_mapper=list_data_product_revisions_error_mapper,
            request_options=request_options,
        )


class AsyncRevisionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_asset_revision(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsAssetsRevisionsRequest | V2DomainsAssetsRevisionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssetRevisionOutput, CreateAssetRevisionErrorBody]:
        """Creates a revision of the asset. Asset revisions represent new versions of existing assets, capturing changes
        to either the underlying data or its metadata. They maintain a historical record of how assets evolve over time,
        who made changes, and when those changes occurred. This versioning capability is crucial for governance and
        compliance, allowing organizations to track changes, understand their impact, and roll back if necessary.
        Prerequisites: Asset must already exist in the domain with identifier. formsInput is required when asset has the
        form type. typeRevision should be the latest version of form type. The form content must include all required
        fields (e.g., bucketArn for S3ObjectCollectionForm). The owning project of the original asset must still exist
        and be active. User must have write access to the project and domain.

        Args:
            domain_identifier: The unique identifier of the domain where the asset is being revised.
            identifier: The identifier of the asset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}/revisions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAssetsRevisionsRequest | V2DomainsAssetsRevisionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAssetRevisionOutput],
            error_mapper=create_asset_revision_error_mapper,
            request_options=request_options,
        )

    async def create_data_product_revision(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsDataProductsRevisionsRequest | V2DomainsDataProductsRevisionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataProductRevisionOutput, CreateDataProductRevisionErrorBody]:
        """Creates a data product revision. Prerequisites: The original data product must exist in the given domain.
        User must have permissions on the data product. The domain must be valid and accessible. The new revision name
        must comply with naming constraints (if required).

        Args:
            domain_identifier: The ID of the domain where the data product revision is created.
            identifier: The ID of the data product revision.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products/{identifier}/revisions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDataProductsRevisionsRequest | V2DomainsDataProductsRevisionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataProductRevisionOutput],
            error_mapper=create_data_product_revision_error_mapper,
            request_options=request_options,
        )

    async def list_asset_revisions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssetRevisionsOutput, ListAssetRevisionsErrorBody]:
        """Lists the revisions for the asset. Prerequisites: The asset must exist in the domain. There must be at least
        one revision of the asset (which happens automatically after creation). The domain must be valid and active.
        User must have permissions on the asset and domain.

        Args:
            domain_identifier: The identifier of the domain.
            identifier: The identifier of the asset.
            next_token: When the number of revisions is greater than the default value for the MaxResults parameter, or
                if you explicitly specify a value for MaxResults that is less than the number of revisions, the response
                includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
                to ListAssetRevisions to list the next set of revisions.
            max_results: The maximum number of revisions to return in a single call to ListAssetRevisions. When the
                number of revisions to be listed is greater than the value of MaxResults, the response contains a
                NextToken value that you can use in a subsequent call to ListAssetRevisions to list the next set of
                revisions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}/revisions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssetRevisionsOutput],
            error_mapper=list_asset_revisions_error_mapper,
            request_options=request_options,
        )

    async def list_data_product_revisions(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataProductRevisionsOutput, ListDataProductRevisionsErrorBody]:
        """Lists data product revisions. Prerequisites: The data product ID must exist within the domain. User must have
        view permissions on the data product. The domain must be in a valid and accessible state.

        Args:
            domain_identifier: The ID of the domain of the data product revisions that you want to list.
            identifier: The ID of the data product revision.
            max_results: The maximum number of asset filters to return in a single call to ListDataProductRevisions.
                When the number of data product revisions to be listed is greater than the value of MaxResults, the
                response contains a NextToken value that you can use in a subsequent call to ListDataProductRevisions to
                list the next set of data product revisions.
            next_token: When the number of data product revisions is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of data
                product revisions, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListDataProductRevisions to list the next set of data product
                revisions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products/{identifier}/revisions"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataProductRevisionsOutput],
            error_mapper=list_data_product_revisions_error_mapper,
            request_options=request_options,
        )
