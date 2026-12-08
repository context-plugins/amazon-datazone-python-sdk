from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentityMapping(SdkBaseModel):
    username_attribute: str = Field(alias="usernameAttribute")
    """The username attribute used for the identity mapping."""

    prefix: Optional[str] = UNSET
    """The prefix used for the identity mapping."""


class IdentityMappingDict(TypedDict):
    username_attribute: str
    prefix: NotRequired[str]
