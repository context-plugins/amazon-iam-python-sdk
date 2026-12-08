from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotificationSettingDetail(SdkBaseModel):
    enabled: bool
    """Indicates whether the notification setting is enabled."""

    event: str
    """The event to which this notification setting is applied."""

    threshold: Optional[int] = UNSET
    """The number of days before a notification event."""

    channel: Optional[str] = UNSET
    """The specified channel of notification. IAM Roles Anywhere uses CloudWatch metrics, EventBridge, and Health
    Dashboard to notify for an event. In the absence of a specific channel, IAM Roles Anywhere applies this setting to
    'ALL' channels."""

    configured_by: Optional[str] = Field(default=UNSET, alias="configuredBy")
    """The principal that configured the notification setting. For default settings configured by IAM Roles Anywhere,
    the value is rolesanywhere.amazonaws.com, and for customized notifications settings, it is the respective account
    ID."""


class NotificationSettingDetailDict(TypedDict):
    enabled: bool
    event: str
    threshold: NotRequired[int]
    channel: NotRequired[str]
    configured_by: NotRequired[str]
