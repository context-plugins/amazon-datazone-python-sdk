from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecommendationConfiguration(SdkBaseModel):
    enable_business_name_generation: Optional[bool] = Field(default=UNSET, alias="enableBusinessNameGeneration")
    """Specifies whether automatic business name generation is to be enabled or not as part of the recommendation
    configuration."""


class RecommendationConfigurationDict(TypedDict):
    enable_business_name_generation: NotRequired[bool]
