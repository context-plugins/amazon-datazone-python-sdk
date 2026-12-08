from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.notify_on import NotifyOnOrStr


class NotificationConfig(SdkBaseModel):
    notify_on: list[NotifyOnOrStr] = Field(alias="notifyOn")
    """The notebook run states that trigger notifications. You can specify up to 7 states, and the ordering of the
    states is not significant."""


class NotificationConfigDict(TypedDict):
    notify_on: list[NotifyOnOrStr]
