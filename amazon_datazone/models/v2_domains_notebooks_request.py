from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_data_zone_notebooks_api import TypeAmazonDataZoneNotebooksApiOrStr


class V2DomainsNotebooksRequest(SdkBaseModel):
    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The identifier of the project that owns the notebook."""

    name: str
    """The name of the notebook. The name must be between 1 and 256 characters."""

    description: Optional[str] = UNSET
    """The description of the notebook."""

    type_: Optional[TypeAmazonDataZoneNotebooksApiOrStr] = Field(default=UNSET, alias="type")
    """The type of the notebook."""

    metadata: Optional[dict[str, str]] = UNSET
    """The metadata for the notebook, specified as key-value pairs. You can specify up to 50 entries, with keys up to
    128 characters and values up to 1024 characters."""

    parameters: Optional[dict[str, str]] = UNSET
    """The sensitive parameters for the notebook, specified as key-value pairs. You can specify up to 50 entries, with
    keys up to 128 characters and values up to 1024 characters."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsNotebooksRequestDict(TypedDict):
    owning_project_identifier: str
    name: str
    description: NotRequired[str]
    type_: NotRequired[TypeAmazonDataZoneNotebooksApiOrStr]
    metadata: NotRequired[dict[str, str]]
    parameters: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
