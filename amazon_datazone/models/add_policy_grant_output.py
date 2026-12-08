from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddPolicyGrantOutput(SdkBaseModel):
    grant_id: Optional[str] = Field(default=UNSET, alias="grantId")
    """The ID of the policy grant that was added to a specified entity."""


class AddPolicyGrantOutputDict(TypedDict):
    grant_id: NotRequired[str]
