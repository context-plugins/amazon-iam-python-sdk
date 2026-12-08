from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .notification_setting_key import NotificationSettingKey, NotificationSettingKeyDict


class ResetNotificationsSettingsRequest(SdkBaseModel):
    trust_anchor_id: str = Field(alias="trustAnchorId")
    """The unique identifier of the trust anchor."""

    notification_setting_keys: list[NotificationSettingKey] = Field(alias="notificationSettingKeys")
    """A list of notification setting keys to reset. A notification setting key includes the event and the channel."""


class ResetNotificationsSettingsRequestDict(TypedDict):
    trust_anchor_id: str
    notification_setting_keys: list[NotificationSettingKeyDict]
