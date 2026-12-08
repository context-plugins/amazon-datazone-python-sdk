from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GitMetadata(SdkBaseModel):
    connection_id: str = Field(alias="connectionId")
    """The identifier of the Git connection."""

    repository: str
    """The name of the Git repository."""

    branch: str
    """The name of the Git branch."""

    commit_hash: str = Field(alias="commitHash")
    """The commit hash in the Git repository."""

    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    """The name of the file in the Git repository."""

    committed_at: Optional[str] = Field(default=UNSET, alias="committedAt")
    """The timestamp of when the commit was made."""

    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """The commit message associated with the Git commit."""


class GitMetadataDict(TypedDict):
    connection_id: str
    repository: str
    branch: str
    commit_hash: str
    file_name: NotRequired[str]
    committed_at: NotRequired[str]
    commit_message: NotRequired[str]
