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
from ..errors.create_listing_change_set_error import (
    CreateListingChangeSetErrorBody,
    create_listing_change_set_error_mapper,
)
from ..errors.delete_listing_error import DeleteListingErrorBody, delete_listing_error_mapper
from ..errors.get_listing_error import GetListingErrorBody, get_listing_error_mapper
from ..errors.search_listings_error import SearchListingsErrorBody, search_listings_error_mapper
from ..models.create_listing_change_set_output import CreateListingChangeSetOutput
from ..models.get_listing_output import GetListingOutput
from ..models.search_listings_output import SearchListingsOutput
from ..models.v2_domains_listings_change_set_request import (
    V2DomainsListingsChangeSetRequest,
    V2DomainsListingsChangeSetRequestDict,
)
from ..models.v2_domains_listings_search_request import (
    V2DomainsListingsSearchRequest,
    V2DomainsListingsSearchRequestDict,
)
from ..server.server import Server


class Listings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListingsWithRawResponse(client, server, auth)

    def create_listing_change_set(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsListingsChangeSetRequest | V2DomainsListingsChangeSetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateListingChangeSetOutput:
        """Publishes a listing (a record of an asset at a given time) or removes a listing from the catalog.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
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
            self._with_raw_response.create_listing_change_set(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    def delete_listing(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a listing (a record of an asset at a given time).

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            identifier: The ID of the listing to be deleted.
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
            self._with_raw_response.delete_listing(domain_identifier, identifier, request_options=request_options)
        )

    def get_listing(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        listing_revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetListingOutput:
        """Gets a listing (a record of an asset at a given time). If you specify a listing version, only details that
        are specific to that version are returned.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            identifier: The ID of the listing.
            listing_revision: The revision of the listing.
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
            self._with_raw_response.get_listing(
                domain_identifier, identifier, listing_revision=listing_revision, request_options=request_options
            ),
        )

    def search_listings(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsListingsSearchRequest | V2DomainsListingsSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchListingsOutput:
        """Searches listings in Amazon DataZone. SearchListings is a powerful capability that enables users to discover
        and explore published assets and data products across their organization. It provides both basic and advanced
        search functionality, allowing users to find resources based on names, descriptions, metadata, and other
        attributes. SearchListings also supports filtering using various criteria such as creation date, owner, or
        status. This API is essential for making the wealth of data resources in an organization discoverable and
        usable, helping users find the right data for their needs quickly and efficiently. SearchListings returns
        results in a paginated format. When the result set is large, the response will include a nextToken, which can be
        used to retrieve the next page of results. The SearchListings API gives users flexibility in specifying what
        kind of search is run. To run a standard free-text search, the searchText parameter must be supplied. By
        default, all searchable fields are indexed for semantic search and will return semantic matches for
        SearchListings queries. To prevent semantic search indexing for a custom form attribute, see the CreateFormType
        API documentation.

        Args:
            domain_identifier: The identifier of the domain in which to search listings.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.search_listings(domain_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ListingsWithRawResponse:
        return self._with_raw_response


class AsyncListings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListingsWithRawResponse(client, server, auth)

    async def create_listing_change_set(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsListingsChangeSetRequest | V2DomainsListingsChangeSetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateListingChangeSetOutput:
        """Publishes a listing (a record of an asset at a given time) or removes a listing from the catalog.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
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
            await self._with_raw_response.create_listing_change_set(
                domain_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_listing(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a listing (a record of an asset at a given time).

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            identifier: The ID of the listing to be deleted.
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
            await self._with_raw_response.delete_listing(domain_identifier, identifier, request_options=request_options)
        )

    async def get_listing(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        listing_revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetListingOutput:
        """Gets a listing (a record of an asset at a given time). If you specify a listing version, only details that
        are specific to that version are returned.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            identifier: The ID of the listing.
            listing_revision: The revision of the listing.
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
            await self._with_raw_response.get_listing(
                domain_identifier, identifier, listing_revision=listing_revision, request_options=request_options
            ),
        )

    async def search_listings(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsListingsSearchRequest | V2DomainsListingsSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchListingsOutput:
        """Searches listings in Amazon DataZone. SearchListings is a powerful capability that enables users to discover
        and explore published assets and data products across their organization. It provides both basic and advanced
        search functionality, allowing users to find resources based on names, descriptions, metadata, and other
        attributes. SearchListings also supports filtering using various criteria such as creation date, owner, or
        status. This API is essential for making the wealth of data resources in an organization discoverable and
        usable, helping users find the right data for their needs quickly and efficiently. SearchListings returns
        results in a paginated format. When the result set is large, the response will include a nextToken, which can be
        used to retrieve the next page of results. The SearchListings API gives users flexibility in specifying what
        kind of search is run. To run a standard free-text search, the searchText parameter must be supplied. By
        default, all searchable fields are indexed for semantic search and will return semantic matches for
        SearchListings queries. To prevent semantic search indexing for a custom form attribute, see the CreateFormType
        API documentation.

        Args:
            domain_identifier: The identifier of the domain in which to search listings.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AccessDeniedException InternalServerException ThrottlingException;
                ThrottlingException ValidationException UnauthorizedException ``error`` is ``ValidationException |
                UnauthorizedException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.search_listings(domain_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListingsWithRawResponse:
        return self._with_raw_response


class ListingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_listing_change_set(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsListingsChangeSetRequest | V2DomainsListingsChangeSetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateListingChangeSetOutput, CreateListingChangeSetErrorBody]:
        """Publishes a listing (a record of an asset at a given time) or removes a listing from the catalog.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/listings/change-set"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsListingsChangeSetRequest | V2DomainsListingsChangeSetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateListingChangeSetOutput],
            error_mapper=create_listing_change_set_error_mapper,
            request_options=request_options,
        )

    def delete_listing(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteListingErrorBody]:
        """Deletes a listing (a record of an asset at a given time).

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            identifier: The ID of the listing to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/listings/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_listing_error_mapper,
            request_options=request_options,
        )

    def get_listing(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        listing_revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetListingOutput, GetListingErrorBody]:
        """Gets a listing (a record of an asset at a given time). If you specify a listing version, only details that
        are specific to that version are returned.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            identifier: The ID of the listing.
            listing_revision: The revision of the listing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/listings/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("listingRevision", listing_revision)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetListingOutput],
            error_mapper=get_listing_error_mapper,
            request_options=request_options,
        )

    def search_listings(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsListingsSearchRequest | V2DomainsListingsSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchListingsOutput, SearchListingsErrorBody]:
        """Searches listings in Amazon DataZone. SearchListings is a powerful capability that enables users to discover
        and explore published assets and data products across their organization. It provides both basic and advanced
        search functionality, allowing users to find resources based on names, descriptions, metadata, and other
        attributes. SearchListings also supports filtering using various criteria such as creation date, owner, or
        status. This API is essential for making the wealth of data resources in an organization discoverable and
        usable, helping users find the right data for their needs quickly and efficiently. SearchListings returns
        results in a paginated format. When the result set is large, the response will include a nextToken, which can be
        used to retrieve the next page of results. The SearchListings API gives users flexibility in specifying what
        kind of search is run. To run a standard free-text search, the searchText parameter must be supplied. By
        default, all searchable fields are indexed for semantic search and will return semantic matches for
        SearchListings queries. To prevent semantic search indexing for a custom form attribute, see the CreateFormType
        API documentation.

        Args:
            domain_identifier: The identifier of the domain in which to search listings.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/listings/search"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsListingsSearchRequest | V2DomainsListingsSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchListingsOutput],
            error_mapper=search_listings_error_mapper,
            request_options=request_options,
        )


class AsyncListingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_listing_change_set(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsListingsChangeSetRequest | V2DomainsListingsChangeSetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateListingChangeSetOutput, CreateListingChangeSetErrorBody]:
        """Publishes a listing (a record of an asset at a given time) or removes a listing from the catalog.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/listings/change-set"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsListingsChangeSetRequest | V2DomainsListingsChangeSetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateListingChangeSetOutput],
            error_mapper=create_listing_change_set_error_mapper,
            request_options=request_options,
        )

    async def delete_listing(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteListingErrorBody]:
        """Deletes a listing (a record of an asset at a given time).

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            identifier: The ID of the listing to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/listings/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_listing_error_mapper,
            request_options=request_options,
        )

    async def get_listing(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        listing_revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetListingOutput, GetListingErrorBody]:
        """Gets a listing (a record of an asset at a given time). If you specify a listing version, only details that
        are specific to that version are returned.

        Args:
            domain_identifier: The ID of the Amazon DataZone domain.
            identifier: The ID of the listing.
            listing_revision: The revision of the listing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/listings/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("listingRevision", listing_revision)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetListingOutput],
            error_mapper=get_listing_error_mapper,
            request_options=request_options,
        )

    async def search_listings(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsListingsSearchRequest | V2DomainsListingsSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchListingsOutput, SearchListingsErrorBody]:
        """Searches listings in Amazon DataZone. SearchListings is a powerful capability that enables users to discover
        and explore published assets and data products across their organization. It provides both basic and advanced
        search functionality, allowing users to find resources based on names, descriptions, metadata, and other
        attributes. SearchListings also supports filtering using various criteria such as creation date, owner, or
        status. This API is essential for making the wealth of data resources in an organization discoverable and
        usable, helping users find the right data for their needs quickly and efficiently. SearchListings returns
        results in a paginated format. When the result set is large, the response will include a nextToken, which can be
        used to retrieve the next page of results. The SearchListings API gives users flexibility in specifying what
        kind of search is run. To run a standard free-text search, the searchText parameter must be supplied. By
        default, all searchable fields are indexed for semantic search and will return semantic matches for
        SearchListings queries. To prevent semantic search indexing for a custom form attribute, see the CreateFormType
        API documentation.

        Args:
            domain_identifier: The identifier of the domain in which to search listings.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/listings/search"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsListingsSearchRequest | V2DomainsListingsSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchListingsOutput],
            error_mapper=search_listings_error_mapper,
            request_options=request_options,
        )
