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
from ..errors.create_asset_type_error import CreateAssetTypeErrorBody, create_asset_type_error_mapper
from ..errors.delete_asset_type_error import DeleteAssetTypeErrorBody, delete_asset_type_error_mapper
from ..errors.get_asset_type_error import GetAssetTypeErrorBody, get_asset_type_error_mapper
from ..models.create_asset_type_output import CreateAssetTypeOutput
from ..models.get_asset_type_output import GetAssetTypeOutput
from ..models.v2_domains_asset_types_request import V2DomainsAssetTypesRequest, V2DomainsAssetTypesRequestDict
from ..server.server import Server


class AssetTypes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssetTypesWithRawResponse(client, server, auth)

    def create_asset_type(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAssetTypesRequest | V2DomainsAssetTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAssetTypeOutput:
        """Creates a custom asset type. Prerequisites: The formsInput field is required, however, can be passed as empty
        (e.g. -forms-input {}). You must have CreateAssetType permissions. The domain-identifier and
        owning-project-identifier must be valid and active. The name of the asset type must be unique within the domain
        — duplicate names will cause failure. JSON input must be valid — incorrect formatting causes Invalid JSON
        errors.

        Args:
            domain_identifier: The unique identifier of the Amazon DataZone domain where the custom asset type is being
                created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ServiceQuotaExceededException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_asset_type(domain_identifier, body=body, request_options=request_options)
        )

    def delete_asset_type(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an asset type in Amazon DataZone. Prerequisites: The asset type must exist in the domain. You must
        have DeleteAssetType permission. The asset type must not be in use (e.g., assigned to any asset). If used,
        deletion will fail. You should retrieve the asset type using get-asset-type to confirm its presence before
        deletion.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset type is deleted.
            identifier: The identifier of the asset type that is deleted.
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
            self._with_raw_response.delete_asset_type(domain_identifier, identifier, request_options=request_options)
        )

    def get_asset_type(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAssetTypeOutput:
        """Gets an Amazon DataZone asset type. Asset types define the categories and characteristics of different kinds
        of data assets within Amazon DataZone.. They determine what metadata fields are required, what operations are
        possible, and how the asset integrates with other Amazon Web Services services. Asset types can range from
        built-in types like Amazon S3 buckets and Amazon Web Services Glue tables to custom types defined for specific
        organizational needs. Understanding asset types is crucial for properly organizing and managing different kinds
        of data resources. Prerequisites: The asset type with identifier must exist in the domain.
        ResourceNotFoundException. You must have the GetAssetType permission. Ensure the domain-identifier value is
        correct and accessible.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset type exists.
            identifier: The ID of the asset type.
            revision: The revision of the asset type.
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
            self._with_raw_response.get_asset_type(
                domain_identifier, identifier, revision=revision, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AssetTypesWithRawResponse:
        return self._with_raw_response


class AsyncAssetTypes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssetTypesWithRawResponse(client, server, auth)

    async def create_asset_type(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAssetTypesRequest | V2DomainsAssetTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAssetTypeOutput:
        """Creates a custom asset type. Prerequisites: The formsInput field is required, however, can be passed as empty
        (e.g. -forms-input {}). You must have CreateAssetType permissions. The domain-identifier and
        owning-project-identifier must be valid and active. The name of the asset type must be unique within the domain
        — duplicate names will cause failure. JSON input must be valid — incorrect formatting causes Invalid JSON
        errors.

        Args:
            domain_identifier: The unique identifier of the Amazon DataZone domain where the custom asset type is being
                created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException ConflictException InternalServerException
                ServiceQuotaExceededException ThrottlingException; ThrottlingException ValidationException
                UnauthorizedException ``error`` is ``ValidationException | UnauthorizedException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_asset_type(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_asset_type(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an asset type in Amazon DataZone. Prerequisites: The asset type must exist in the domain. You must
        have DeleteAssetType permission. The asset type must not be in use (e.g., assigned to any asset). If used,
        deletion will fail. You should retrieve the asset type using get-asset-type to confirm its presence before
        deletion.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset type is deleted.
            identifier: The identifier of the asset type that is deleted.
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
            await self._with_raw_response.delete_asset_type(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_asset_type(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAssetTypeOutput:
        """Gets an Amazon DataZone asset type. Asset types define the categories and characteristics of different kinds
        of data assets within Amazon DataZone.. They determine what metadata fields are required, what operations are
        possible, and how the asset integrates with other Amazon Web Services services. Asset types can range from
        built-in types like Amazon S3 buckets and Amazon Web Services Glue tables to custom types defined for specific
        organizational needs. Understanding asset types is crucial for properly organizing and managing different kinds
        of data resources. Prerequisites: The asset type with identifier must exist in the domain.
        ResourceNotFoundException. You must have the GetAssetType permission. Ensure the domain-identifier value is
        correct and accessible.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset type exists.
            identifier: The ID of the asset type.
            revision: The revision of the asset type.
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
            await self._with_raw_response.get_asset_type(
                domain_identifier, identifier, revision=revision, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAssetTypesWithRawResponse:
        return self._with_raw_response


class AssetTypesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_asset_type(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAssetTypesRequest | V2DomainsAssetTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssetTypeOutput, CreateAssetTypeErrorBody]:
        """Creates a custom asset type. Prerequisites: The formsInput field is required, however, can be passed as empty
        (e.g. -forms-input {}). You must have CreateAssetType permissions. The domain-identifier and
        owning-project-identifier must be valid and active. The name of the asset type must be unique within the domain
        — duplicate names will cause failure. JSON input must be valid — incorrect formatting causes Invalid JSON
        errors.

        Args:
            domain_identifier: The unique identifier of the Amazon DataZone domain where the custom asset type is being
                created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/asset-types"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAssetTypesRequest | V2DomainsAssetTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAssetTypeOutput],
            error_mapper=create_asset_type_error_mapper,
            request_options=request_options,
        )

    def delete_asset_type(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssetTypeErrorBody]:
        """Deletes an asset type in Amazon DataZone. Prerequisites: The asset type must exist in the domain. You must
        have DeleteAssetType permission. The asset type must not be in use (e.g., assigned to any asset). If used,
        deletion will fail. You should retrieve the asset type using get-asset-type to confirm its presence before
        deletion.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset type is deleted.
            identifier: The identifier of the asset type that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/asset-types/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_asset_type_error_mapper,
            request_options=request_options,
        )

    def get_asset_type(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssetTypeOutput, GetAssetTypeErrorBody]:
        """Gets an Amazon DataZone asset type. Asset types define the categories and characteristics of different kinds
        of data assets within Amazon DataZone.. They determine what metadata fields are required, what operations are
        possible, and how the asset integrates with other Amazon Web Services services. Asset types can range from
        built-in types like Amazon S3 buckets and Amazon Web Services Glue tables to custom types defined for specific
        organizational needs. Understanding asset types is crucial for properly organizing and managing different kinds
        of data resources. Prerequisites: The asset type with identifier must exist in the domain.
        ResourceNotFoundException. You must have the GetAssetType permission. Ensure the domain-identifier value is
        correct and accessible.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset type exists.
            identifier: The ID of the asset type.
            revision: The revision of the asset type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/asset-types/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssetTypeOutput],
            error_mapper=get_asset_type_error_mapper,
            request_options=request_options,
        )


class AsyncAssetTypesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_asset_type(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAssetTypesRequest | V2DomainsAssetTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssetTypeOutput, CreateAssetTypeErrorBody]:
        """Creates a custom asset type. Prerequisites: The formsInput field is required, however, can be passed as empty
        (e.g. -forms-input {}). You must have CreateAssetType permissions. The domain-identifier and
        owning-project-identifier must be valid and active. The name of the asset type must be unique within the domain
        — duplicate names will cause failure. JSON input must be valid — incorrect formatting causes Invalid JSON
        errors.

        Args:
            domain_identifier: The unique identifier of the Amazon DataZone domain where the custom asset type is being
                created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/asset-types"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAssetTypesRequest | V2DomainsAssetTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAssetTypeOutput],
            error_mapper=create_asset_type_error_mapper,
            request_options=request_options,
        )

    async def delete_asset_type(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssetTypeErrorBody]:
        """Deletes an asset type in Amazon DataZone. Prerequisites: The asset type must exist in the domain. You must
        have DeleteAssetType permission. The asset type must not be in use (e.g., assigned to any asset). If used,
        deletion will fail. You should retrieve the asset type using get-asset-type to confirm its presence before
        deletion.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset type is deleted.
            identifier: The identifier of the asset type that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/asset-types/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_asset_type_error_mapper,
            request_options=request_options,
        )

    async def get_asset_type(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssetTypeOutput, GetAssetTypeErrorBody]:
        """Gets an Amazon DataZone asset type. Asset types define the categories and characteristics of different kinds
        of data assets within Amazon DataZone.. They determine what metadata fields are required, what operations are
        possible, and how the asset integrates with other Amazon Web Services services. Asset types can range from
        built-in types like Amazon S3 buckets and Amazon Web Services Glue tables to custom types defined for specific
        organizational needs. Understanding asset types is crucial for properly organizing and managing different kinds
        of data resources. Prerequisites: The asset type with identifier must exist in the domain.
        ResourceNotFoundException. You must have the GetAssetType permission. Ensure the domain-identifier value is
        correct and accessible.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset type exists.
            identifier: The ID of the asset type.
            revision: The revision of the asset type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/asset-types/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssetTypeOutput],
            error_mapper=get_asset_type_error_mapper,
            request_options=request_options,
        )
