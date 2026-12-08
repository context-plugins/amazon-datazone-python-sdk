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
from ..errors.create_glossary_term_error import CreateGlossaryTermErrorBody, create_glossary_term_error_mapper
from ..errors.delete_glossary_term_error import DeleteGlossaryTermErrorBody, delete_glossary_term_error_mapper
from ..errors.get_glossary_term_error import GetGlossaryTermErrorBody, get_glossary_term_error_mapper
from ..errors.update_glossary_term_error import UpdateGlossaryTermErrorBody, update_glossary_term_error_mapper
from ..models.create_glossary_term_output import CreateGlossaryTermOutput
from ..models.get_glossary_term_output import GetGlossaryTermOutput
from ..models.update_glossary_term_output import UpdateGlossaryTermOutput
from ..models.v2_domains_glossary_terms_request import V2DomainsGlossaryTermsRequest, V2DomainsGlossaryTermsRequestDict
from ..models.v2_domains_glossary_terms_request_update_glossary_term import (
    V2DomainsGlossaryTermsRequestUpdateGlossaryTerm,
    V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict,
)
from ..server.server import Server


class GlossaryTerms:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GlossaryTermsWithRawResponse(client, server, auth)

    def create_glossary_term(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGlossaryTermsRequest | V2DomainsGlossaryTermsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGlossaryTermOutput:
        """Creates a business glossary term. A glossary term represents an individual entry within the Amazon DataZone
        glossary, serving as a standardized definition for a specific business concept or data element. Each term can
        include rich metadata such as detailed definitions, synonyms, related terms, and usage examples. Glossary terms
        can be linked directly to data assets, providing business context to technical data elements. This linking
        capability helps users understand the business meaning of data fields and ensures consistent interpretation
        across different systems and teams. Terms can also have relationships with other terms, creating a semantic
        network that reflects the complexity of business concepts. Prerequisites: Domain must exist. Glossary must
        exist. The term name must be unique within the glossary. Ensure term does not conflict with existing terms in
        hierarchy.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary term is created.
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
            self._with_raw_response.create_glossary_term(domain_identifier, body=body, request_options=request_options)
        )

    def delete_glossary_term(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist and be active.
        The term must not be linked to other assets or child terms. Caller must have delete permissions in the
        domain/glossary. Ensure all associations (such as to assets or parent terms) are removed before deletion.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the business glossary term is deleted.
            identifier: The ID of the business glossary term that is deleted.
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
            self._with_raw_response.delete_glossary_term(domain_identifier, identifier, request_options=request_options)
        )

    def get_glossary_term(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGlossaryTermOutput:
        """Gets a business glossary term in Amazon DataZone. Prerequisites: Glossary term with identifier must exist in
        the domain. User must have permission on the glossary term. Domain must be accessible and active.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary term exists.
            identifier: The ID of the business glossary term.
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
            self._with_raw_response.get_glossary_term(domain_identifier, identifier, request_options=request_options)
        )

    def update_glossary_term(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsGlossaryTermsRequestUpdateGlossaryTerm | V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGlossaryTermOutput:
        """Updates a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist in the specified
        domain. New name must not conflict with existing terms in the same glossary. User must have permissions on the
        term. The term must not be in DELETED status.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a business glossary term is to be
                updated.
            identifier: The identifier of the business glossary term that is to be updated.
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
            self._with_raw_response.update_glossary_term(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GlossaryTermsWithRawResponse:
        return self._with_raw_response


class AsyncGlossaryTerms:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGlossaryTermsWithRawResponse(client, server, auth)

    async def create_glossary_term(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGlossaryTermsRequest | V2DomainsGlossaryTermsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGlossaryTermOutput:
        """Creates a business glossary term. A glossary term represents an individual entry within the Amazon DataZone
        glossary, serving as a standardized definition for a specific business concept or data element. Each term can
        include rich metadata such as detailed definitions, synonyms, related terms, and usage examples. Glossary terms
        can be linked directly to data assets, providing business context to technical data elements. This linking
        capability helps users understand the business meaning of data fields and ensures consistent interpretation
        across different systems and teams. Terms can also have relationships with other terms, creating a semantic
        network that reflects the complexity of business concepts. Prerequisites: Domain must exist. Glossary must
        exist. The term name must be unique within the glossary. Ensure term does not conflict with existing terms in
        hierarchy.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary term is created.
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
            await self._with_raw_response.create_glossary_term(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_glossary_term(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist and be active.
        The term must not be linked to other assets or child terms. Caller must have delete permissions in the
        domain/glossary. Ensure all associations (such as to assets or parent terms) are removed before deletion.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the business glossary term is deleted.
            identifier: The ID of the business glossary term that is deleted.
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
            await self._with_raw_response.delete_glossary_term(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def get_glossary_term(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGlossaryTermOutput:
        """Gets a business glossary term in Amazon DataZone. Prerequisites: Glossary term with identifier must exist in
        the domain. User must have permission on the glossary term. Domain must be accessible and active.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary term exists.
            identifier: The ID of the business glossary term.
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
            await self._with_raw_response.get_glossary_term(
                domain_identifier, identifier, request_options=request_options
            ),
        )

    async def update_glossary_term(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsGlossaryTermsRequestUpdateGlossaryTerm | V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGlossaryTermOutput:
        """Updates a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist in the specified
        domain. New name must not conflict with existing terms in the same glossary. User must have permissions on the
        term. The term must not be in DELETED status.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a business glossary term is to be
                updated.
            identifier: The identifier of the business glossary term that is to be updated.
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
            await self._with_raw_response.update_glossary_term(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGlossaryTermsWithRawResponse:
        return self._with_raw_response


class GlossaryTermsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_glossary_term(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGlossaryTermsRequest | V2DomainsGlossaryTermsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGlossaryTermOutput, CreateGlossaryTermErrorBody]:
        """Creates a business glossary term. A glossary term represents an individual entry within the Amazon DataZone
        glossary, serving as a standardized definition for a specific business concept or data element. Each term can
        include rich metadata such as detailed definitions, synonyms, related terms, and usage examples. Glossary terms
        can be linked directly to data assets, providing business context to technical data elements. This linking
        capability helps users understand the business meaning of data fields and ensures consistent interpretation
        across different systems and teams. Terms can also have relationships with other terms, creating a semantic
        network that reflects the complexity of business concepts. Prerequisites: Domain must exist. Glossary must
        exist. The term name must be unique within the glossary. Ensure term does not conflict with existing terms in
        hierarchy.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary term is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossary-terms"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsGlossaryTermsRequest | V2DomainsGlossaryTermsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGlossaryTermOutput],
            error_mapper=create_glossary_term_error_mapper,
            request_options=request_options,
        )

    def delete_glossary_term(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGlossaryTermErrorBody]:
        """Deletes a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist and be active.
        The term must not be linked to other assets or child terms. Caller must have delete permissions in the
        domain/glossary. Ensure all associations (such as to assets or parent terms) are removed before deletion.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the business glossary term is deleted.
            identifier: The ID of the business glossary term that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossary-terms/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_glossary_term_error_mapper,
            request_options=request_options,
        )

    def get_glossary_term(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGlossaryTermOutput, GetGlossaryTermErrorBody]:
        """Gets a business glossary term in Amazon DataZone. Prerequisites: Glossary term with identifier must exist in
        the domain. User must have permission on the glossary term. Domain must be accessible and active.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary term exists.
            identifier: The ID of the business glossary term.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossary-terms/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGlossaryTermOutput],
            error_mapper=get_glossary_term_error_mapper,
            request_options=request_options,
        )

    def update_glossary_term(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsGlossaryTermsRequestUpdateGlossaryTerm | V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGlossaryTermOutput, UpdateGlossaryTermErrorBody]:
        """Updates a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist in the specified
        domain. New name must not conflict with existing terms in the same glossary. User must have permissions on the
        term. The term must not be in DELETED status.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a business glossary term is to be
                updated.
            identifier: The identifier of the business glossary term that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossary-terms/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsGlossaryTermsRequestUpdateGlossaryTerm
                    | V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGlossaryTermOutput],
            error_mapper=update_glossary_term_error_mapper,
            request_options=request_options,
        )


class AsyncGlossaryTermsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_glossary_term(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsGlossaryTermsRequest | V2DomainsGlossaryTermsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGlossaryTermOutput, CreateGlossaryTermErrorBody]:
        """Creates a business glossary term. A glossary term represents an individual entry within the Amazon DataZone
        glossary, serving as a standardized definition for a specific business concept or data element. Each term can
        include rich metadata such as detailed definitions, synonyms, related terms, and usage examples. Glossary terms
        can be linked directly to data assets, providing business context to technical data elements. This linking
        capability helps users understand the business meaning of data fields and ensures consistent interpretation
        across different systems and teams. Terms can also have relationships with other terms, creating a semantic
        network that reflects the complexity of business concepts. Prerequisites: Domain must exist. Glossary must
        exist. The term name must be unique within the glossary. Ensure term does not conflict with existing terms in
        hierarchy.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary term is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossary-terms"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsGlossaryTermsRequest | V2DomainsGlossaryTermsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGlossaryTermOutput],
            error_mapper=create_glossary_term_error_mapper,
            request_options=request_options,
        )

    async def delete_glossary_term(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGlossaryTermErrorBody]:
        """Deletes a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist and be active.
        The term must not be linked to other assets or child terms. Caller must have delete permissions in the
        domain/glossary. Ensure all associations (such as to assets or parent terms) are removed before deletion.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which the business glossary term is deleted.
            identifier: The ID of the business glossary term that is deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossary-terms/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_glossary_term_error_mapper,
            request_options=request_options,
        )

    async def get_glossary_term(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGlossaryTermOutput, GetGlossaryTermErrorBody]:
        """Gets a business glossary term in Amazon DataZone. Prerequisites: Glossary term with identifier must exist in
        the domain. User must have permission on the glossary term. Domain must be accessible and active.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain in which this business glossary term exists.
            identifier: The ID of the business glossary term.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossary-terms/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGlossaryTermOutput],
            error_mapper=get_glossary_term_error_mapper,
            request_options=request_options,
        )

    async def update_glossary_term(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: (
            V2DomainsGlossaryTermsRequestUpdateGlossaryTerm | V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGlossaryTermOutput, UpdateGlossaryTermErrorBody]:
        """Updates a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist in the specified
        domain. New name must not conflict with existing terms in the same glossary. User must have permissions on the
        term. The term must not be in DELETED status.

        Args:
            domain_identifier: The identifier of the Amazon DataZone domain in which a business glossary term is to be
                updated.
            identifier: The identifier of the business glossary term that is to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/glossary-terms/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainsGlossaryTermsRequestUpdateGlossaryTerm
                    | V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGlossaryTermOutput],
            error_mapper=update_glossary_term_error_mapper,
            request_options=request_options,
        )
