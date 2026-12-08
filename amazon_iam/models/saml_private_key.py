from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SamlPrivateKey(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The unique identifier for the SAML private key."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The date and time, in ISO 8601 date-time format, when the private key was uploaded."""


class SamlPrivateKeyDict(TypedDict):
    key_id: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
