from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateOpenIdConnectProviderResponse(SdkBaseModel):
    open_id_connect_provider_arn: Optional[str] = Field(default=UNSET, alias="OpenIDConnectProviderArn")
    """The Amazon Resource Name (ARN) of the new IAM OpenID Connect provider that is created. For more information, see
    OpenIDConnectProviderListEntry."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the new IAM OIDC provider. The returned list of tags is sorted by tag key.
    For more information about tagging, see Tagging IAM resources in the IAM User Guide."""


class CreateOpenIdConnectProviderResponseDict(TypedDict):
    open_id_connect_provider_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
