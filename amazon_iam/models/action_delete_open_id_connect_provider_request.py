from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteOpenIdConnectProviderRequest(SdkBaseModel):
    action: Literal["DeleteOpenIDConnectProvider"] = Field(default="DeleteOpenIDConnectProvider", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the IAM OpenID Connect provider resource object to delete. You can get a list
    of OpenID Connect provider resource ARNs by using the ListOpenIDConnectProviders operation."""


class ActionDeleteOpenIdConnectProviderRequestDict(TypedDict):
    action: Literal["DeleteOpenIDConnectProvider"]
    version: Literal["2010-05-08"]
    open_id_connect_provider_arn: str
