from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source import Source, SourceDict


class TrustanchorRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the trust anchor."""

    source: Optional[Source] = UNSET
    crl_dp_revocation_enabled: Optional[bool] = Field(default=UNSET, alias="crlDpRevocationEnabled")
    """Specifies whether the trust anchor checks certificate revocation status against CRL distribution points."""


class TrustanchorRequestDict(TypedDict):
    name: NotRequired[str]
    source: NotRequired[SourceDict]
    crl_dp_revocation_enabled: NotRequired[bool]
