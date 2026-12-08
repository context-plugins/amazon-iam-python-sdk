from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteSamlProviderRequest(SdkBaseModel):
    action: Literal["DeleteSAMLProvider"] = Field(default="DeleteSAMLProvider", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    saml_provider_arn: str = Field(alias="SAMLProviderArn")
    """The Amazon Resource Name (ARN) of the SAML provider to delete."""


class ActionDeleteSamlProviderRequestDict(TypedDict):
    action: Literal["DeleteSAMLProvider"]
    version: Literal["2010-05-08"]
    saml_provider_arn: str
