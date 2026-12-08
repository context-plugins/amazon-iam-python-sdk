from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotificationSetting(SdkBaseModel):
    enabled: bool
    """Indicates whether the notification setting is enabled."""

    event: str
    """The event to which this notification setting is applied."""

    threshold: Optional[int] = UNSET
    """The number of days before a notification event. This value is required for a notification setting that is
    enabled."""

    channel: Optional[str] = UNSET
    """The specified channel of notification. IAM Roles Anywhere uses CloudWatch metrics, EventBridge, and Health
    Dashboard to notify for an event. In the absence of a specific channel, IAM Roles Anywhere applies this setting to
    'ALL' channels."""


class NotificationSettingDict(TypedDict):
    enabled: bool
    event: str
    threshold: NotRequired[int]
    channel: NotRequired[str]
