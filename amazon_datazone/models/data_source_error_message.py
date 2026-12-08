from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_type import ErrorTypeOrStr


class DataSourceErrorMessage(SdkBaseModel):
    error_type: ErrorTypeOrStr = Field(alias="errorType")
    """The type of the error message that is returned if the operation cannot be successfully completed."""

    error_detail: Optional[str] = Field(default=UNSET, alias="errorDetail")
    """The details of the error message that is returned if the operation cannot be successfully completed."""


class DataSourceErrorMessageDict(TypedDict):
    error_type: ErrorTypeOrStr
    error_detail: NotRequired[str]
