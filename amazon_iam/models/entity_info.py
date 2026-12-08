from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_identity_and_access_management_service_last_accessed_detail_api import (
    TypeAwsIdentityAndAccessManagementServiceLastAccessedDetailApiOrStr,
)


class EntityInfo(SdkBaseModel):
    arn: str = Field(alias="Arn")
    name: str = Field(alias="Name")
    """The name of the entity (user or role)."""

    type_: TypeAwsIdentityAndAccessManagementServiceLastAccessedDetailApiOrStr = Field(alias="Type")
    """The type of entity (user or role)."""

    id: str = Field(alias="Id")
    """The identifier of the entity (user or role)."""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The path to the entity (user or role). For more information about paths, see IAM identifiers in the IAM User
    Guide."""


class EntityInfoDict(TypedDict):
    arn: str
    name: str
    type_: TypeAwsIdentityAndAccessManagementServiceLastAccessedDetailApiOrStr
    id: str
    path: NotRequired[str]
