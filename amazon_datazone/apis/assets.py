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
from ..errors.create_asset_error import CreateAssetErrorBody, create_asset_error_mapper
from ..errors.delete_asset_error import DeleteAssetErrorBody, delete_asset_error_mapper
from ..errors.get_asset_error import GetAssetErrorBody, get_asset_error_mapper
from ..models.create_asset_output import CreateAssetOutput
from ..models.get_asset_output import GetAssetOutput
from ..models.v2_domains_assets_request import V2DomainsAssetsRequest, V2DomainsAssetsRequestDict
from ..server.server import Server


class Assets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssetsWithRawResponse(client, server, auth)

    def create_asset(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAssetsRequest | V2DomainsAssetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAssetOutput:
        """Creates an asset in Amazon DataZone catalog. Before creating assets, make sure that the following
        requirements are met: --domain-identifier must refer to an existing domain. --owning-project-identifier must be
        a valid project within the domain. Asset type must be created beforehand using create-asset-type, or be a
        supported system-defined type. For more information, see create-asset-type. --type-revision (if used) must match
        a valid revision of the asset type. formsInput is required when it is associated as required in the asset-type.
        For more information, see create-form-type. Form content must include all required fields as per the form schema
        (e.g., bucketArn). You must invoke the following pre-requisite commands before invoking this API: CreateFormType
        CreateAssetType

        Args:
            domain_identifier: Amazon DataZone domain where the asset is created.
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
            self._with_raw_response.create_asset(domain_identifier, body=body, request_options=request_options)
        )

    def delete_asset(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an asset in Amazon DataZone. --domain-identifier must refer to a valid and existing domain.
        --identifier must refer to an existing asset in the specified domain. Asset must not be referenced in any
        existing asset filters. Asset must not be linked to any draft or published data product. User must have delete
        permissions for the domain and project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset is deleted.
            identifier: The identifier of the asset that is deleted.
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
            self._with_raw_response.delete_asset(domain_identifier, identifier, request_options=request_options)
        )

    def get_asset(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAssetOutput:
        """Gets an Amazon DataZone asset. An asset is the fundamental building block in Amazon DataZone, representing
        any data resource that needs to be cataloged and managed. It can take many forms, from Amazon S3 buckets and
        database tables to dashboards and machine learning models. Each asset contains comprehensive metadata about the
        resource, including its location, schema, ownership, and lineage information. Assets are essential for
        organizing and managing data resources across an organization, making them discoverable and usable while
        maintaining proper governance. Before using the Amazon DataZone GetAsset command, ensure the following
        prerequisites are met: Domain identifier must exist and be valid Asset identifier must exist User must have the
        required permissions to perform the action

        Args:
            domain_identifier: The ID of the Amazon DataZone domain to which the asset belongs.
            identifier: The ID of the Amazon DataZone asset. This parameter supports either the value of assetId or
                externalIdentifier as input. If you are passing the value of externalIdentifier, you must prefix this
                value with externalIdentifer%2F.
            revision: The revision of the Amazon DataZone asset.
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
            self._with_raw_response.get_asset(
                domain_identifier, identifier, revision=revision, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AssetsWithRawResponse:
        return self._with_raw_response


class AsyncAssets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssetsWithRawResponse(client, server, auth)

    async def create_asset(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAssetsRequest | V2DomainsAssetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAssetOutput:
        """Creates an asset in Amazon DataZone catalog. Before creating assets, make sure that the following
        requirements are met: --domain-identifier must refer to an existing domain. --owning-project-identifier must be
        a valid project within the domain. Asset type must be created beforehand using create-asset-type, or be a
        supported system-defined type. For more information, see create-asset-type. --type-revision (if used) must match
        a valid revision of the asset type. formsInput is required when it is associated as required in the asset-type.
        For more information, see create-form-type. Form content must include all required fields as per the form schema
        (e.g., bucketArn). You must invoke the following pre-requisite commands before invoking this API: CreateFormType
        CreateAssetType

        Args:
            domain_identifier: Amazon DataZone domain where the asset is created.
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
            await self._with_raw_response.create_asset(domain_identifier, body=body, request_options=request_options)
        )

    async def delete_asset(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an asset in Amazon DataZone. --domain-identifier must refer to a valid and existing domain.
        --identifier must refer to an existing asset in the specified domain. Asset must not be referenced in any
        existing asset filters. Asset must not be linked to any draft or published data product. User must have delete
        permissions for the domain and project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset is deleted.
            identifier: The identifier of the asset that is deleted.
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
            await self._with_raw_response.delete_asset(domain_identifier, identifier, request_options=request_options)
        )

    async def get_asset(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAssetOutput:
        """Gets an Amazon DataZone asset. An asset is the fundamental building block in Amazon DataZone, representing
        any data resource that needs to be cataloged and managed. It can take many forms, from Amazon S3 buckets and
        database tables to dashboards and machine learning models. Each asset contains comprehensive metadata about the
        resource, including its location, schema, ownership, and lineage information. Assets are essential for
        organizing and managing data resources across an organization, making them discoverable and usable while
        maintaining proper governance. Before using the Amazon DataZone GetAsset command, ensure the following
        prerequisites are met: Domain identifier must exist and be valid Asset identifier must exist User must have the
        required permissions to perform the action

        Args:
            domain_identifier: The ID of the Amazon DataZone domain to which the asset belongs.
            identifier: The ID of the Amazon DataZone asset. This parameter supports either the value of assetId or
                externalIdentifier as input. If you are passing the value of externalIdentifier, you must prefix this
                value with externalIdentifer%2F.
            revision: The revision of the Amazon DataZone asset.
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
            await self._with_raw_response.get_asset(
                domain_identifier, identifier, revision=revision, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAssetsWithRawResponse:
        return self._with_raw_response


class AssetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_asset(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAssetsRequest | V2DomainsAssetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssetOutput, CreateAssetErrorBody]:
        """Creates an asset in Amazon DataZone catalog. Before creating assets, make sure that the following
        requirements are met: --domain-identifier must refer to an existing domain. --owning-project-identifier must be
        a valid project within the domain. Asset type must be created beforehand using create-asset-type, or be a
        supported system-defined type. For more information, see create-asset-type. --type-revision (if used) must match
        a valid revision of the asset type. formsInput is required when it is associated as required in the asset-type.
        For more information, see create-form-type. Form content must include all required fields as per the form schema
        (e.g., bucketArn). You must invoke the following pre-requisite commands before invoking this API: CreateFormType
        CreateAssetType

        Args:
            domain_identifier: Amazon DataZone domain where the asset is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAssetsRequest | V2DomainsAssetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAssetOutput],
            error_mapper=create_asset_error_mapper,
            request_options=request_options,
        )

    def delete_asset(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssetErrorBody]:
        """Deletes an asset in Amazon DataZone. --domain-identifier must refer to a valid and existing domain.
        --identifier must refer to an existing asset in the specified domain. Asset must not be referenced in any
        existing asset filters. Asset must not be linked to any draft or published data product. User must have delete
        permissions for the domain and project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset is deleted.
            identifier: The identifier of the asset that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_asset_error_mapper,
            request_options=request_options,
        )

    def get_asset(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssetOutput, GetAssetErrorBody]:
        """Gets an Amazon DataZone asset. An asset is the fundamental building block in Amazon DataZone, representing
        any data resource that needs to be cataloged and managed. It can take many forms, from Amazon S3 buckets and
        database tables to dashboards and machine learning models. Each asset contains comprehensive metadata about the
        resource, including its location, schema, ownership, and lineage information. Assets are essential for
        organizing and managing data resources across an organization, making them discoverable and usable while
        maintaining proper governance. Before using the Amazon DataZone GetAsset command, ensure the following
        prerequisites are met: Domain identifier must exist and be valid Asset identifier must exist User must have the
        required permissions to perform the action

        Args:
            domain_identifier: The ID of the Amazon DataZone domain to which the asset belongs.
            identifier: The ID of the Amazon DataZone asset. This parameter supports either the value of assetId or
                externalIdentifier as input. If you are passing the value of externalIdentifier, you must prefix this
                value with externalIdentifer%2F.
            revision: The revision of the Amazon DataZone asset.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssetOutput],
            error_mapper=get_asset_error_mapper,
            request_options=request_options,
        )


class AsyncAssetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_asset(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsAssetsRequest | V2DomainsAssetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssetOutput, CreateAssetErrorBody]:
        """Creates an asset in Amazon DataZone catalog. Before creating assets, make sure that the following
        requirements are met: --domain-identifier must refer to an existing domain. --owning-project-identifier must be
        a valid project within the domain. Asset type must be created beforehand using create-asset-type, or be a
        supported system-defined type. For more information, see create-asset-type. --type-revision (if used) must match
        a valid revision of the asset type. formsInput is required when it is associated as required in the asset-type.
        For more information, see create-form-type. Form content must include all required fields as per the form schema
        (e.g., bucketArn). You must invoke the following pre-requisite commands before invoking this API: CreateFormType
        CreateAssetType

        Args:
            domain_identifier: Amazon DataZone domain where the asset is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsAssetsRequest | V2DomainsAssetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAssetOutput],
            error_mapper=create_asset_error_mapper,
            request_options=request_options,
        )

    async def delete_asset(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssetErrorBody]:
        """Deletes an asset in Amazon DataZone. --domain-identifier must refer to a valid and existing domain.
        --identifier must refer to an existing asset in the specified domain. Asset must not be referenced in any
        existing asset filters. Asset must not be linked to any draft or published data product. User must have delete
        permissions for the domain and project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the asset is deleted.
            identifier: The identifier of the asset that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_asset_error_mapper,
            request_options=request_options,
        )

    async def get_asset(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAssetOutput, GetAssetErrorBody]:
        """Gets an Amazon DataZone asset. An asset is the fundamental building block in Amazon DataZone, representing
        any data resource that needs to be cataloged and managed. It can take many forms, from Amazon S3 buckets and
        database tables to dashboards and machine learning models. Each asset contains comprehensive metadata about the
        resource, including its location, schema, ownership, and lineage information. Assets are essential for
        organizing and managing data resources across an organization, making them discoverable and usable while
        maintaining proper governance. Before using the Amazon DataZone GetAsset command, ensure the following
        prerequisites are met: Domain identifier must exist and be valid Asset identifier must exist User must have the
        required permissions to perform the action

        Args:
            domain_identifier: The ID of the Amazon DataZone domain to which the asset belongs.
            identifier: The ID of the Amazon DataZone asset. This parameter supports either the value of assetId or
                externalIdentifier as input. If you are passing the value of externalIdentifier, you must prefix this
                value with externalIdentifer%2F.
            revision: The revision of the Amazon DataZone asset.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/assets/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssetOutput],
            error_mapper=get_asset_error_mapper,
            request_options=request_options,
        )
