from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SamlProviderListEntry(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the SAML provider."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The expiration date and time for the SAML provider."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time when the SAML provider was created."""


class SamlProviderListEntryDict(TypedDict):
    arn: NotRequired[str]
    valid_until: NotRequired[RFC3339DateTime]
    create_date: NotRequired[RFC3339DateTime]
