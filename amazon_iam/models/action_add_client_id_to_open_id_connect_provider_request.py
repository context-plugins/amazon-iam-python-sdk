from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAddClientIdToOpenIdConnectProviderRequest(SdkBaseModel):
    action: Literal["AddClientIDToOpenIDConnectProvider"] = Field(
        default="AddClientIDToOpenIDConnectProvider", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the IAM OpenID Connect (OIDC) provider resource to add the client ID to. You
    can get a list of OIDC provider ARNs by using the ListOpenIDConnectProviders operation."""

    client_id: str = Field(alias="ClientID")
    """The client ID (also known as audience) to add to the IAM OpenID Connect provider resource."""


class ActionAddClientIdToOpenIdConnectProviderRequestDict(TypedDict):
    action: Literal["AddClientIDToOpenIDConnectProvider"]
    version: Literal["2010-05-08"]
    open_id_connect_provider_arn: str
    client_id: str
