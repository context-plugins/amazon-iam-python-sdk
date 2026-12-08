from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetServiceLinkedRoleDeletionStatusRequest(SdkBaseModel):
    action: Literal["GetServiceLinkedRoleDeletionStatus"] = Field(
        default="GetServiceLinkedRoleDeletionStatus", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    deletion_task_id: str = Field(alias="DeletionTaskId")
    """The deletion task identifier. This identifier is returned by the DeleteServiceLinkedRole operation in the format
    task/aws-service-role///."""


class ActionGetServiceLinkedRoleDeletionStatusRequestDict(TypedDict):
    action: Literal["GetServiceLinkedRoleDeletionStatus"]
    version: Literal["2010-05-08"]
    deletion_task_id: str
