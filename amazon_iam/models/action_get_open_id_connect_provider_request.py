from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetOpenIdConnectProviderRequest(SdkBaseModel):
    action: Literal["GetOpenIDConnectProvider"] = Field(default="GetOpenIDConnectProvider", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the OIDC provider resource object in IAM to get information for. You can get a
    list of OIDC provider resource ARNs by using the ListOpenIDConnectProviders operation. For more information about
    ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""


class ActionGetOpenIdConnectProviderRequestDict(TypedDict):
    action: Literal["GetOpenIDConnectProvider"]
    version: Literal["2010-05-08"]
    open_id_connect_provider_arn: str
