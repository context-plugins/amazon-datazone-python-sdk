from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubscriptionTargetForm(SdkBaseModel):
    form_name: str = Field(alias="formName")
    """The form name included in the subscription target configuration."""

    content: str
    """The content of the subscription target configuration."""


class SubscriptionTargetFormDict(TypedDict):
    form_name: str
    content: str
