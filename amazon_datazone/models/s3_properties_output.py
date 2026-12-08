from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_s3_properties_output import StatusS3PropertiesOutputOrStr


class S3PropertiesOutput(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The Amazon S3 URI that's part of the Amazon S3 properties of a connection."""

    s3_access_grant_location_id: Optional[str] = Field(default=UNSET, alias="s3AccessGrantLocationId")
    """The Amazon S3 Access Grant location ID that's part of the Amazon S3 properties of a connection."""

    register_s3_access_grant_location: Optional[bool] = Field(default=UNSET, alias="registerS3AccessGrantLocation")
    """Specifies whether to register the Amazon S3 Access Grant location."""

    status: Optional[StatusS3PropertiesOutputOrStr] = UNSET
    """The status of the Amazon S3 connection."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message that gets displayed."""


class S3PropertiesOutputDict(TypedDict):
    s3_uri: str
    s3_access_grant_location_id: NotRequired[str]
    register_s3_access_grant_location: NotRequired[bool]
    status: NotRequired[StatusS3PropertiesOutputOrStr]
    error_message: NotRequired[str]
