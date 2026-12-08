from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """A list of keys. Tag keys are the unique identifiers of tags."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
