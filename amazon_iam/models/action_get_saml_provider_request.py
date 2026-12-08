from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetSamlProviderRequest(SdkBaseModel):
    action: Literal["GetSAMLProvider"] = Field(default="GetSAMLProvider", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    saml_provider_arn: str = Field(alias="SAMLProviderArn")
    """The Amazon Resource Name (ARN) of the SAML provider resource object in IAM to get information about. For more
    information about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""


class ActionGetSamlProviderRequestDict(TypedDict):
    action: Literal["GetSAMLProvider"]
    version: Literal["2010-05-08"]
    saml_provider_arn: str
