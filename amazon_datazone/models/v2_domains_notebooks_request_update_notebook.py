from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_v2_domains_notebooks_request import StatusV2DomainsNotebooksRequestOrStr
from .enums.type_v2_domains_notebooks_request import TypeV2DomainsNotebooksRequestOrStr
from .environment_config import EnvironmentConfig, EnvironmentConfigDict


class V2DomainsNotebooksRequestUpdateNotebook(SdkBaseModel):
    description: Optional[str] = UNSET
    """The updated description of the notebook."""

    status: Optional[StatusV2DomainsNotebooksRequestOrStr] = UNSET
    """The updated status of the notebook."""

    name: Optional[str] = UNSET
    """The updated name of the notebook."""

    cell_order: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="cellOrder")
    """The updated ordered list of cells in the notebook."""

    type_: Optional[TypeV2DomainsNotebooksRequestOrStr] = Field(default=UNSET, alias="type")
    """The updated type of the notebook."""

    metadata: Optional[dict[str, str]] = UNSET
    """The updated metadata for the notebook, specified as key-value pairs."""

    parameters: Optional[dict[str, str]] = UNSET
    """The updated sensitive parameters for the notebook, specified as key-value pairs."""

    environment_configuration: Optional[EnvironmentConfig] = Field(default=UNSET, alias="environmentConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsNotebooksRequestUpdateNotebookDict(TypedDict):
    description: NotRequired[str]
    status: NotRequired[StatusV2DomainsNotebooksRequestOrStr]
    name: NotRequired[str]
    cell_order: NotRequired[list[dict[str, Any]]]
    type_: NotRequired[TypeV2DomainsNotebooksRequestOrStr]
    metadata: NotRequired[dict[str, str]]
    parameters: NotRequired[dict[str, str]]
    environment_configuration: NotRequired[EnvironmentConfigDict]
    client_token: NotRequired[str]
