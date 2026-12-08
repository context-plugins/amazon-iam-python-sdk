from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class CreatePolicyResponse(SdkBaseModel):
    policy: Optional[Policy] = Field(default=UNSET, alias="Policy")


class CreatePolicyResponseDict(TypedDict):
    policy: NotRequired[PolicyDict]
