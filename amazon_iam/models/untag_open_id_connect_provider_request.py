from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagOpenIdConnectProviderRequest(SdkBaseModel):
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The ARN of the OIDC provider in IAM from which you want to remove tags. This parameter allows (through its regex
    pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can
    also include any of the following characters: _+=,.@-"""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of key names as a simple array of strings. The tags with matching keys are removed from the specified OIDC
    provider."""


class UntagOpenIdConnectProviderRequestDict(TypedDict):
    open_id_connect_provider_arn: str
    tag_keys: list[str]
