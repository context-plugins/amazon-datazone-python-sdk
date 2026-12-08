from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeoutConfig(SdkBaseModel):
    run_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="runTimeoutInMinutes")
    """The timeout for the notebook run, in minutes. The minimum value is 60 minutes (1 hour), the maximum value is 1440
    minutes (24 hours), and the default value is 720 minutes (12 hours)."""


class TimeoutConfigDict(TypedDict):
    run_timeout_in_minutes: NotRequired[int]
