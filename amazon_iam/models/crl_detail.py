from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CrlDetail(SdkBaseModel):
    crl_id: Optional[str] = Field(default=UNSET, alias="crlId")
    """The unique identifier of the certificate revocation list (CRL)."""

    crl_arn: Optional[str] = Field(default=UNSET, alias="crlArn")
    """The ARN of the certificate revocation list (CRL)."""

    name: Optional[str] = UNSET
    """The name of the certificate revocation list (CRL)."""

    enabled: Optional[bool] = UNSET
    """Indicates whether the certificate revocation list (CRL) is enabled."""

    crl_data: Optional[str] = Field(default=UNSET, alias="crlData")
    """The state of the certificate revocation list (CRL) after a read or write operation."""

    trust_anchor_arn: Optional[str] = Field(default=UNSET, alias="trustAnchorArn")
    """The ARN of the TrustAnchor the certificate revocation list (CRL) will provide revocation for."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The ISO-8601 timestamp when the certificate revocation list (CRL) was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The ISO-8601 timestamp when the certificate revocation list (CRL) was last updated."""


class CrlDetailDict(TypedDict):
    crl_id: NotRequired[str]
    crl_arn: NotRequired[str]
    name: NotRequired[str]
    enabled: NotRequired[bool]
    crl_data: NotRequired[str]
    trust_anchor_arn: NotRequired[str]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
