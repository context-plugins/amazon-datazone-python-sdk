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
from ..errors.create_glossary_error import CreateGlossaryErrorBody, create_glossary_error_mapper
from ..errors.delete_glossary_error import DeleteGlossaryErrorBody, delete_glossary_error_mapper
from ..errors.get_glossary_error import GetGlossaryErrorBody, get_glossary_error_mapper
from ..errors.update_glossary_error import UpdateGlossaryErrorBody, update_glossary_error_mapper
from ..models.create_glossary_output import CreateGlossaryOutput
from ..models.get_glossary_output import GetGlossaryOutput
from ..models.update_glossary_output import UpdateGlossaryOutput
from ..models.v2_domains_glossaries_request import V2DomainsGlossariesRequest, V2DomainsGlossariesRequestDict
from ..models.v2_domains_glossaries_request_update_glossary import (
    V2DomainsGlossariesRequestUpdateGlossary,
    V2DomainsGlossariesRequestUpdateGlossaryDict,
)
from ..server.server import Server


class Glossaries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GlossariesWithRawResponse(client, server, auth)

    def create_glossary(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGlossariesRequest | V2DomainsGlossariesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGlossaryOutput:
        """Creates an Amazon DataZone business glossary. Specifies that this is a create glossary policy. A glossary
        serves as the central repository for business terminology and definitions within an organization. It helps
        establish and maintain a common language across different departments and teams, reducing miscommunication and
        ensuring consistent interpretation of business concepts. Glossaries can include hierarchical relationships
        between terms, cross-references, and links to actual data assets, making them invaluable for both business users
        and technical teams trying to understand and use data correctly. Prerequisites: Domain must exist and be in an
        active state. Owning project must exist and be accessible by the caller. The glossary name must be unique within
        the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary is created.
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
            self._with_raw_response.create_glossary(domain_identifier, body=body, request_options=request_options)
        )

    def delete_glossary(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a business glossary in Amazon DataZone. Prerequisites: The glossary must be in DISABLED state. The
        glossary must not have any glossary terms associated with it. The glossary must exist in the specified domain.
        The caller must have the datazone:DeleteGlossary permission in the domain and glossary. Glossary should not be
        linked to any active metadata forms.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the business glossary is deleted.
            identifier: The ID of the business glossary that is deleted.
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
            self._with_raw_response.delete_glossary(domain_identifier, identifier, request_options=request_options)
        )

    def get_glossary(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGlossaryOutput:
        """Gets a business glossary in Amazon DataZone. Prerequisites: The specified glossary ID must exist and be
        associated with the given domain. The caller must have the datazone:GetGlossary permission on the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary exists.
            identifier: The ID of the business glossary.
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
            self._with_raw_response.get_glossary(domain_identifier, identifier, request_options=request_options)
        )

    def update_glossary(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsGlossariesRequestUpdateGlossary | V2DomainsGlossariesRequestUpdateGlossaryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGlossaryOutput:
        """Updates the business glossary in Amazon DataZone. Prerequisites: The glossary must exist in the given domain.
        The caller must have the datazone:UpdateGlossary permission to update it. When updating the name, the new name
        must be unique within the domain. The glossary must not be deleted or in a terminal state.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a business glossary is to be
                updated.
            identifier: The identifier of the business glossary to be updated.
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
            self._with_raw_response.update_glossary(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GlossariesWithRawResponse:
        return self._with_raw_response


class AsyncGlossaries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGlossariesWithRawResponse(client, server, auth)

    async def create_glossary(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGlossariesRequest | V2DomainsGlossariesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGlossaryOutput:
        """Creates an Amazon DataZone business glossary. Specifies that this is a create glossary policy. A glossary
        serves as the central repository for business terminology and definitions within an organization. It helps
        establish and maintain a common language across different departments and teams, reducing miscommunication and
        ensuring consistent interpretation of business concepts. Glossaries can include hierarchical relationships
        between terms, cross-references, and links to actual data assets, making them invaluable for both business users
        and technical teams trying to understand and use data correctly. Prerequisites: Domain must exist and be in an
        active state. Owning project must exist and be accessible by the caller. The glossary name must be unique within
        the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary is created.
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
            await self._with_raw_response.create_glossary(domain_identifier, body=body, request_options=request_options)
        )

    async def delete_glossary(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a business glossary in Amazon DataZone. Prerequisites: The glossary must be in DISABLED state. The
        glossary must not have any glossary terms associated with it. The glossary must exist in the specified domain.
        The caller must have the datazone:DeleteGlossary permission in the domain and glossary. Glossary should not be
        linked to any active metadata forms.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the business glossary is deleted.
            identifier: The ID of the business glossary that is deleted.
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
            await self._with_raw_response.delete_glossary(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_glossary(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGlossaryOutput:
        """Gets a business glossary in Amazon DataZone. Prerequisites: The specified glossary ID must exist and be
        associated with the given domain. The caller must have the datazone:GetGlossary permission on the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary exists.
            identifier: The ID of the business glossary.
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
            await self._with_raw_response.get_glossary(domain_identifier, identifier, request_options=request_options)
        )

    async def update_glossary(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsGlossariesRequestUpdateGlossary | V2DomainsGlossariesRequestUpdateGlossaryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGlossaryOutput:
        """Updates the business glossary in Amazon DataZone. Prerequisites: The glossary must exist in the given domain.
        The caller must have the datazone:UpdateGlossary permission to update it. When updating the name, the new name
        must be unique within the domain. The glossary must not be deleted or in a terminal state.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a business glossary is to be
                updated.
            identifier: The identifier of the business glossary to be updated.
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
            await self._with_raw_response.update_glossary(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGlossariesWithRawResponse:
        return self._with_raw_response


class GlossariesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_glossary(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGlossariesRequest | V2DomainsGlossariesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGlossaryOutput, CreateGlossaryErrorBody]:
        """Creates an Amazon DataZone business glossary. Specifies that this is a create glossary policy. A glossary
        serves as the central repository for business terminology and definitions within an organization. It helps
        establish and maintain a common language across different departments and teams, reducing miscommunication and
        ensuring consistent interpretation of business concepts. Glossaries can include hierarchical relationships
        between terms, cross-references, and links to actual data assets, making them invaluable for both business users
        and technical teams trying to understand and use data correctly. Prerequisites: Domain must exist and be in an
        active state. Owning project must exist and be accessible by the caller. The glossary name must be unique within
        the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossaries"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsGlossariesRequest | V2DomainsGlossariesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGlossaryOutput],
            error_mapper=create_glossary_error_mapper,
            request_options=request_options,
        )

    def delete_glossary(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGlossaryErrorBody]:
        """Deletes a business glossary in Amazon DataZone. Prerequisites: The glossary must be in DISABLED state. The
        glossary must not have any glossary terms associated with it. The glossary must exist in the specified domain.
        The caller must have the datazone:DeleteGlossary permission in the domain and glossary. Glossary should not be
        linked to any active metadata forms.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the business glossary is deleted.
            identifier: The ID of the business glossary that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossaries/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_glossary_error_mapper,
            request_options=request_options,
        )

    def get_glossary(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGlossaryOutput, GetGlossaryErrorBody]:
        """Gets a business glossary in Amazon DataZone. Prerequisites: The specified glossary ID must exist and be
        associated with the given domain. The caller must have the datazone:GetGlossary permission on the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary exists.
            identifier: The ID of the business glossary.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossaries/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGlossaryOutput],
            error_mapper=get_glossary_error_mapper,
            request_options=request_options,
        )

    def update_glossary(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsGlossariesRequestUpdateGlossary | V2DomainsGlossariesRequestUpdateGlossaryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGlossaryOutput, UpdateGlossaryErrorBody]:
        """Updates the business glossary in Amazon DataZone. Prerequisites: The glossary must exist in the given domain.
        The caller must have the datazone:UpdateGlossary permission to update it. When updating the name, the new name
        must be unique within the domain. The glossary must not be deleted or in a terminal state.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a business glossary is to be
                updated.
            identifier: The identifier of the business glossary to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossaries/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsGlossariesRequestUpdateGlossary | V2DomainsGlossariesRequestUpdateGlossaryDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGlossaryOutput],
            error_mapper=update_glossary_error_mapper,
            request_options=request_options,
        )


class AsyncGlossariesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_glossary(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGlossariesRequest | V2DomainsGlossariesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGlossaryOutput, CreateGlossaryErrorBody]:
        """Creates an Amazon DataZone business glossary. Specifies that this is a create glossary policy. A glossary
        serves as the central repository for business terminology and definitions within an organization. It helps
        establish and maintain a common language across different departments and teams, reducing miscommunication and
        ensuring consistent interpretation of business concepts. Glossaries can include hierarchical relationships
        between terms, cross-references, and links to actual data assets, making them invaluable for both business users
        and technical teams trying to understand and use data correctly. Prerequisites: Domain must exist and be in an
        active state. Owning project must exist and be accessible by the caller. The glossary name must be unique within
        the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossaries"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsGlossariesRequest | V2DomainsGlossariesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGlossaryOutput],
            error_mapper=create_glossary_error_mapper,
            request_options=request_options,
        )

    async def delete_glossary(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGlossaryErrorBody]:
        """Deletes a business glossary in Amazon DataZone. Prerequisites: The glossary must be in DISABLED state. The
        glossary must not have any glossary terms associated with it. The glossary must exist in the specified domain.
        The caller must have the datazone:DeleteGlossary permission in the domain and glossary. Glossary should not be
        linked to any active metadata forms.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the business glossary is deleted.
            identifier: The ID of the business glossary that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossaries/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_glossary_error_mapper,
            request_options=request_options,
        )

    async def get_glossary(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGlossaryOutput, GetGlossaryErrorBody]:
        """Gets a business glossary in Amazon DataZone. Prerequisites: The specified glossary ID must exist and be
        associated with the given domain. The caller must have the datazone:GetGlossary permission on the domain.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary exists.
            identifier: The ID of the business glossary.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossaries/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGlossaryOutput],
            error_mapper=get_glossary_error_mapper,
            request_options=request_options,
        )

    async def update_glossary(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsGlossariesRequestUpdateGlossary | V2DomainsGlossariesRequestUpdateGlossaryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGlossaryOutput, UpdateGlossaryErrorBody]:
        """Updates the business glossary in Amazon DataZone. Prerequisites: The glossary must exist in the given domain.
        The caller must have the datazone:UpdateGlossary permission to update it. When updating the name, the new name
        must be unique within the domain. The glossary must not be deleted or in a terminal state.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a business glossary is to be
                updated.
            identifier: The identifier of the business glossary to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossaries/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2DomainsGlossariesRequestUpdateGlossary | V2DomainsGlossariesRequestUpdateGlossaryDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGlossaryOutput],
            error_mapper=update_glossary_error_mapper,
            request_options=request_options,
        )
