from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamPropertiesInput(SdkBaseModel):
    glue_lineage_sync_enabled: Optional[bool] = Field(default=UNSET, alias="glueLineageSyncEnabled")
    """Specifies whether Amazon Web Services Glue lineage sync is enabled for a connection."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM role to associate with the connection as the project user role. To use this operation, you
    must have iam:PassRole permission for this role."""


class IamPropertiesInputDict(TypedDict):
    glue_lineage_sync_enabled: NotRequired[bool]
    role_arn: NotRequired[str]
