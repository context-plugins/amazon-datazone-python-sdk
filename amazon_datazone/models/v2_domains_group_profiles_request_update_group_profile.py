from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_variant_kcqnwj import StatusVariantKcqnwjOrStr


class V2DomainsGroupProfilesRequestUpdateGroupProfile(SdkBaseModel):
    status: StatusVariantKcqnwjOrStr
    """The status of the group profile that is updated."""


class V2DomainsGroupProfilesRequestUpdateGroupProfileDict(TypedDict):
    status: StatusVariantKcqnwjOrStr
