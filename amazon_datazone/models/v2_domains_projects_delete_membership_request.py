from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .member import Member, MemberDict


class V2DomainsProjectsDeleteMembershipRequest(SdkBaseModel):
    member: Member
    """Exactly one member is set."""


class V2DomainsProjectsDeleteMembershipRequestDict(TypedDict):
    member: MemberDict
