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
from ..errors.create_data_product_error import CreateDataProductErrorBody, create_data_product_error_mapper
from ..errors.delete_data_product_error import DeleteDataProductErrorBody, delete_data_product_error_mapper
from ..errors.get_data_product_error import GetDataProductErrorBody, get_data_product_error_mapper
from ..models.create_data_product_output import CreateDataProductOutput
from ..models.get_data_product_output import GetDataProductOutput
from ..models.v2_domains_data_products_request import V2DomainsDataProductsRequest, V2DomainsDataProductsRequestDict
from ..server.server import Server


class DataProducts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataProductsWithRawResponse(client, server, auth)

    def create_data_product(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataProductsRequest | V2DomainsDataProductsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataProductOutput:
        """Creates a data product. A data product is a comprehensive package that combines data assets with their
        associated metadata, documentation, and access controls. It's designed to serve specific business needs or use
        cases, making it easier for users to find and consume data appropriately. Data products include important
        information about data quality, freshness, and usage guidelines, effectively bridging the gap between data
        producers and consumers while ensuring proper governance. Prerequisites: The domain must exist and be
        accessible. The owning project must be valid and active. The name must be unique within the domain (no existing
        data product with the same name). User must have create permissions for data products in the project.

        Args:
            domain_identifier: The ID of the domain where the data product is created.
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
            self._with_raw_response.create_data_product(domain_identifier, body=body, request_options=request_options)
        )

    def delete_data_product(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a data product in Amazon DataZone. Prerequisites: The data product must exist and not be deleted or
        archived. The user must have delete permissions for the data product. Domain and project must be active.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data product is deleted.
            identifier: The identifier of the data product that is deleted.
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
            self._with_raw_response.delete_data_product(domain_identifier, identifier, request_options=request_options)
        )

    def get_data_product(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDataProductOutput:
        """Gets the data product. Prerequisites: The data product ID must exist. The domain must be valid and
        accessible. User must have read or discovery permissions for the data product.

        Args:
            domain_identifier: The ID of the domain where the data product lives.
            identifier: The ID of the data product.
            revision: The revision of the data product.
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
            self._with_raw_response.get_data_product(
                domain_identifier, identifier, revision=revision, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataProductsWithRawResponse:
        return self._with_raw_response


class AsyncDataProducts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataProductsWithRawResponse(client, server, auth)

    async def create_data_product(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataProductsRequest | V2DomainsDataProductsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataProductOutput:
        """Creates a data product. A data product is a comprehensive package that combines data assets with their
        associated metadata, documentation, and access controls. It's designed to serve specific business needs or use
        cases, making it easier for users to find and consume data appropriately. Data products include important
        information about data quality, freshness, and usage guidelines, effectively bridging the gap between data
        producers and consumers while ensuring proper governance. Prerequisites: The domain must exist and be
        accessible. The owning project must be valid and active. The name must be unique within the domain (no existing
        data product with the same name). User must have create permissions for data products in the project.

        Args:
            domain_identifier: The ID of the domain where the data product is created.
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
            await self._with_raw_response.create_data_product(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_data_product(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a data product in Amazon DataZone. Prerequisites: The data product must exist and not be deleted or
        archived. The user must have delete permissions for the data product. Domain and project must be active.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data product is deleted.
            identifier: The identifier of the data product that is deleted.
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
            await self._with_raw_response.delete_data_product(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_data_product(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDataProductOutput:
        """Gets the data product. Prerequisites: The data product ID must exist. The domain must be valid and
        accessible. User must have read or discovery permissions for the data product.

        Args:
            domain_identifier: The ID of the domain where the data product lives.
            identifier: The ID of the data product.
            revision: The revision of the data product.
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
            await self._with_raw_response.get_data_product(
                domain_identifier, identifier, revision=revision, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataProductsWithRawResponse:
        return self._with_raw_response


class DataProductsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_product(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataProductsRequest | V2DomainsDataProductsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataProductOutput, CreateDataProductErrorBody]:
        """Creates a data product. A data product is a comprehensive package that combines data assets with their
        associated metadata, documentation, and access controls. It's designed to serve specific business needs or use
        cases, making it easier for users to find and consume data appropriately. Data products include important
        information about data quality, freshness, and usage guidelines, effectively bridging the gap between data
        producers and consumers while ensuring proper governance. Prerequisites: The domain must exist and be
        accessible. The owning project must be valid and active. The name must be unique within the domain (no existing
        data product with the same name). User must have create permissions for data products in the project.

        Args:
            domain_identifier: The ID of the domain where the data product is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDataProductsRequest | V2DomainsDataProductsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataProductOutput],
            error_mapper=create_data_product_error_mapper,
            request_options=request_options,
        )

    def delete_data_product(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDataProductErrorBody]:
        """Deletes a data product in Amazon DataZone. Prerequisites: The data product must exist and not be deleted or
        archived. The user must have delete permissions for the data product. Domain and project must be active.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data product is deleted.
            identifier: The identifier of the data product that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_data_product_error_mapper,
            request_options=request_options,
        )

    def get_data_product(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDataProductOutput, GetDataProductErrorBody]:
        """Gets the data product. Prerequisites: The data product ID must exist. The domain must be valid and
        accessible. User must have read or discovery permissions for the data product.

        Args:
            domain_identifier: The ID of the domain where the data product lives.
            identifier: The ID of the data product.
            revision: The revision of the data product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataProductOutput],
            error_mapper=get_data_product_error_mapper,
            request_options=request_options,
        )


class AsyncDataProductsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_product(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataProductsRequest | V2DomainsDataProductsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataProductOutput, CreateDataProductErrorBody]:
        """Creates a data product. A data product is a comprehensive package that combines data assets with their
        associated metadata, documentation, and access controls. It's designed to serve specific business needs or use
        cases, making it easier for users to find and consume data appropriately. Data products include important
        information about data quality, freshness, and usage guidelines, effectively bridging the gap between data
        producers and consumers while ensuring proper governance. Prerequisites: The domain must exist and be
        accessible. The owning project must be valid and active. The name must be unique within the domain (no existing
        data product with the same name). User must have create permissions for data products in the project.

        Args:
            domain_identifier: The ID of the domain where the data product is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsDataProductsRequest | V2DomainsDataProductsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataProductOutput],
            error_mapper=create_data_product_error_mapper,
            request_options=request_options,
        )

    async def delete_data_product(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDataProductErrorBody]:
        """Deletes a data product in Amazon DataZone. Prerequisites: The data product must exist and not be deleted or
        archived. The user must have delete permissions for the data product. Domain and project must be active.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the data product is deleted.
            identifier: The identifier of the data product that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_data_product_error_mapper,
            request_options=request_options,
        )

    async def get_data_product(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDataProductOutput, GetDataProductErrorBody]:
        """Gets the data product. Prerequisites: The data product ID must exist. The domain must be valid and
        accessible. User must have read or discovery permissions for the data product.

        Args:
            domain_identifier: The ID of the domain where the data product lives.
            identifier: The ID of the data product.
            revision: The revision of the data product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-products/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataProductOutput],
            error_mapper=get_data_product_error_mapper,
            request_options=request_options,
        )
