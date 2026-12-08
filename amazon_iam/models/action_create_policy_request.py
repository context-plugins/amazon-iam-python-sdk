from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreatePolicyRequest(SdkBaseModel):
    action: Literal["CreatePolicy"] = Field(default="CreatePolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    policy_name: str = Field(alias="PolicyName")
    """The friendly name of the policy. IAM user, group, role, and policy names must be unique within the account. Names
    are not distinguished by case. For example, you cannot create resources named both "MyResource" and "myresource"."""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    r"""The path for the policy. For more information about paths, see IAM identifiers in the IAM User Guide. This
    parameter is optional. If it is not included, it defaults to a slash (/). This parameter allows (through its regex
    pattern) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and
    end with forward slashes. In addition, it can contain any ASCII character from the ! (\u0021) through the DEL
    character (\u007F), including most punctuation characters, digits, and upper and lowercased letters. You cannot use
    an asterisk (*) in the path name."""

    policy_document: str = Field(alias="PolicyDocument")
    """The JSON policy document that you want to use as the content for the new policy. You must provide policies in
    JSON format in IAM. However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or
    YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM. The maximum
    length of the policy document that you can pass in this operation, including whitespace, is listed below. To view
    the maximum character counts of a managed policy with no whitespaces, see IAM and STS character quotas. To learn
    more about JSON policy grammar, se"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A friendly description of the policy. Typically used to store information about the permissions defined in the
    policy. For example, "Grants access to production DynamoDB tables." The policy description is immutable. After a
    value is assigned, it cannot be changed."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that you want to attach to the new IAM customer managed policy. Each tag consists of a key name
    and an associated value. For more information about tagging, see Tagging IAM resources in the IAM User Guide. If any
    one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and
    the resource is not created."""


class ActionCreatePolicyRequestDict(TypedDict):
    action: Literal["CreatePolicy"]
    version: Literal["2010-05-08"]
    policy_name: str
    path: NotRequired[str]
    policy_document: str
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
