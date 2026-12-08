from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateUserRequest(SdkBaseModel):
    action: Literal["CreateUser"] = Field(default="CreateUser", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    path: Optional[str] = Field(default=UNSET, alias="Path")
    r"""The path for the user name. For more information about paths, see IAM identifiers in the IAM User Guide. This
    parameter is optional. If it is not included, it defaults to a slash (/). This parameter allows (through its regex
    pattern) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and
    end with forward slashes. In addition, it can contain any ASCII character from the ! (\u0021) through the DEL
    character (\u007F), including most punctuation characters, digits, and upper and lowercased letters."""

    user_name: str = Field(alias="UserName")
    """The name of the user to create. IAM user, group, role, and policy names must be unique within the account. Names
    are not distinguished by case. For example, you cannot create resources named both "MyResource" and "myresource"."""

    permissions_boundary: Optional[str] = Field(default=UNSET, alias="PermissionsBoundary")
    """The ARN of the managed policy that is used to set the permissions boundary for the user. A permissions boundary
    policy defines the maximum permissions that identity-based policies can grant to an entity, but does not grant
    permissions. Permissions boundaries do not define the maximum permissions that a resource-based policy can grant to
    an entity. To learn more, see Permissions boundaries for IAM entities in the IAM User Guide. For more information
    about policy types, see Policy types in the IAM User Guide."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that you want to attach to the new user. Each tag consists of a key name and an associated value.
    For more information about tagging, see Tagging IAM resources in the IAM User Guide. If any one of the tags is
    invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not
    created."""


class ActionCreateUserRequestDict(TypedDict):
    action: Literal["CreateUser"]
    version: Literal["2010-05-08"]
    path: NotRequired[str]
    user_name: str
    permissions_boundary: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
