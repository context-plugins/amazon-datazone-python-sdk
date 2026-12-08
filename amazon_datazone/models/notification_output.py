from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_notification_output import StatusNotificationOutputOrStr
from .enums.type_notification_output import TypeNotificationOutputOrStr
from .topic import Topic, TopicDict


class NotificationOutput(SdkBaseModel):
    identifier: str
    """The identifier of the notification."""

    domain_identifier: str = Field(alias="domainIdentifier")
    """The identifier of a Amazon DataZone domain in which the notification exists."""

    type_: TypeNotificationOutputOrStr = Field(alias="type")
    """The type of the notification."""

    topic: Topic
    title: str
    """The title of the notification."""

    message: str
    """The message included in the notification."""

    status: Optional[StatusNotificationOutputOrStr] = UNSET
    """The status included in the notification."""

    action_link: str = Field(alias="actionLink")
    """The action link included in the notification."""

    creation_timestamp: str = Field(alias="creationTimestamp")
    """The timestamp of when a notification was created."""

    last_updated_timestamp: str = Field(alias="lastUpdatedTimestamp")
    """The timestamp of when the notification was last updated."""

    metadata: Optional[dict[str, str]] = UNSET
    """The metadata included in the notification."""


class NotificationOutputDict(TypedDict):
    identifier: str
    domain_identifier: str
    type_: TypeNotificationOutputOrStr
    topic: TopicDict
    title: str
    message: str
    status: NotRequired[StatusNotificationOutputOrStr]
    action_link: str
    creation_timestamp: str
    last_updated_timestamp: str
    metadata: NotRequired[dict[str, str]]
