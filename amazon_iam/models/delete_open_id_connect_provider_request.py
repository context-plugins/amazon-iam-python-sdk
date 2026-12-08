from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteOpenIdConnectProviderRequest(SdkBaseModel):
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the IAM OpenID Connect provider resource object to delete. You can get a list
    of OpenID Connect provider resource ARNs by using the ListOpenIDConnectProviders operation."""


class DeleteOpenIdConnectProviderRequestDict(TypedDict):
    open_id_connect_provider_arn: str
