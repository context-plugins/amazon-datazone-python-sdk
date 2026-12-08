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
from ..errors.delete_data_export_configuration_error import (
    DeleteDataExportConfigurationErrorBody,
    delete_data_export_configuration_error_mapper,
)
from ..errors.get_data_export_configuration_error import (
    GetDataExportConfigurationErrorBody,
    get_data_export_configuration_error_mapper,
)
from ..errors.put_data_export_configuration_error import (
    PutDataExportConfigurationErrorBody,
    put_data_export_configuration_error_mapper,
)
from ..models.get_data_export_configuration_output import GetDataExportConfigurationOutput
from ..models.v2_domains_data_export_configuration_request import (
    V2DomainsDataExportConfigurationRequest,
    V2DomainsDataExportConfigurationRequestDict,
)
from ..server.server import Server


class DataExportConfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataExportConfigurationWithRawResponse(client, server, auth)

    def delete_data_export_configuration(
        self, domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes data export configuration for a domain. This operation does not delete the S3 table created by the
        PutDataExportConfiguration operation. To temporarily disable export without deleting the configuration, use the
        PutDataExportConfiguration operation with the --no-enable-export flag instead. This allows you to re-enable
        export for the same domain using the --enable-export flag without deleting S3 table.

        Args:
            domain_identifier: The domain ID for which you want to delete the data export configuration.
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
            self._with_raw_response.delete_data_export_configuration(domain_identifier, request_options=request_options)
        )

    def get_data_export_configuration(
        self, domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataExportConfigurationOutput:
        """Gets data export configuration details.

        Args:
            domain_identifier: The ID of the domain where you want to get the data export configuration details.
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
            self._with_raw_response.get_data_export_configuration(domain_identifier, request_options=request_options)
        )

    def put_data_export_configuration(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataExportConfigurationRequest | V2DomainsDataExportConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates data export configuration details. If you want to temporarily disable export and later re-enable it
        for the same domain, use the --no-enable-export flag to disable and the --enable-export flag to re-enable. This
        preserves the configuration and allows you to re-enable export without deleting S3 table. You can enable asset
        metadata export for only one domain per account per Region. To enable export for a different domain, complete
        the following steps: Delete the export configuration for the currently enabled domain using the
        DeleteDataExportConfiguration operation. Delete the asset S3 table under the aws-sagemaker-catalog S3 table
        bucket. We recommend backing up the S3 table before deletion. Call the PutDataExportConfiguration API to enable
        export for the new domain.

        Args:
            domain_identifier: The domain ID for which you want to create data export configuration details.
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
            self._with_raw_response.put_data_export_configuration(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataExportConfigurationWithRawResponse:
        return self._with_raw_response


class AsyncDataExportConfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataExportConfigurationWithRawResponse(client, server, auth)

    async def delete_data_export_configuration(
        self, domain_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes data export configuration for a domain. This operation does not delete the S3 table created by the
        PutDataExportConfiguration operation. To temporarily disable export without deleting the configuration, use the
        PutDataExportConfiguration operation with the --no-enable-export flag instead. This allows you to re-enable
        export for the same domain using the --enable-export flag without deleting S3 table.

        Args:
            domain_identifier: The domain ID for which you want to delete the data export configuration.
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
            await self._with_raw_response.delete_data_export_configuration(
                domain_identifier, request_options=request_options
            ),
        )

    async def get_data_export_configuration(
        self, domain_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataExportConfigurationOutput:
        """Gets data export configuration details.

        Args:
            domain_identifier: The ID of the domain where you want to get the data export configuration details.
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
            await self._with_raw_response.get_data_export_configuration(
                domain_identifier, request_options=request_options
            ),
        )

    async def put_data_export_configuration(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataExportConfigurationRequest | V2DomainsDataExportConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates data export configuration details. If you want to temporarily disable export and later re-enable it
        for the same domain, use the --no-enable-export flag to disable and the --enable-export flag to re-enable. This
        preserves the configuration and allows you to re-enable export without deleting S3 table. You can enable asset
        metadata export for only one domain per account per Region. To enable export for a different domain, complete
        the following steps: Delete the export configuration for the currently enabled domain using the
        DeleteDataExportConfiguration operation. Delete the asset S3 table under the aws-sagemaker-catalog S3 table
        bucket. We recommend backing up the S3 table before deletion. Call the PutDataExportConfiguration API to enable
        export for the new domain.

        Args:
            domain_identifier: The domain ID for which you want to create data export configuration details.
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
            await self._with_raw_response.put_data_export_configuration(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataExportConfigurationWithRawResponse:
        return self._with_raw_response


class DataExportConfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_data_export_configuration(
        self, domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDataExportConfigurationErrorBody]:
        """Deletes data export configuration for a domain. This operation does not delete the S3 table created by the
        PutDataExportConfiguration operation. To temporarily disable export without deleting the configuration, use the
        PutDataExportConfiguration operation with the --no-enable-export flag instead. This allows you to re-enable
        export for the same domain using the --enable-export flag without deleting S3 table.

        Args:
            domain_identifier: The domain ID for which you want to delete the data export configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-export-configuration"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_data_export_configuration_error_mapper,
            request_options=request_options,
        )

    def get_data_export_configuration(
        self, domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataExportConfigurationOutput, GetDataExportConfigurationErrorBody]:
        """Gets data export configuration details.

        Args:
            domain_identifier: The ID of the domain where you want to get the data export configuration details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-export-configuration"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataExportConfigurationOutput],
            error_mapper=get_data_export_configuration_error_mapper,
            request_options=request_options,
        )

    def put_data_export_configuration(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataExportConfigurationRequest | V2DomainsDataExportConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutDataExportConfigurationErrorBody]:
        """Creates data export configuration details. If you want to temporarily disable export and later re-enable it
        for the same domain, use the --no-enable-export flag to disable and the --enable-export flag to re-enable. This
        preserves the configuration and allows you to re-enable export without deleting S3 table. You can enable asset
        metadata export for only one domain per account per Region. To enable export for a different domain, complete
        the following steps: Delete the export configuration for the currently enabled domain using the
        DeleteDataExportConfiguration operation. Delete the asset S3 table under the aws-sagemaker-catalog S3 table
        bucket. We recommend backing up the S3 table before deletion. Call the PutDataExportConfiguration API to enable
        export for the new domain.

        Args:
            domain_identifier: The domain ID for which you want to create data export configuration details.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-export-configuration"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsDataExportConfigurationRequest | V2DomainsDataExportConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_data_export_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncDataExportConfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_data_export_configuration(
        self, domain_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDataExportConfigurationErrorBody]:
        """Deletes data export configuration for a domain. This operation does not delete the S3 table created by the
        PutDataExportConfiguration operation. To temporarily disable export without deleting the configuration, use the
        PutDataExportConfiguration operation with the --no-enable-export flag instead. This allows you to re-enable
        export for the same domain using the --enable-export flag without deleting S3 table.

        Args:
            domain_identifier: The domain ID for which you want to delete the data export configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-export-configuration"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_data_export_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_data_export_configuration(
        self, domain_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataExportConfigurationOutput, GetDataExportConfigurationErrorBody]:
        """Gets data export configuration details.

        Args:
            domain_identifier: The ID of the domain where you want to get the data export configuration details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-export-configuration"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataExportConfigurationOutput],
            error_mapper=get_data_export_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_data_export_configuration(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsDataExportConfigurationRequest | V2DomainsDataExportConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutDataExportConfigurationErrorBody]:
        """Creates data export configuration details. If you want to temporarily disable export and later re-enable it
        for the same domain, use the --no-enable-export flag to disable and the --enable-export flag to re-enable. This
        preserves the configuration and allows you to re-enable export without deleting S3 table. You can enable asset
        metadata export for only one domain per account per Region. To enable export for a different domain, complete
        the following steps: Delete the export configuration for the currently enabled domain using the
        DeleteDataExportConfiguration operation. Delete the asset S3 table under the aws-sagemaker-catalog S3 table
        bucket. We recommend backing up the S3 table before deletion. Call the PutDataExportConfiguration API to enable
        export for the new domain.

        Args:
            domain_identifier: The domain ID for which you want to create data export configuration details.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/data-export-configuration"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsDataExportConfigurationRequest | V2DomainsDataExportConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_data_export_configuration_error_mapper,
            request_options=request_options,
        )
