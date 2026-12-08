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
from ..errors.get_metadata_generation_run_error import (
    GetMetadataGenerationRunErrorBody,
    get_metadata_generation_run_error_mapper,
)
from ..errors.list_metadata_generation_runs_error import (
    ListMetadataGenerationRunsErrorBody,
    list_metadata_generation_runs_error_mapper,
)
from ..errors.start_metadata_generation_run_error import (
    StartMetadataGenerationRunErrorBody,
    start_metadata_generation_run_error_mapper,
)
from ..models.enums.status_list_metadata_generation_runs import StatusListMetadataGenerationRunsOrStr
from ..models.enums.type_variant_vipskw import TypeVariantVipskwOrStr
from ..models.get_metadata_generation_run_output import GetMetadataGenerationRunOutput
from ..models.list_metadata_generation_runs_output import ListMetadataGenerationRunsOutput
from ..models.start_metadata_generation_run_output import StartMetadataGenerationRunOutput
from ..models.v2_domains_metadata_generation_runs_request import (
    V2DomainsMetadataGenerationRunsRequest,
    V2DomainsMetadataGenerationRunsRequestDict,
)
from ..server.server import Server


class MetadataGenerationRuns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetadataGenerationRunsWithRawResponse(client, server, auth)

    def get_metadata_generation_run(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        type_: TypeVariantVipskwOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMetadataGenerationRunOutput:
        """Gets a metadata generation run in Amazon DataZone. Prerequisites: Valid domain and run identifier. The
        metadata generation run must exist. User must have read access to the metadata run.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain the metadata generation run of which you want to
                get.
            identifier: The identifier of the metadata generation run.
            type_: The type of the metadata generation run.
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
            self._with_raw_response.get_metadata_generation_run(
                domain_identifier, identifier, type_=type_, request_options=request_options
            ),
        )

    def list_metadata_generation_runs(
        self,
        domain_identifier: str,
        *,
        status: StatusListMetadataGenerationRunsOrStr | None = None,
        type_: TypeVariantVipskwOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        target_identifier: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMetadataGenerationRunsOutput:
        """Lists all metadata generation runs. Metadata generation runs represent automated processes that leverage
        AI/ML capabilities to create or enhance asset metadata at scale. This feature helps organizations maintain
        comprehensive and consistent metadata across large numbers of assets without manual intervention. It can
        automatically generate business descriptions, tags, and other metadata elements, significantly reducing the time
        and effort required for metadata management while improving consistency and completeness. Prerequisites: Valid
        domain identifier. User must have access to metadata generation runs in the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where you want to list metadata generation runs.
            status: The status of the metadata generation runs.
            type_: The type of the metadata generation runs.
            next_token: When the number of metadata generation runs is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of metadata
                generation runs, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions.
            max_results: The maximum number of metadata generation runs to return in a single call to
                ListMetadataGenerationRuns. When the number of metadata generation runs to be listed is greater than the
                value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListMetadataGenerationRuns to list the next set of revisions.
            target_identifier: The target ID for which you want to list metadata generation runs.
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
            self._with_raw_response.list_metadata_generation_runs(
                domain_identifier,
                status=status,
                type_=type_,
                next_token=next_token,
                max_results=max_results,
                target_identifier=target_identifier,
                request_options=request_options,
            ),
        )

    def start_metadata_generation_run(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsMetadataGenerationRunsRequest | V2DomainsMetadataGenerationRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartMetadataGenerationRunOutput:
        """Starts the metadata generation run. Prerequisites: Asset must be created and belong to the specified domain
        and project. Asset type must be supported for metadata generation (e.g., Amazon Web Services Glue table). Asset
        must have a structured schema with valid rows and columns. Valid values for --type: BUSINESS_DESCRIPTIONS,
        BUSINESS_NAMES, BUSINESS_GLOSSARY_ASSOCIATIONS. The user must have permission to run metadata generation in the
        domain/project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where you want to start a metadata generation run.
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
            self._with_raw_response.start_metadata_generation_run(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MetadataGenerationRunsWithRawResponse:
        return self._with_raw_response


class AsyncMetadataGenerationRuns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetadataGenerationRunsWithRawResponse(client, server, auth)

    async def get_metadata_generation_run(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        type_: TypeVariantVipskwOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMetadataGenerationRunOutput:
        """Gets a metadata generation run in Amazon DataZone. Prerequisites: Valid domain and run identifier. The
        metadata generation run must exist. User must have read access to the metadata run.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain the metadata generation run of which you want to
                get.
            identifier: The identifier of the metadata generation run.
            type_: The type of the metadata generation run.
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
            await self._with_raw_response.get_metadata_generation_run(
                domain_identifier, identifier, type_=type_, request_options=request_options
            ),
        )

    async def list_metadata_generation_runs(
        self,
        domain_identifier: str,
        *,
        status: StatusListMetadataGenerationRunsOrStr | None = None,
        type_: TypeVariantVipskwOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        target_identifier: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMetadataGenerationRunsOutput:
        """Lists all metadata generation runs. Metadata generation runs represent automated processes that leverage
        AI/ML capabilities to create or enhance asset metadata at scale. This feature helps organizations maintain
        comprehensive and consistent metadata across large numbers of assets without manual intervention. It can
        automatically generate business descriptions, tags, and other metadata elements, significantly reducing the time
        and effort required for metadata management while improving consistency and completeness. Prerequisites: Valid
        domain identifier. User must have access to metadata generation runs in the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where you want to list metadata generation runs.
            status: The status of the metadata generation runs.
            type_: The type of the metadata generation runs.
            next_token: When the number of metadata generation runs is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of metadata
                generation runs, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions.
            max_results: The maximum number of metadata generation runs to return in a single call to
                ListMetadataGenerationRuns. When the number of metadata generation runs to be listed is greater than the
                value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListMetadataGenerationRuns to list the next set of revisions.
            target_identifier: The target ID for which you want to list metadata generation runs.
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
            await self._with_raw_response.list_metadata_generation_runs(
                domain_identifier,
                status=status,
                type_=type_,
                next_token=next_token,
                max_results=max_results,
                target_identifier=target_identifier,
                request_options=request_options,
            ),
        )

    async def start_metadata_generation_run(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsMetadataGenerationRunsRequest | V2DomainsMetadataGenerationRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartMetadataGenerationRunOutput:
        """Starts the metadata generation run. Prerequisites: Asset must be created and belong to the specified domain
        and project. Asset type must be supported for metadata generation (e.g., Amazon Web Services Glue table). Asset
        must have a structured schema with valid rows and columns. Valid values for --type: BUSINESS_DESCRIPTIONS,
        BUSINESS_NAMES, BUSINESS_GLOSSARY_ASSOCIATIONS. The user must have permission to run metadata generation in the
        domain/project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where you want to start a metadata generation run.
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
            await self._with_raw_response.start_metadata_generation_run(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMetadataGenerationRunsWithRawResponse:
        return self._with_raw_response


class MetadataGenerationRunsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_metadata_generation_run(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        type_: TypeVariantVipskwOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMetadataGenerationRunOutput, GetMetadataGenerationRunErrorBody]:
        """Gets a metadata generation run in Amazon DataZone. Prerequisites: Valid domain and run identifier. The
        metadata generation run must exist. User must have read access to the metadata run.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain the metadata generation run of which you want to
                get.
            identifier: The identifier of the metadata generation run.
            type_: The type of the metadata generation run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/metadata-generation-runs/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[TypeVariantVipskwOrStr | None]("type", type_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMetadataGenerationRunOutput],
            error_mapper=get_metadata_generation_run_error_mapper,
            request_options=request_options,
        )

    def list_metadata_generation_runs(
        self,
        domain_identifier: str,
        *,
        status: StatusListMetadataGenerationRunsOrStr | None = None,
        type_: TypeVariantVipskwOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        target_identifier: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMetadataGenerationRunsOutput, ListMetadataGenerationRunsErrorBody]:
        """Lists all metadata generation runs. Metadata generation runs represent automated processes that leverage
        AI/ML capabilities to create or enhance asset metadata at scale. This feature helps organizations maintain
        comprehensive and consistent metadata across large numbers of assets without manual intervention. It can
        automatically generate business descriptions, tags, and other metadata elements, significantly reducing the time
        and effort required for metadata management while improving consistency and completeness. Prerequisites: Valid
        domain identifier. User must have access to metadata generation runs in the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where you want to list metadata generation runs.
            status: The status of the metadata generation runs.
            type_: The type of the metadata generation runs.
            next_token: When the number of metadata generation runs is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of metadata
                generation runs, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions.
            max_results: The maximum number of metadata generation runs to return in a single call to
                ListMetadataGenerationRuns. When the number of metadata generation runs to be listed is greater than the
                value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListMetadataGenerationRuns to list the next set of revisions.
            target_identifier: The target ID for which you want to list metadata generation runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/metadata-generation-runs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[StatusListMetadataGenerationRunsOrStr | None]("status", status),
                param[TypeVariantVipskwOrStr | None]("type", type_),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("targetIdentifier", target_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMetadataGenerationRunsOutput],
            error_mapper=list_metadata_generation_runs_error_mapper,
            request_options=request_options,
        )

    def start_metadata_generation_run(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsMetadataGenerationRunsRequest | V2DomainsMetadataGenerationRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMetadataGenerationRunOutput, StartMetadataGenerationRunErrorBody]:
        """Starts the metadata generation run. Prerequisites: Asset must be created and belong to the specified domain
        and project. Asset type must be supported for metadata generation (e.g., Amazon Web Services Glue table). Asset
        must have a structured schema with valid rows and columns. Valid values for --type: BUSINESS_DESCRIPTIONS,
        BUSINESS_NAMES, BUSINESS_GLOSSARY_ASSOCIATIONS. The user must have permission to run metadata generation in the
        domain/project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where you want to start a metadata generation run.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/metadata-generation-runs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsMetadataGenerationRunsRequest | V2DomainsMetadataGenerationRunsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartMetadataGenerationRunOutput],
            error_mapper=start_metadata_generation_run_error_mapper,
            request_options=request_options,
        )


class AsyncMetadataGenerationRunsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_metadata_generation_run(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        type_: TypeVariantVipskwOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMetadataGenerationRunOutput, GetMetadataGenerationRunErrorBody]:
        """Gets a metadata generation run in Amazon DataZone. Prerequisites: Valid domain and run identifier. The
        metadata generation run must exist. User must have read access to the metadata run.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain the metadata generation run of which you want to
                get.
            identifier: The identifier of the metadata generation run.
            type_: The type of the metadata generation run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/metadata-generation-runs/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[TypeVariantVipskwOrStr | None]("type", type_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMetadataGenerationRunOutput],
            error_mapper=get_metadata_generation_run_error_mapper,
            request_options=request_options,
        )

    async def list_metadata_generation_runs(
        self,
        domain_identifier: str,
        *,
        status: StatusListMetadataGenerationRunsOrStr | None = None,
        type_: TypeVariantVipskwOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        target_identifier: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMetadataGenerationRunsOutput, ListMetadataGenerationRunsErrorBody]:
        """Lists all metadata generation runs. Metadata generation runs represent automated processes that leverage
        AI/ML capabilities to create or enhance asset metadata at scale. This feature helps organizations maintain
        comprehensive and consistent metadata across large numbers of assets without manual intervention. It can
        automatically generate business descriptions, tags, and other metadata elements, significantly reducing the time
        and effort required for metadata management while improving consistency and completeness. Prerequisites: Valid
        domain identifier. User must have access to metadata generation runs in the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where you want to list metadata generation runs.
            status: The status of the metadata generation runs.
            type_: The type of the metadata generation runs.
            next_token: When the number of metadata generation runs is greater than the default value for the MaxResults
                parameter, or if you explicitly specify a value for MaxResults that is less than the number of metadata
                generation runs, the response includes a pagination token named NextToken. You can specify this
                NextToken value in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions.
            max_results: The maximum number of metadata generation runs to return in a single call to
                ListMetadataGenerationRuns. When the number of metadata generation runs to be listed is greater than the
                value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to
                ListMetadataGenerationRuns to list the next set of revisions.
            target_identifier: The target ID for which you want to list metadata generation runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/metadata-generation-runs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            query_params=[
                param[StatusListMetadataGenerationRunsOrStr | None]("status", status),
                param[TypeVariantVipskwOrStr | None]("type", type_),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("targetIdentifier", target_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMetadataGenerationRunsOutput],
            error_mapper=list_metadata_generation_runs_error_mapper,
            request_options=request_options,
        )

    async def start_metadata_generation_run(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsMetadataGenerationRunsRequest | V2DomainsMetadataGenerationRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMetadataGenerationRunOutput, StartMetadataGenerationRunErrorBody]:
        """Starts the metadata generation run. Prerequisites: Asset must be created and belong to the specified domain
        and project. Asset type must be supported for metadata generation (e.g., Amazon Web Services Glue table). Asset
        must have a structured schema with valid rows and columns. Valid values for --type: BUSINESS_DESCRIPTIONS,
        BUSINESS_NAMES, BUSINESS_GLOSSARY_ASSOCIATIONS. The user must have permission to run metadata generation in the
        domain/project.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain where you want to start a metadata generation run.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/metadata-generation-runs"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsMetadataGenerationRunsRequest | V2DomainsMetadataGenerationRunsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartMetadataGenerationRunOutput],
            error_mapper=start_metadata_generation_run_error_mapper,
            request_options=request_options,
        )
