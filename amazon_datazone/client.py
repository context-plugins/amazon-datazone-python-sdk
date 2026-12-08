from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account_pools import AccountPools
from .apis.actions import Actions
from .apis.asset_types import AssetTypes
from .apis.assets import Assets
from .apis.connections import Connections
from .apis.data_export_configuration import DataExportConfiguration
from .apis.data_products import DataProducts
from .apis.data_sources import DataSources
from .apis.designations import Designations
from .apis.domain_units import DomainUnits
from .apis.domains import Domains
from .apis.environment_blueprint_configurations import EnvironmentBlueprintConfigurations
from .apis.environment_blueprints import EnvironmentBlueprints
from .apis.environment_profiles import EnvironmentProfiles
from .apis.environments import Environments
from .apis.filters import Filters
from .apis.form_types import FormTypes
from .apis.glossaries import Glossaries
from .apis.glossary_terms import GlossaryTerms
from .apis.group_profiles import GroupProfiles
from .apis.lineage import Lineage
from .apis.listings import Listings
from .apis.metadata_generation_runs import MetadataGenerationRuns
from .apis.notebook_runs import NotebookRuns
from .apis.notebooks import Notebooks
from .apis.operations import Operations
from .apis.project_profiles import ProjectProfiles
from .apis.projects import Projects
from .apis.revisions import Revisions
from .apis.rules import Rules
from .apis.runs import Runs
from .apis.subscription_grants import SubscriptionGrants
from .apis.subscription_requests import SubscriptionRequests
from .apis.subscription_targets import SubscriptionTargets
from .apis.subscriptions import Subscriptions
from .apis.tags import Tags
from .apis.time_series_data_points import TimeSeriesDataPoints
from .apis.user_profiles import UserProfiles
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDatazoneClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonDatazoneClient(BaseAmazonDatazoneClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def account_pools(self) -> AccountPools:
        return AccountPools(self._raw_client, self._server, self._auth)

    @cached_property
    def actions(self) -> Actions:
        return Actions(self._raw_client, self._server, self._auth)

    @cached_property
    def asset_types(self) -> AssetTypes:
        return AssetTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def assets(self) -> Assets:
        return Assets(self._raw_client, self._server, self._auth)

    @cached_property
    def connections(self) -> Connections:
        return Connections(self._raw_client, self._server, self._auth)

    @cached_property
    def data_export_configuration(self) -> DataExportConfiguration:
        return DataExportConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def data_products(self) -> DataProducts:
        return DataProducts(self._raw_client, self._server, self._auth)

    @cached_property
    def data_sources(self) -> DataSources:
        return DataSources(self._raw_client, self._server, self._auth)

    @cached_property
    def designations(self) -> Designations:
        return Designations(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_units(self) -> DomainUnits:
        return DomainUnits(self._raw_client, self._server, self._auth)

    @cached_property
    def domains(self) -> Domains:
        return Domains(self._raw_client, self._server, self._auth)

    @cached_property
    def environment_blueprint_configurations(self) -> EnvironmentBlueprintConfigurations:
        return EnvironmentBlueprintConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def environment_blueprints(self) -> EnvironmentBlueprints:
        return EnvironmentBlueprints(self._raw_client, self._server, self._auth)

    @cached_property
    def environment_profiles(self) -> EnvironmentProfiles:
        return EnvironmentProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def environments(self) -> Environments:
        return Environments(self._raw_client, self._server, self._auth)

    @cached_property
    def filters(self) -> Filters:
        return Filters(self._raw_client, self._server, self._auth)

    @cached_property
    def form_types(self) -> FormTypes:
        return FormTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def glossaries(self) -> Glossaries:
        return Glossaries(self._raw_client, self._server, self._auth)

    @cached_property
    def glossary_terms(self) -> GlossaryTerms:
        return GlossaryTerms(self._raw_client, self._server, self._auth)

    @cached_property
    def group_profiles(self) -> GroupProfiles:
        return GroupProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def lineage(self) -> Lineage:
        return Lineage(self._raw_client, self._server, self._auth)

    @cached_property
    def listings(self) -> Listings:
        return Listings(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata_generation_runs(self) -> MetadataGenerationRuns:
        return MetadataGenerationRuns(self._raw_client, self._server, self._auth)

    @cached_property
    def notebook_runs(self) -> NotebookRuns:
        return NotebookRuns(self._raw_client, self._server, self._auth)

    @cached_property
    def notebooks(self) -> Notebooks:
        return Notebooks(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def project_profiles(self) -> ProjectProfiles:
        return ProjectProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def projects(self) -> Projects:
        return Projects(self._raw_client, self._server, self._auth)

    @cached_property
    def revisions(self) -> Revisions:
        return Revisions(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> Rules:
        return Rules(self._raw_client, self._server, self._auth)

    @cached_property
    def runs(self) -> Runs:
        return Runs(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_grants(self) -> SubscriptionGrants:
        return SubscriptionGrants(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_requests(self) -> SubscriptionRequests:
        return SubscriptionRequests(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_targets(self) -> SubscriptionTargets:
        return SubscriptionTargets(self._raw_client, self._server, self._auth)

    @cached_property
    def subscriptions(self) -> Subscriptions:
        return Subscriptions(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def time_series_data_points(self) -> TimeSeriesDataPoints:
        return TimeSeriesDataPoints(self._raw_client, self._server, self._auth)

    @cached_property
    def user_profiles(self) -> UserProfiles:
        return UserProfiles(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonDatazoneClient
