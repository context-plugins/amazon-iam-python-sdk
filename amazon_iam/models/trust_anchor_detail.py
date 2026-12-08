from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_setting_detail import NotificationSettingDetail, NotificationSettingDetailDict
from .source import Source, SourceDict


class TrustAnchorDetail(SdkBaseModel):
    trust_anchor_id: Optional[str] = Field(default=UNSET, alias="trustAnchorId")
    """The unique identifier of the trust anchor."""

    trust_anchor_arn: Optional[str] = Field(default=UNSET, alias="trustAnchorArn")
    """The ARN of the trust anchor."""

    name: Optional[str] = UNSET
    """The name of the trust anchor."""

    source: Optional[Source] = UNSET
    enabled: Optional[bool] = UNSET
    """Indicates whether the trust anchor is enabled."""

    crl_dp_revocation_enabled: Optional[bool] = Field(default=UNSET, alias="crlDpRevocationEnabled")
    """Specifies whether the trust anchor checks certificate revocation status against CRL distribution points."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The ISO-8601 timestamp when the trust anchor was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The ISO-8601 timestamp when the trust anchor was last updated."""

    notification_settings: Optional[list[NotificationSettingDetail]] = Field(
        default=UNSET, alias="notificationSettings"
    )
    """A list of notification settings to be associated to the trust anchor."""


class TrustAnchorDetailDict(TypedDict):
    trust_anchor_id: NotRequired[str]
    trust_anchor_arn: NotRequired[str]
    name: NotRequired[str]
    source: NotRequired[SourceDict]
    enabled: NotRequired[bool]
    crl_dp_revocation_enabled: NotRequired[bool]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    notification_settings: NotRequired[list[NotificationSettingDetailDict]]
