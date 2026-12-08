from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionTagOpenIdConnectProviderRequest(SdkBaseModel):
    action: Literal["TagOpenIDConnectProvider"] = Field(default="TagOpenIDConnectProvider", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The ARN of the OIDC identity provider in IAM to which you want to add tags. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of tags that you want to attach to the OIDC identity provider in IAM. Each tag consists of a key name
    and an associated value."""


class ActionTagOpenIdConnectProviderRequestDict(TypedDict):
    action: Literal["TagOpenIDConnectProvider"]
    version: Literal["2010-05-08"]
    open_id_connect_provider_arn: str
    tags: list[TagModelDict]
