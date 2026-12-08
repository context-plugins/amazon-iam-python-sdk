from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_setting import NotificationSetting, NotificationSettingDict
from .rolesanywhere_tag import RolesanywhereTag, RolesanywhereTagDict
from .source import Source, SourceDict


class TrustanchorsRequest(SdkBaseModel):
    name: str
    """The name of the trust anchor."""

    source: Source
    enabled: Optional[bool] = UNSET
    """Specifies whether the trust anchor is enabled."""

    crl_dp_revocation_enabled: Optional[bool] = Field(default=UNSET, alias="crlDpRevocationEnabled")
    """Specifies whether the trust anchor checks certificate revocation status against CRL distribution points."""

    tags: Optional[list[RolesanywhereTag]] = UNSET
    """The tags to attach to the trust anchor."""

    notification_settings: Optional[list[NotificationSetting]] = Field(default=UNSET, alias="notificationSettings")
    """A list of notification settings to be associated to the trust anchor."""


class TrustanchorsRequestDict(TypedDict):
    name: str
    source: SourceDict
    enabled: NotRequired[bool]
    crl_dp_revocation_enabled: NotRequired[bool]
    tags: NotRequired[list[RolesanywhereTagDict]]
    notification_settings: NotRequired[list[NotificationSettingDict]]
