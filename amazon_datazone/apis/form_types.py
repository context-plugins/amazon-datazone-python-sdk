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
from ..errors.create_form_type_error import CreateFormTypeErrorBody, create_form_type_error_mapper
from ..errors.delete_form_type_error import DeleteFormTypeErrorBody, delete_form_type_error_mapper
from ..errors.get_form_type_error import GetFormTypeErrorBody, get_form_type_error_mapper
from ..models.create_form_type_output import CreateFormTypeOutput
from ..models.get_form_type_output import GetFormTypeOutput
from ..models.v2_domains_form_types_request import V2DomainsFormTypesRequest, V2DomainsFormTypesRequestDict
from ..server.server import Server


class FormTypes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FormTypesWithRawResponse(client, server, auth)

    def create_form_type(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsFormTypesRequest | V2DomainsFormTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFormTypeOutput:
        """Creates a metadata form type. Prerequisites: The domain must exist and be in an ENABLED state. The owning
        project must exist and be accessible. The name must be unique within the domain. For custom form types, to
        indicate that a field should be searchable, annotate it with @amazon.datazone#searchable. By default, searchable
        fields are indexed for semantic search, where related query terms will match the attribute value even if they
        are not stemmed or keyword matches. To indicate that a field should be indexed for lexical search (which
        disables semantic search but supports stemmed and partial matches), annotate it with
        @amazon.datazone#searchable(modes:["LEXICAL"]). To indicate that a field should be indexed for technical
        identifier search (for more information on technical identifier search, see:
        https://aws.amazon.com/blogs/big-data/streamline-data-discovery-with-precise-technical-identifier-search-in-amazon-sagemaker-unified-studio/),
        annotate it with @amazon.datazone#searchable(modes:["TECHNICAL"]). To denote that a field will store glossary
        term ids (which are filterable via the Search/SearchListings APIs), annotate it with
        @amazon.datazone#glossaryterm("${GLOSSARY_ID}"), where

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this metadata form type is created.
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
            self._with_raw_response.create_form_type(domain_identifier, body=body, request_options=request_options)
        )

    def delete_form_type(
        self, domain_identifier: str, form_type_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes and metadata form type in Amazon DataZone. Prerequisites: The form type must exist in the domain. The
        form type must not be in use by any asset types or assets. The domain must be valid and accessible. User must
        have delete permissions on the form type. Any dependencies (such as linked asset types) must be removed first.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the metadata form type is deleted.
            form_type_identifier: The ID of the metadata form type that is deleted.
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
            self._with_raw_response.delete_form_type(
                domain_identifier, form_type_identifier, request_options=request_options
            ),
        )

    def get_form_type(
        self,
        domain_identifier: str,
        form_type_identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFormTypeOutput:
        """Gets a metadata form type in Amazon DataZone. Form types define the structure and validation rules for
        collecting metadata about assets in Amazon DataZone. They act as templates that ensure consistent metadata
        capture across similar types of assets, while allowing for customization to meet specific organizational needs.
        Form types can include required fields, validation rules, and dependencies, helping maintain high-quality
        metadata that makes data assets more discoverable and usable. The form type with the specified identifier must
        exist in the given domain. The domain must be valid and active. User must have permission on the form type. The
        form type should not be deleted or in an invalid state. One use case for this API is to determine whether a form
        field is indexed for search. A searchable field will be annotated with @amazon.datazone#searchable. By default,
        searchable fields are indexed for semantic search, where related query terms will match the attribute value even
        if they are not stemmed or keyword matches. If a field is indexed technical identifier search, it will be
        annotated with @amazon.datazone#searchable(modes:["TECHNICAL"]). If a field is indexed for lexical search

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this metadata form type exists.
            form_type_identifier: The ID of the metadata form type.
            revision: The revision of this metadata form type.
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
            self._with_raw_response.get_form_type(
                domain_identifier, form_type_identifier, revision=revision, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> FormTypesWithRawResponse:
        return self._with_raw_response


class AsyncFormTypes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFormTypesWithRawResponse(client, server, auth)

    async def create_form_type(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsFormTypesRequest | V2DomainsFormTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFormTypeOutput:
        """Creates a metadata form type. Prerequisites: The domain must exist and be in an ENABLED state. The owning
        project must exist and be accessible. The name must be unique within the domain. For custom form types, to
        indicate that a field should be searchable, annotate it with @amazon.datazone#searchable. By default, searchable
        fields are indexed for semantic search, where related query terms will match the attribute value even if they
        are not stemmed or keyword matches. To indicate that a field should be indexed for lexical search (which
        disables semantic search but supports stemmed and partial matches), annotate it with
        @amazon.datazone#searchable(modes:["LEXICAL"]). To indicate that a field should be indexed for technical
        identifier search (for more information on technical identifier search, see:
        https://aws.amazon.com/blogs/big-data/streamline-data-discovery-with-precise-technical-identifier-search-in-amazon-sagemaker-unified-studio/),
        annotate it with @amazon.datazone#searchable(modes:["TECHNICAL"]). To denote that a field will store glossary
        term ids (which are filterable via the Search/SearchListings APIs), annotate it with
        @amazon.datazone#glossaryterm("${GLOSSARY_ID}"), where

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this metadata form type is created.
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
            await self._with_raw_response.create_form_type(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_form_type(
        self,
        domain_identifier: str,
        form_type_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes and metadata form type in Amazon DataZone. Prerequisites: The form type must exist in the domain. The
        form type must not be in use by any asset types or assets. The domain must be valid and accessible. User must
        have delete permissions on the form type. Any dependencies (such as linked asset types) must be removed first.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the metadata form type is deleted.
            form_type_identifier: The ID of the metadata form type that is deleted.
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
            await self._with_raw_response.delete_form_type(
                domain_identifier, form_type_identifier, request_options=request_options
            ),
        )

    async def get_form_type(
        self,
        domain_identifier: str,
        form_type_identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFormTypeOutput:
        """Gets a metadata form type in Amazon DataZone. Form types define the structure and validation rules for
        collecting metadata about assets in Amazon DataZone. They act as templates that ensure consistent metadata
        capture across similar types of assets, while allowing for customization to meet specific organizational needs.
        Form types can include required fields, validation rules, and dependencies, helping maintain high-quality
        metadata that makes data assets more discoverable and usable. The form type with the specified identifier must
        exist in the given domain. The domain must be valid and active. User must have permission on the form type. The
        form type should not be deleted or in an invalid state. One use case for this API is to determine whether a form
        field is indexed for search. A searchable field will be annotated with @amazon.datazone#searchable. By default,
        searchable fields are indexed for semantic search, where related query terms will match the attribute value even
        if they are not stemmed or keyword matches. If a field is indexed technical identifier search, it will be
        annotated with @amazon.datazone#searchable(modes:["TECHNICAL"]). If a field is indexed for lexical search

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this metadata form type exists.
            form_type_identifier: The ID of the metadata form type.
            revision: The revision of this metadata form type.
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
            await self._with_raw_response.get_form_type(
                domain_identifier, form_type_identifier, revision=revision, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFormTypesWithRawResponse:
        return self._with_raw_response


class FormTypesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_form_type(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsFormTypesRequest | V2DomainsFormTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFormTypeOutput, CreateFormTypeErrorBody]:
        """Creates a metadata form type. Prerequisites: The domain must exist and be in an ENABLED state. The owning
        project must exist and be accessible. The name must be unique within the domain. For custom form types, to
        indicate that a field should be searchable, annotate it with @amazon.datazone#searchable. By default, searchable
        fields are indexed for semantic search, where related query terms will match the attribute value even if they
        are not stemmed or keyword matches. To indicate that a field should be indexed for lexical search (which
        disables semantic search but supports stemmed and partial matches), annotate it with
        @amazon.datazone#searchable(modes:["LEXICAL"]). To indicate that a field should be indexed for technical
        identifier search (for more information on technical identifier search, see:
        https://aws.amazon.com/blogs/big-data/streamline-data-discovery-with-precise-technical-identifier-search-in-amazon-sagemaker-unified-studio/),
        annotate it with @amazon.datazone#searchable(modes:["TECHNICAL"]). To denote that a field will store glossary
        term ids (which are filterable via the Search/SearchListings APIs), annotate it with
        @amazon.datazone#glossaryterm("${GLOSSARY_ID}"), where

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this metadata form type is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/form-types"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsFormTypesRequest | V2DomainsFormTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFormTypeOutput],
            error_mapper=create_form_type_error_mapper,
            request_options=request_options,
        )

    def delete_form_type(
        self, domain_identifier: str, form_type_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFormTypeErrorBody]:
        """Deletes and metadata form type in Amazon DataZone. Prerequisites: The form type must exist in the domain. The
        form type must not be in use by any asset types or assets. The domain must be valid and accessible. User must
        have delete permissions on the form type. Any dependencies (such as linked asset types) must be removed first.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the metadata form type is deleted.
            form_type_identifier: The ID of the metadata form type that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/form-types/{formTypeIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("formTypeIdentifier", form_type_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_form_type_error_mapper,
            request_options=request_options,
        )

    def get_form_type(
        self,
        domain_identifier: str,
        form_type_identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFormTypeOutput, GetFormTypeErrorBody]:
        """Gets a metadata form type in Amazon DataZone. Form types define the structure and validation rules for
        collecting metadata about assets in Amazon DataZone. They act as templates that ensure consistent metadata
        capture across similar types of assets, while allowing for customization to meet specific organizational needs.
        Form types can include required fields, validation rules, and dependencies, helping maintain high-quality
        metadata that makes data assets more discoverable and usable. The form type with the specified identifier must
        exist in the given domain. The domain must be valid and active. User must have permission on the form type. The
        form type should not be deleted or in an invalid state. One use case for this API is to determine whether a form
        field is indexed for search. A searchable field will be annotated with @amazon.datazone#searchable. By default,
        searchable fields are indexed for semantic search, where related query terms will match the attribute value even
        if they are not stemmed or keyword matches. If a field is indexed technical identifier search, it will be
        annotated with @amazon.datazone#searchable(modes:["TECHNICAL"]). If a field is indexed for lexical search

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this metadata form type exists.
            form_type_identifier: The ID of the metadata form type.
            revision: The revision of this metadata form type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/form-types/{formTypeIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("formTypeIdentifier", form_type_identifier),
            ],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFormTypeOutput],
            error_mapper=get_form_type_error_mapper,
            request_options=request_options,
        )


class AsyncFormTypesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_form_type(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsFormTypesRequest | V2DomainsFormTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFormTypeOutput, CreateFormTypeErrorBody]:
        """Creates a metadata form type. Prerequisites: The domain must exist and be in an ENABLED state. The owning
        project must exist and be accessible. The name must be unique within the domain. For custom form types, to
        indicate that a field should be searchable, annotate it with @amazon.datazone#searchable. By default, searchable
        fields are indexed for semantic search, where related query terms will match the attribute value even if they
        are not stemmed or keyword matches. To indicate that a field should be indexed for lexical search (which
        disables semantic search but supports stemmed and partial matches), annotate it with
        @amazon.datazone#searchable(modes:["LEXICAL"]). To indicate that a field should be indexed for technical
        identifier search (for more information on technical identifier search, see:
        https://aws.amazon.com/blogs/big-data/streamline-data-discovery-with-precise-technical-identifier-search-in-amazon-sagemaker-unified-studio/),
        annotate it with @amazon.datazone#searchable(modes:["TECHNICAL"]). To denote that a field will store glossary
        term ids (which are filterable via the Search/SearchListings APIs), annotate it with
        @amazon.datazone#glossaryterm("${GLOSSARY_ID}"), where

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this metadata form type is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/form-types"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsFormTypesRequest | V2DomainsFormTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFormTypeOutput],
            error_mapper=create_form_type_error_mapper,
            request_options=request_options,
        )

    async def delete_form_type(
        self,
        domain_identifier: str,
        form_type_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteFormTypeErrorBody]:
        """Deletes and metadata form type in Amazon DataZone. Prerequisites: The form type must exist in the domain. The
        form type must not be in use by any asset types or assets. The domain must be valid and accessible. User must
        have delete permissions on the form type. Any dependencies (such as linked asset types) must be removed first.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the metadata form type is deleted.
            form_type_identifier: The ID of the metadata form type that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/form-types/{formTypeIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("formTypeIdentifier", form_type_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_form_type_error_mapper,
            request_options=request_options,
        )

    async def get_form_type(
        self,
        domain_identifier: str,
        form_type_identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFormTypeOutput, GetFormTypeErrorBody]:
        """Gets a metadata form type in Amazon DataZone. Form types define the structure and validation rules for
        collecting metadata about assets in Amazon DataZone. They act as templates that ensure consistent metadata
        capture across similar types of assets, while allowing for customization to meet specific organizational needs.
        Form types can include required fields, validation rules, and dependencies, helping maintain high-quality
        metadata that makes data assets more discoverable and usable. The form type with the specified identifier must
        exist in the given domain. The domain must be valid and active. User must have permission on the form type. The
        form type should not be deleted or in an invalid state. One use case for this API is to determine whether a form
        field is indexed for search. A searchable field will be annotated with @amazon.datazone#searchable. By default,
        searchable fields are indexed for semantic search, where related query terms will match the attribute value even
        if they are not stemmed or keyword matches. If a field is indexed technical identifier search, it will be
        annotated with @amazon.datazone#searchable(modes:["TECHNICAL"]). If a field is indexed for lexical search

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this metadata form type exists.
            form_type_identifier: The ID of the metadata form type.
            revision: The revision of this metadata form type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/form-types/{formTypeIdentifier}"),
            path_params=[
                param[str]("domainIdentifier", domain_identifier),
                param[str]("formTypeIdentifier", form_type_identifier),
            ],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFormTypeOutput],
            error_mapper=get_form_type_error_mapper,
            request_options=request_options,
        )
