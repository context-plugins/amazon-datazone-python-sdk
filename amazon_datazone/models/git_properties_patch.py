from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GitPropertiesPatch(SdkBaseModel):
    code_connection_arn: Optional[str] = Field(default=UNSET, alias="codeConnectionArn")
    """The ARN of the CodeConnections connection used to connect to the Git repository."""

    default_branch: Optional[str] = Field(default=UNSET, alias="defaultBranch")
    """The default branch of the Git repository."""


class GitPropertiesPatchDict(TypedDict):
    code_connection_arn: NotRequired[str]
    default_branch: NotRequired[str]
