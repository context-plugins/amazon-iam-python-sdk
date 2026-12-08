from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateOpenIdConnectProviderThumbprintRequest(SdkBaseModel):
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the IAM OIDC provider resource object for which you want to update the
    thumbprint. You can get a list of OIDC provider ARNs by using the ListOpenIDConnectProviders operation. For more
    information about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    thumbprint_list: list[str] = Field(alias="ThumbprintList")
    """A list of certificate thumbprints that are associated with the specified IAM OpenID Connect provider. For more
    information, see CreateOpenIDConnectProvider."""


class UpdateOpenIdConnectProviderThumbprintRequestDict(TypedDict):
    open_id_connect_provider_arn: str
    thumbprint_list: list[str]
