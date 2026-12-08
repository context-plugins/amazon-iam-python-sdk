from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteServiceLinkedRoleResponse(SdkBaseModel):
    deletion_task_id: str = Field(alias="DeletionTaskId")
    """The deletion task identifier that you can use to check the status of the deletion. This identifier is returned in
    the format task/aws-service-role///."""


class DeleteServiceLinkedRoleResponseDict(TypedDict):
    deletion_task_id: str
