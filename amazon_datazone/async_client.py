from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account_pools import AsyncAccountPools
from .apis.actions import AsyncActions
from .apis.asset_types import AsyncAssetTypes
from .apis.assets import AsyncAssets
from .apis.connections import AsyncConnections
from .apis.data_export_configuration import AsyncDataExportConfiguration
from .apis.data_products import AsyncDataProducts
from .apis.data_sources import AsyncDataSources
from .apis.designations import AsyncDesignations
from .apis.domain_units import AsyncDomainUnits
from .apis.domains import AsyncDomains
from .apis.environment_blueprint_configurations import AsyncEnvironmentBlueprintConfigurations
from .apis.environment_blueprints import AsyncEnvironmentBlueprints
from .apis.environment_profiles import AsyncEnvironmentProfiles
from .apis.environments import AsyncEnvironments
from .apis.filters import AsyncFilters
from .apis.form_types import AsyncFormTypes
from .apis.glossaries import AsyncGlossaries
from .apis.glossary_terms import AsyncGlossaryTerms
from .apis.group_profiles import AsyncGroupProfiles
from .apis.lineage import AsyncLineage
from .apis.listings import AsyncListings
from .apis.metadata_generation_runs import AsyncMetadataGenerationRuns
from .apis.notebook_runs import AsyncNotebookRuns
from .apis.notebooks import AsyncNotebooks
from .apis.operations import AsyncOperations
from .apis.project_profiles import AsyncProjectProfiles
from .apis.projects import AsyncProjects
from .apis.revisions import AsyncRevisions
from .apis.rules import AsyncRules
from .apis.runs import AsyncRuns
from .apis.subscription_grants import AsyncSubscriptionGrants
from .apis.subscription_requests import AsyncSubscriptionRequests
from .apis.subscription_targets import AsyncSubscriptionTargets
from .apis.subscriptions import AsyncSubscriptions
from .apis.tags import AsyncTags
from .apis.time_series_data_points import AsyncTimeSeriesDataPoints
from .apis.user_profiles import AsyncUserProfiles
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDatazoneClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonDatazoneClient(BaseAmazonDatazoneClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonDatazoneClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_DATAZONE_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def account_pools(self) -> AsyncAccountPools:
        return AsyncAccountPools(self._raw_client, self._server, self._auth)

    @cached_property
    def actions(self) -> AsyncActions:
        return AsyncActions(self._raw_client, self._server, self._auth)

    @cached_property
    def asset_types(self) -> AsyncAssetTypes:
        return AsyncAssetTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def assets(self) -> AsyncAssets:
        return AsyncAssets(self._raw_client, self._server, self._auth)

    @cached_property
    def connections(self) -> AsyncConnections:
        return AsyncConnections(self._raw_client, self._server, self._auth)

    @cached_property
    def data_export_configuration(self) -> AsyncDataExportConfiguration:
        return AsyncDataExportConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def data_products(self) -> AsyncDataProducts:
        return AsyncDataProducts(self._raw_client, self._server, self._auth)

    @cached_property
    def data_sources(self) -> AsyncDataSources:
        return AsyncDataSources(self._raw_client, self._server, self._auth)

    @cached_property
    def designations(self) -> AsyncDesignations:
        return AsyncDesignations(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_units(self) -> AsyncDomainUnits:
        return AsyncDomainUnits(self._raw_client, self._server, self._auth)

    @cached_property
    def domains(self) -> AsyncDomains:
        return AsyncDomains(self._raw_client, self._server, self._auth)

    @cached_property
    def environment_blueprint_configurations(self) -> AsyncEnvironmentBlueprintConfigurations:
        return AsyncEnvironmentBlueprintConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def environment_blueprints(self) -> AsyncEnvironmentBlueprints:
        return AsyncEnvironmentBlueprints(self._raw_client, self._server, self._auth)

    @cached_property
    def environment_profiles(self) -> AsyncEnvironmentProfiles:
        return AsyncEnvironmentProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def environments(self) -> AsyncEnvironments:
        return AsyncEnvironments(self._raw_client, self._server, self._auth)

    @cached_property
    def filters(self) -> AsyncFilters:
        return AsyncFilters(self._raw_client, self._server, self._auth)

    @cached_property
    def form_types(self) -> AsyncFormTypes:
        return AsyncFormTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def glossaries(self) -> AsyncGlossaries:
        return AsyncGlossaries(self._raw_client, self._server, self._auth)

    @cached_property
    def glossary_terms(self) -> AsyncGlossaryTerms:
        return AsyncGlossaryTerms(self._raw_client, self._server, self._auth)

    @cached_property
    def group_profiles(self) -> AsyncGroupProfiles:
        return AsyncGroupProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def lineage(self) -> AsyncLineage:
        return AsyncLineage(self._raw_client, self._server, self._auth)

    @cached_property
    def listings(self) -> AsyncListings:
        return AsyncListings(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata_generation_runs(self) -> AsyncMetadataGenerationRuns:
        return AsyncMetadataGenerationRuns(self._raw_client, self._server, self._auth)

    @cached_property
    def notebook_runs(self) -> AsyncNotebookRuns:
        return AsyncNotebookRuns(self._raw_client, self._server, self._auth)

    @cached_property
    def notebooks(self) -> AsyncNotebooks:
        return AsyncNotebooks(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def project_profiles(self) -> AsyncProjectProfiles:
        return AsyncProjectProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def projects(self) -> AsyncProjects:
        return AsyncProjects(self._raw_client, self._server, self._auth)

    @cached_property
    def revisions(self) -> AsyncRevisions:
        return AsyncRevisions(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> AsyncRules:
        return AsyncRules(self._raw_client, self._server, self._auth)

    @cached_property
    def runs(self) -> AsyncRuns:
        return AsyncRuns(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_grants(self) -> AsyncSubscriptionGrants:
        return AsyncSubscriptionGrants(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_requests(self) -> AsyncSubscriptionRequests:
        return AsyncSubscriptionRequests(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_targets(self) -> AsyncSubscriptionTargets:
        return AsyncSubscriptionTargets(self._raw_client, self._server, self._auth)

    @cached_property
    def subscriptions(self) -> AsyncSubscriptions:
        return AsyncSubscriptions(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def time_series_data_points(self) -> AsyncTimeSeriesDataPoints:
        return AsyncTimeSeriesDataPoints(self._raw_client, self._server, self._auth)

    @cached_property
    def user_profiles(self) -> AsyncUserProfiles:
        return AsyncUserProfiles(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonDatazoneClient
