from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_v2_domains_notebook_imports_request import TypeV2DomainsNotebookImportsRequestOrStr
from .source_location import SourceLocation, SourceLocationDict


class V2DomainsNotebookImportsRequest(SdkBaseModel):
    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The identifier of the project that will own the imported notebook."""

    source_location: SourceLocation = Field(alias="sourceLocation")
    """Exactly one member is set."""

    name: str
    """The name of the imported notebook. The name must be between 1 and 256 characters."""

    description: Optional[str] = UNSET
    """The description of the imported notebook."""

    type_: Optional[TypeV2DomainsNotebookImportsRequestOrStr] = Field(default=UNSET, alias="type")
    """The type of the notebook to import. If not specified, defaults to DATA."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsNotebookImportsRequestDict(TypedDict):
    owning_project_identifier: str
    source_location: SourceLocationDict
    name: str
    description: NotRequired[str]
    type_: NotRequired[TypeV2DomainsNotebookImportsRequestOrStr]
    client_token: NotRequired[str]
