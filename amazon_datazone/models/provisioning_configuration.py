from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lake_formation_configuration import LakeFormationConfiguration, LakeFormationConfigurationDict


class ProvisioningConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    lake_formation_configuration: Optional[LakeFormationConfiguration] = Field(
        default=UNSET, alias="lakeFormationConfiguration"
    )


class ProvisioningConfigurationDict(TypedDict):
    lake_formation_configuration: NotRequired[LakeFormationConfigurationDict]
