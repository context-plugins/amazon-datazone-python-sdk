from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LakeFormationConfiguration(SdkBaseModel):
    location_registration_role: Optional[str] = Field(default=UNSET, alias="locationRegistrationRole")
    """The role that is used to manage read/write access to the chosen Amazon S3 bucket(s) for Data Lake using Amazon
    Web Services Lake Formation hybrid access mode."""

    location_registration_exclude_s3_locations: Optional[list[str]] = Field(
        default=UNSET, alias="locationRegistrationExcludeS3Locations"
    )
    """Specifies certain Amazon S3 locations if you do not want Amazon DataZone to automatically register them in hybrid
    mode."""


class LakeFormationConfigurationDict(TypedDict):
    location_registration_role: NotRequired[str]
    location_registration_exclude_s3_locations: NotRequired[list[str]]
