from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InlinePolicy(SdkBaseModel):
    policy_name: str = Field(alias="PolicyName")
    """The name of the inline policy."""

    policy_document: str = Field(alias="PolicyDocument")
    """The inline policy document."""


class InlinePolicyDict(TypedDict):
    policy_name: str
    policy_document: str
