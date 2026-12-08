from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetServiceLinkedRoleDeletionStatusRequest(SdkBaseModel):
    deletion_task_id: str = Field(alias="DeletionTaskId")
    """The deletion task identifier. This identifier is returned by the DeleteServiceLinkedRole operation in the format
    task/aws-service-role///."""


class GetServiceLinkedRoleDeletionStatusRequestDict(TypedDict):
    deletion_task_id: str
