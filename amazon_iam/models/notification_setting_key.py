from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotificationSettingKey(SdkBaseModel):
    event: str
    """The notification setting event to reset."""

    channel: Optional[str] = UNSET
    """The specified channel of notification."""


class NotificationSettingKeyDict(TypedDict):
    event: str
    channel: NotRequired[str]
