from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Group(SdkBaseModel):
    path: str = Field(alias="Path")
    """The path to the group. For more information about paths, see IAM identifiers in the IAM User Guide."""

    group_name: str = Field(alias="GroupName")
    """The friendly name that identifies the group."""

    group_id: str = Field(alias="GroupId")
    """The stable and unique string identifying the group. For more information about IDs, see IAM identifiers in the
    IAM User Guide."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) specifying the group. For more information about ARNs and how to use them in
    policies, see IAM identifiers in the IAM User Guide."""

    create_date: RFC3339DateTime = Field(alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the group was created."""


class GroupDict(TypedDict):
    path: str
    group_name: str
    group_id: str
    arn: str
    create_date: RFC3339DateTime
