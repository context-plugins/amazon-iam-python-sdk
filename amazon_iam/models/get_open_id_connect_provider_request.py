from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetOpenIdConnectProviderRequest(SdkBaseModel):
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the OIDC provider resource object in IAM to get information for. You can get a
    list of OIDC provider resource ARNs by using the ListOpenIDConnectProviders operation. For more information about
    ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""


class GetOpenIdConnectProviderRequestDict(TypedDict):
    open_id_connect_provider_arn: str
