from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceptChoice(SdkBaseModel):
    prediction_target: str = Field(alias="predictionTarget")
    """Specifies the target (for example, a column name) where a prediction can be accepted."""

    prediction_choice: Optional[int] = Field(default=UNSET, alias="predictionChoice")
    """Specifies the prediction (aka, the automatically generated piece of metadata) that can be accepted."""

    edited_value: Optional[str] = Field(default=UNSET, alias="editedValue")
    """The edit of the prediction."""


class AcceptChoiceDict(TypedDict):
    prediction_target: str
    prediction_choice: NotRequired[int]
    edited_value: NotRequired[str]
