from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BusinessNameGenerationConfiguration(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Specifies whether the business name generation is enabled."""


class BusinessNameGenerationConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
