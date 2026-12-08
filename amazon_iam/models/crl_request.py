from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CrlRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Crl."""

    crl_data: Optional[str] = Field(default=UNSET, alias="crlData")
    """The x509 v3 specified certificate revocation list (CRL)."""


class CrlRequestDict(TypedDict):
    name: NotRequired[str]
    crl_data: NotRequired[str]
