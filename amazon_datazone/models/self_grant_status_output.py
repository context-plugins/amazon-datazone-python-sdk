from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .glue_self_grant_status_output import GlueSelfGrantStatusOutput, GlueSelfGrantStatusOutputDict
from .redshift_self_grant_status_output import RedshiftSelfGrantStatusOutput, RedshiftSelfGrantStatusOutputDict


class SelfGrantStatusOutput(SdkBaseModel):
    """Exactly one member is set."""

    glue_self_grant_status: Optional[GlueSelfGrantStatusOutput] = Field(default=UNSET, alias="glueSelfGrantStatus")
    redshift_self_grant_status: Optional[RedshiftSelfGrantStatusOutput] = Field(
        default=UNSET, alias="redshiftSelfGrantStatus"
    )


class SelfGrantStatusOutputDict(TypedDict):
    glue_self_grant_status: NotRequired[GlueSelfGrantStatusOutputDict]
    redshift_self_grant_status: NotRequired[RedshiftSelfGrantStatusOutputDict]
