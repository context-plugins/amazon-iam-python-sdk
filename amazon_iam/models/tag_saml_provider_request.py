from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagSamlProviderRequest(SdkBaseModel):
    saml_provider_arn: str = Field(alias="SAMLProviderArn")
    """The ARN of the SAML identity provider in IAM to which you want to add tags. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of tags that you want to attach to the SAML identity provider in IAM. Each tag consists of a key name
    and an associated value."""


class TagSamlProviderRequestDict(TypedDict):
    saml_provider_arn: str
    tags: list[TagModelDict]
