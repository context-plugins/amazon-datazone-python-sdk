from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .business_name_generation_configuration import (
    BusinessNameGenerationConfiguration,
    BusinessNameGenerationConfigurationDict,
)


class PredictionConfiguration(SdkBaseModel):
    business_name_generation: Optional[BusinessNameGenerationConfiguration] = Field(
        default=UNSET, alias="businessNameGeneration"
    )


class PredictionConfigurationDict(TypedDict):
    business_name_generation: NotRequired[BusinessNameGenerationConfigurationDict]
