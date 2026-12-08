from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .form_entry_input import FormEntryInput, FormEntryInputDict


class V2DomainsAssetTypesRequest(SdkBaseModel):
    name: str
    """The name of the custom asset type."""

    description: Optional[str] = UNSET
    """The descripton of the custom asset type."""

    forms_input: dict[str, FormEntryInput] = Field(alias="formsInput")
    """The metadata forms that are to be attached to the custom asset type."""

    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The identifier of the Amazon DataZone project that is to own the custom asset type."""


class V2DomainsAssetTypesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    forms_input: dict[str, FormEntryInputDict]
    owning_project_identifier: str
