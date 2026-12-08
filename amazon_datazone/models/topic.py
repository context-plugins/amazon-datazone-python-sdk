from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role import RoleOrStr
from .notification_resource import NotificationResource, NotificationResourceDict


class Topic(SdkBaseModel):
    subject: str
    """The subject of the resource mentioned in a notification."""

    resource: NotificationResource
    role: RoleOrStr
    """The role of the resource mentioned in a notification."""


class TopicDict(TypedDict):
    subject: str
    resource: NotificationResourceDict
    role: RoleOrStr
