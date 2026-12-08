from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateSamlProviderResponse(SdkBaseModel):
    saml_provider_arn: Optional[str] = Field(default=UNSET, alias="SAMLProviderArn")
    """The Amazon Resource Name (ARN) of the new SAML provider resource in IAM."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the new IAM SAML provider. The returned list of tags is sorted by tag key.
    For more information about tagging, see Tagging IAM resources in the IAM User Guide."""


class CreateSamlProviderResponseDict(TypedDict):
    saml_provider_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
