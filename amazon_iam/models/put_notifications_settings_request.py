from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .notification_setting import NotificationSetting, NotificationSettingDict


class PutNotificationsSettingsRequest(SdkBaseModel):
    trust_anchor_id: str = Field(alias="trustAnchorId")
    """The unique identifier of the trust anchor."""

    notification_settings: list[NotificationSetting] = Field(alias="notificationSettings")
    """A list of notification settings to be associated to the trust anchor."""


class PutNotificationsSettingsRequestDict(TypedDict):
    trust_anchor_id: str
    notification_settings: list[NotificationSettingDict]
