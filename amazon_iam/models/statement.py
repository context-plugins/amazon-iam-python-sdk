from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_policy_type import SourcePolicyTypeOrStr
from .position import Position, PositionDict


class Statement(SdkBaseModel):
    source_policy_id: Optional[str] = Field(default=UNSET, alias="SourcePolicyId")
    """The identifier of the policy that was provided as an input."""

    source_policy_type: Optional[SourcePolicyTypeOrStr] = Field(default=UNSET, alias="SourcePolicyType")
    """The type of the policy."""

    start_position: Optional[Position] = Field(default=UNSET, alias="StartPosition")
    end_position: Optional[Position] = Field(default=UNSET, alias="EndPosition")


class StatementDict(TypedDict):
    source_policy_id: NotRequired[str]
    source_policy_type: NotRequired[SourcePolicyTypeOrStr]
    start_position: NotRequired[PositionDict]
    end_position: NotRequired[PositionDict]
