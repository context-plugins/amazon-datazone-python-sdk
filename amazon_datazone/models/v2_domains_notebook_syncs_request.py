from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .git_metadata import GitMetadata, GitMetadataDict
from .source_location import SourceLocation, SourceLocationDict


class V2DomainsNotebookSyncsRequest(SdkBaseModel):
    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The identifier of the project that will own the synced notebook."""

    source_location: SourceLocation = Field(alias="sourceLocation")
    """Exactly one member is set."""

    git_metadata: Optional[GitMetadata] = Field(default=UNSET, alias="gitMetadata")
    notebook_id: Optional[str] = Field(default=UNSET, alias="notebookId")
    """The identifier of an existing notebook to sync. If not specified, a new notebook is created."""

    name: Optional[str] = UNSET
    """The name of the notebook. The name must be between 1 and 256 characters."""

    description: Optional[str] = UNSET
    """The description of the notebook."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsNotebookSyncsRequestDict(TypedDict):
    owning_project_identifier: str
    source_location: SourceLocationDict
    git_metadata: NotRequired[GitMetadataDict]
    notebook_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
