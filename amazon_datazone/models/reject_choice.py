from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RejectChoice(SdkBaseModel):
    prediction_target: str = Field(alias="predictionTarget")
    """Specifies the target (for example, a column name) where a prediction can be rejected."""

    prediction_choices: Optional[list[int]] = Field(default=UNSET, alias="predictionChoices")
    """Specifies the the automatically generated business metadata that can be rejected."""


class RejectChoiceDict(TypedDict):
    prediction_target: str
    prediction_choices: NotRequired[list[int]]
