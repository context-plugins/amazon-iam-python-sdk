from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attached_permissions_boundary import AttachedPermissionsBoundary, AttachedPermissionsBoundaryDict
from .tag_model import TagModel, TagModelDict


class User(SdkBaseModel):
    path: str = Field(alias="Path")
    """The path to the user. For more information about paths, see IAM identifiers in the IAM User Guide. The ARN of the
    policy used to set the permissions boundary for the user."""

    user_name: str = Field(alias="UserName")
    """The friendly name identifying the user."""

    user_id: str = Field(alias="UserId")
    """The stable and unique string identifying the user. For more information about IDs, see IAM identifiers in the IAM
    User Guide."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) that identifies the user. For more information about ARNs and how to use ARNs in
    policies, see IAM Identifiers in the IAM User Guide."""

    create_date: RFC3339DateTime = Field(alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the user was created."""

    password_last_used: Optional[RFC3339DateTime] = Field(default=UNSET, alias="PasswordLastUsed")
    """The date and time, in ISO 8601 date-time format, when the user's password was last used to sign in to an Amazon
    Web Services website. For a list of Amazon Web Services websites that capture a user's last sign-in time, see the
    Credential reports topic in the IAM User Guide. If a password is used more than once in a five-minute span, only the
    first use is returned in this field. If the field is null (no value), then it indicates that they never signed in
    with a password. This can be because: The user never had a password. A password exists but has not been used since
    IAM started tracking this in"""

    permissions_boundary: Optional[AttachedPermissionsBoundary] = Field(default=UNSET, alias="PermissionsBoundary")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are associated with the user. For more information about tagging, see Tagging IAM resources
    in the IAM User Guide."""


class UserDict(TypedDict):
    path: str
    user_name: str
    user_id: str
    arn: str
    create_date: RFC3339DateTime
    password_last_used: NotRequired[RFC3339DateTime]
    permissions_boundary: NotRequired[AttachedPermissionsBoundaryDict]
    tags: NotRequired[list[TagModelDict]]
