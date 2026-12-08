from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rolesanywhere_tag import RolesanywhereTag, RolesanywhereTagDict


class CrlsRequest(SdkBaseModel):
    name: str
    """The name of the certificate revocation list (CRL)."""

    crl_data: str = Field(alias="crlData")
    """The x509 v3 specified certificate revocation list (CRL)."""

    enabled: Optional[bool] = UNSET
    """Specifies whether the certificate revocation list (CRL) is enabled."""

    tags: Optional[list[RolesanywhereTag]] = UNSET
    """A list of tags to attach to the certificate revocation list (CRL)."""

    trust_anchor_arn: str = Field(alias="trustAnchorArn")
    """The ARN of the TrustAnchor the certificate revocation list (CRL) will provide revocation for."""


class CrlsRequestDict(TypedDict):
    name: str
    crl_data: str
    enabled: NotRequired[bool]
    tags: NotRequired[list[RolesanywhereTagDict]]
    trust_anchor_arn: str
