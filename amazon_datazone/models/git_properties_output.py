from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_git_properties_output import StatusGitPropertiesOutputOrStr


class GitPropertiesOutput(SdkBaseModel):
    code_connection_arn: str = Field(alias="codeConnectionArn")
    """The ARN of the CodeConnections connection used to connect to the Git repository."""

    repository_id: str = Field(alias="repositoryId")
    """The ID of the Git repository. This is the owner and repository name, for example, owner/repo-name."""

    default_branch: str = Field(alias="defaultBranch")
    """The default branch of the Git repository."""

    status: Optional[StatusGitPropertiesOutputOrStr] = UNSET
    """The status of the Git connection."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message that describes why the Git connection failed. This member is populated when the connection
    status is CREATE_FAILED or UPDATE_FAILED."""


class GitPropertiesOutputDict(TypedDict):
    code_connection_arn: str
    repository_id: str
    default_branch: str
    status: NotRequired[StatusGitPropertiesOutputOrStr]
    error_message: NotRequired[str]
