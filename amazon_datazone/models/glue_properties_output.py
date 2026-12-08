from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class GluePropertiesOutput(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    """The status of a connection."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message generated if the action is not completed successfully."""


class GluePropertiesOutputDict(TypedDict):
    status: NotRequired[StatusOrStr]
    error_message: NotRequired[str]
