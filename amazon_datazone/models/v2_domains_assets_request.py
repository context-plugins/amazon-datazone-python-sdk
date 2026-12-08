from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .form_input import FormInput, FormInputDict
from .prediction_configuration import PredictionConfiguration, PredictionConfigurationDict


class V2DomainsAssetsRequest(SdkBaseModel):
    name: str
    """Asset name."""

    external_identifier: Optional[str] = Field(default=UNSET, alias="externalIdentifier")
    """The external identifier of the asset. If the value for the externalIdentifier parameter is specified, it must be
    a unique value."""

    type_identifier: str = Field(alias="typeIdentifier")
    """The unique identifier of this asset's type."""

    type_revision: Optional[str] = Field(default=UNSET, alias="typeRevision")
    """The revision of this asset's type."""

    description: Optional[str] = UNSET
    """Asset description."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """Glossary terms attached to the asset."""

    forms_input: Optional[list[FormInput]] = Field(default=UNSET, alias="formsInput")
    """Metadata forms attached to the asset."""

    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The unique identifier of the project that owns this asset."""

    prediction_configuration: Optional[PredictionConfiguration] = Field(default=UNSET, alias="predictionConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsAssetsRequestDict(TypedDict):
    name: str
    external_identifier: NotRequired[str]
    type_identifier: str
    type_revision: NotRequired[str]
    description: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    forms_input: NotRequired[list[FormInputDict]]
    owning_project_identifier: str
    prediction_configuration: NotRequired[PredictionConfigurationDict]
    client_token: NotRequired[str]
