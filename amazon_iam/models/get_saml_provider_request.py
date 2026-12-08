from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSamlProviderRequest(SdkBaseModel):
    saml_provider_arn: str = Field(alias="SAMLProviderArn")
    """The Amazon Resource Name (ARN) of the SAML provider resource object in IAM to get information about. For more
    information about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""


class GetSamlProviderRequestDict(TypedDict):
    saml_provider_arn: str
