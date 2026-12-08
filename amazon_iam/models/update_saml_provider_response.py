from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSamlProviderResponse(SdkBaseModel):
    saml_provider_arn: Optional[str] = Field(default=UNSET, alias="SAMLProviderArn")
    """The Amazon Resource Name (ARN) of the SAML provider that was updated."""


class UpdateSamlProviderResponseDict(TypedDict):
    saml_provider_arn: NotRequired[str]
