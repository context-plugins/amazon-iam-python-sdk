from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSamlProviderRequest(SdkBaseModel):
    saml_provider_arn: str = Field(alias="SAMLProviderArn")
    """The Amazon Resource Name (ARN) of the SAML provider to delete."""


class DeleteSamlProviderRequestDict(TypedDict):
    saml_provider_arn: str
