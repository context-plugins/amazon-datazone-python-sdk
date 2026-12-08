from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdditionalAttributes(SdkBaseModel):
    form_names: Optional[list[str]] = Field(default=UNSET, alias="formNames")
    """Names of forms on the query entity that can be requested in the response."""


class AdditionalAttributesDict(TypedDict):
    form_names: NotRequired[list[str]]
