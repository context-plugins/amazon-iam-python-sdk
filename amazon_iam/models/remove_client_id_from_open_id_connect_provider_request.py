from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveClientIdFromOpenIdConnectProviderRequest(SdkBaseModel):
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the IAM OIDC provider resource to remove the client ID from. You can get a list
    of OIDC provider ARNs by using the ListOpenIDConnectProviders operation. For more information about ARNs, see Amazon
    Resource Names (ARNs) in the Amazon Web Services General Reference."""

    client_id: str = Field(alias="ClientID")
    """The client ID (also known as audience) to remove from the IAM OIDC provider resource. For more information about
    client IDs, see CreateOpenIDConnectProvider."""


class RemoveClientIdFromOpenIdConnectProviderRequestDict(TypedDict):
    open_id_connect_provider_arn: str
    client_id: str
