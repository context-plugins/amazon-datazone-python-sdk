from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_domain_output import StatusDeleteDomainOutputOrStr


class DeleteDomainOutput(SdkBaseModel):
    status: StatusDeleteDomainOutputOrStr
    """The status of the domain."""


class DeleteDomainOutputDict(TypedDict):
    status: StatusDeleteDomainOutputOrStr
