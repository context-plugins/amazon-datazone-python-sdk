from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .form_input import FormInput, FormInputDict
from .prediction_configuration import PredictionConfiguration, PredictionConfigurationDict


class V2DomainsAssetsRevisionsRequest(SdkBaseModel):
    name: str
    """Te revised name of the asset."""

    type_revision: Optional[str] = Field(default=UNSET, alias="typeRevision")
    """The revision type of the asset."""

    description: Optional[str] = UNSET
    """The revised description of the asset."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms to be attached to the asset as part of asset revision."""

    forms_input: Optional[list[FormInput]] = Field(default=UNSET, alias="formsInput")
    """The metadata forms to be attached to the asset as part of asset revision."""

    prediction_configuration: Optional[PredictionConfiguration] = Field(default=UNSET, alias="predictionConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsAssetsRevisionsRequestDict(TypedDict):
    name: str
    type_revision: NotRequired[str]
    description: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    forms_input: NotRequired[list[FormInputDict]]
    prediction_configuration: NotRequired[PredictionConfigurationDict]
    client_token: NotRequired[str]
