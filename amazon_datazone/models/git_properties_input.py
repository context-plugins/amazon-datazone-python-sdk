from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GitPropertiesInput(SdkBaseModel):
    code_connection_arn: str = Field(alias="codeConnectionArn")
    """The ARN of the CodeConnections connection used to connect to the Git repository."""

    repository_id: str = Field(alias="repositoryId")
    """The ID of the Git repository. This is the owner and repository name, for example, owner/repo-name."""

    default_branch: str = Field(alias="defaultBranch")
    """The default branch of the Git repository."""


class GitPropertiesInputDict(TypedDict):
    code_connection_arn: str
    repository_id: str
    default_branch: str
