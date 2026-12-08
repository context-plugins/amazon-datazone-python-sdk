from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_output import NotificationOutput, NotificationOutputDict


class ListNotificationsOutput(SdkBaseModel):
    notifications: Optional[list[NotificationOutput]] = UNSET
    """The results of the ListNotifications action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of notifications is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of notifications, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListNotifications to
    list the next set of notifications."""


class ListNotificationsOutputDict(TypedDict):
    notifications: NotRequired[list[NotificationOutputDict]]
    next_token: NotRequired[str]
