from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class GetPolicyResponse(SdkBaseModel):
    policy: Optional[Policy] = Field(default=UNSET, alias="Policy")


class GetPolicyResponseDict(TypedDict):
    policy: NotRequired[PolicyDict]
