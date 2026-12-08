from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainsSubscriptionsRevokeRequest(SdkBaseModel):
    retain_permissions: Optional[bool] = Field(default=UNSET, alias="retainPermissions")
    """Specifies whether permissions are retained when the subscription is revoked."""


class V2DomainsSubscriptionsRevokeRequestDict(TypedDict):
    retain_permissions: NotRequired[bool]
