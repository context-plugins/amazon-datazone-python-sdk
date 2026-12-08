from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3PropertiesPatch(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The Amazon S3 URI that's part of the Amazon S3 properties patch of a connection."""

    s3_access_grant_location_id: Optional[str] = Field(default=UNSET, alias="s3AccessGrantLocationId")
    """The Amazon S3 Access Grant location ID that's part of the Amazon S3 properties patch of a connection."""

    register_s3_access_grant_location: Optional[bool] = Field(default=UNSET, alias="registerS3AccessGrantLocation")
    """Specifies whether to register the Amazon S3 Access Grant location."""


class S3PropertiesPatchDict(TypedDict):
    s3_uri: str
    s3_access_grant_location_id: NotRequired[str]
    register_s3_access_grant_location: NotRequired[bool]
