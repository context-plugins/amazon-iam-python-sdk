from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_version import PolicyVersion, PolicyVersionDict


class CreatePolicyVersionResponse(SdkBaseModel):
    policy_version: Optional[PolicyVersion] = Field(default=UNSET, alias="PolicyVersion")


class CreatePolicyVersionResponseDict(TypedDict):
    policy_version: NotRequired[PolicyVersionDict]
