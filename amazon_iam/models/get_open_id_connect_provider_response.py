from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class GetOpenIdConnectProviderResponse(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL that the IAM OIDC provider resource object is associated with. For more information, see
    CreateOpenIDConnectProvider."""

    client_id_list: Optional[list[str]] = Field(default=UNSET, alias="ClientIDList")
    """A list of client IDs (also known as audiences) that are associated with the specified IAM OIDC provider resource
    object. For more information, see CreateOpenIDConnectProvider."""

    thumbprint_list: Optional[list[str]] = Field(default=UNSET, alias="ThumbprintList")
    """A list of certificate thumbprints that are associated with the specified IAM OIDC provider resource object. For
    more information, see CreateOpenIDConnectProvider."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time when the IAM OIDC provider resource object was created in the Amazon Web Services account."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the specified IAM OIDC provider. The returned list of tags is sorted by tag
    key. For more information about tagging, see Tagging IAM resources in the IAM User Guide."""


class GetOpenIdConnectProviderResponseDict(TypedDict):
    url: NotRequired[str]
    client_id_list: NotRequired[list[str]]
    thumbprint_list: NotRequired[list[str]]
    create_date: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
