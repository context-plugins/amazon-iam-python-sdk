from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUpdateOpenIdConnectProviderThumbprintRequest(SdkBaseModel):
    action: Literal["UpdateOpenIDConnectProviderThumbprint"] = Field(
        default="UpdateOpenIDConnectProviderThumbprint", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the IAM OIDC provider resource object for which you want to update the
    thumbprint. You can get a list of OIDC provider ARNs by using the ListOpenIDConnectProviders operation. For more
    information about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    thumbprint_list: list[str] = Field(alias="ThumbprintList")
    """A list of certificate thumbprints that are associated with the specified IAM OpenID Connect provider. For more
    information, see CreateOpenIDConnectProvider."""


class ActionUpdateOpenIdConnectProviderThumbprintRequestDict(TypedDict):
    action: Literal["UpdateOpenIDConnectProviderThumbprint"]
    version: Literal["2010-05-08"]
    open_id_connect_provider_arn: str
    thumbprint_list: list[str]
