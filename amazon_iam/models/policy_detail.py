from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyDetail(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The name of the policy."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The policy document."""


class PolicyDetailDict(TypedDict):
    policy_name: NotRequired[str]
    policy_document: NotRequired[str]
