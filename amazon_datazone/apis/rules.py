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
from ..errors.create_rule_error import CreateRuleErrorBody, create_rule_error_mapper
from ..errors.delete_rule_error import DeleteRuleErrorBody, delete_rule_error_mapper
from ..errors.get_rule_error import GetRuleErrorBody, get_rule_error_mapper
from ..errors.update_rule_error import UpdateRuleErrorBody, update_rule_error_mapper
from ..models.create_rule_output import CreateRuleOutput
from ..models.get_rule_output import GetRuleOutput
from ..models.update_rule_output import UpdateRuleOutput
from ..models.v2_domains_rules_request import V2DomainsRulesRequest, V2DomainsRulesRequestDict
from ..models.v2_domains_rules_request_update_rule import (
    V2DomainsRulesRequestUpdateRule,
    V2DomainsRulesRequestUpdateRuleDict,
)
from ..server.server import Server


class Rules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RulesWithRawResponse(client, server, auth)

    def create_rule(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsRulesRequest | V2DomainsRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRuleOutput:
        """Creates a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain where the rule is created.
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
            self._with_raw_response.create_rule(domain_identifier, body=body, request_options=request_options)
        )

    def delete_rule(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain that where the rule is to be deleted.
            identifier: The ID of the rule that is to be deleted.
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
            self._with_raw_response.delete_rule(domain_identifier, identifier, request_options=request_options)
        )

    def get_rule(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRuleOutput:
        """Gets the details of a rule in Amazon DataZone. A rule is a formal agreement that enforces specific
        requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating
        projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and
        uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify
        the required information for creating a subscription request or publishing a data asset to the catalog, ensuring
        alignment with organizational standards.

        Args:
            domain_identifier: The ID of the domain where the GetRule action is to be invoked.
            identifier: The ID of the rule.
            revision: The revision of the rule.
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
            self._with_raw_response.get_rule(
                domain_identifier, identifier, revision=revision, request_options=request_options
            ),
        )

    def update_rule(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsRulesRequestUpdateRule | V2DomainsRulesRequestUpdateRuleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRuleOutput:
        """Updates a rule. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain in which a rule is to be updated.
            identifier: The ID of the rule that is to be updated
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
            self._with_raw_response.update_rule(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RulesWithRawResponse:
        return self._with_raw_response


class AsyncRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRulesWithRawResponse(client, server, auth)

    async def create_rule(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsRulesRequest | V2DomainsRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRuleOutput:
        """Creates a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain where the rule is created.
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
            await self._with_raw_response.create_rule(domain_identifier, body=body, request_options=request_options)
        )

    async def delete_rule(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain that where the rule is to be deleted.
            identifier: The ID of the rule that is to be deleted.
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
            await self._with_raw_response.delete_rule(domain_identifier, identifier, request_options=request_options)
        )

    async def get_rule(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRuleOutput:
        """Gets the details of a rule in Amazon DataZone. A rule is a formal agreement that enforces specific
        requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating
        projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and
        uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify
        the required information for creating a subscription request or publishing a data asset to the catalog, ensuring
        alignment with organizational standards.

        Args:
            domain_identifier: The ID of the domain where the GetRule action is to be invoked.
            identifier: The ID of the rule.
            revision: The revision of the rule.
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
            await self._with_raw_response.get_rule(
                domain_identifier, identifier, revision=revision, request_options=request_options
            ),
        )

    async def update_rule(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsRulesRequestUpdateRule | V2DomainsRulesRequestUpdateRuleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRuleOutput:
        """Updates a rule. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain in which a rule is to be updated.
            identifier: The ID of the rule that is to be updated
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
            await self._with_raw_response.update_rule(
                domain_identifier, identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRulesWithRawResponse:
        return self._with_raw_response


class RulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rule(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsRulesRequest | V2DomainsRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRuleOutput, CreateRuleErrorBody]:
        """Creates a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain where the rule is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/rules"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRulesRequest | V2DomainsRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRuleOutput],
            error_mapper=create_rule_error_mapper,
            request_options=request_options,
        )

    def delete_rule(
        self, domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRuleErrorBody]:
        """Deletes a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain that where the rule is to be deleted.
            identifier: The ID of the rule that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/rules/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    def get_rule(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRuleOutput, GetRuleErrorBody]:
        """Gets the details of a rule in Amazon DataZone. A rule is a formal agreement that enforces specific
        requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating
        projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and
        uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify
        the required information for creating a subscription request or publishing a data asset to the catalog, ensuring
        alignment with organizational standards.

        Args:
            domain_identifier: The ID of the domain where the GetRule action is to be invoked.
            identifier: The ID of the rule.
            revision: The revision of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/rules/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRuleOutput],
            error_mapper=get_rule_error_mapper,
            request_options=request_options,
        )

    def update_rule(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsRulesRequestUpdateRule | V2DomainsRulesRequestUpdateRuleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRuleOutput, UpdateRuleErrorBody]:
        """Updates a rule. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain in which a rule is to be updated.
            identifier: The ID of the rule that is to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/rules/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRulesRequestUpdateRule | V2DomainsRulesRequestUpdateRuleDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRuleOutput],
            error_mapper=update_rule_error_mapper,
            request_options=request_options,
        )


class AsyncRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rule(
        self,
        domain_identifier: str,
        *,
        body: V2DomainsRulesRequest | V2DomainsRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRuleOutput, CreateRuleErrorBody]:
        """Creates a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain where the rule is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/rules"),
            path_params=[param[str]("domainIdentifier", domain_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRulesRequest | V2DomainsRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRuleOutput],
            error_mapper=create_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_rule(
        self, domain_identifier: str, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRuleErrorBody]:
        """Deletes a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain that where the rule is to be deleted.
            identifier: The ID of the rule that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/rules/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    async def get_rule(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        revision: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRuleOutput, GetRuleErrorBody]:
        """Gets the details of a rule in Amazon DataZone. A rule is a formal agreement that enforces specific
        requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating
        projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and
        uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify
        the required information for creating a subscription request or publishing a data asset to the catalog, ensuring
        alignment with organizational standards.

        Args:
            domain_identifier: The ID of the domain where the GetRule action is to be invoked.
            identifier: The ID of the rule.
            revision: The revision of the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/rules/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            query_params=[param[str | None]("revision", revision)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRuleOutput],
            error_mapper=get_rule_error_mapper,
            request_options=request_options,
        )

    async def update_rule(
        self,
        domain_identifier: str,
        identifier: str,
        *,
        body: V2DomainsRulesRequestUpdateRule | V2DomainsRulesRequestUpdateRuleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRuleOutput, UpdateRuleErrorBody]:
        """Updates a rule. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements across
        user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the
        Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance
        standards in data management processes. For instance, a metadata enforcement rule can specify the required
        information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment
        with organizational standards.

        Args:
            domain_identifier: The ID of the domain in which a rule is to be updated.
            identifier: The ID of the rule that is to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domains/{domainIdentifier}/rules/{identifier}"),
            path_params=[param[str]("domainIdentifier", domain_identifier), param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainsRulesRequestUpdateRule | V2DomainsRulesRequestUpdateRuleDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRuleOutput],
            error_mapper=update_rule_error_mapper,
            request_options=request_options,
        )
