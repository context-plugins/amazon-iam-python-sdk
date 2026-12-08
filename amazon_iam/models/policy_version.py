from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PolicyVersion(SdkBaseModel):
    document: Optional[str] = Field(default=UNSET, alias="Document")
    """The policy document. The policy document is returned in the response to the GetPolicyVersion and
    GetAccountAuthorizationDetails operations. It is not returned in the response to the CreatePolicyVersion or
    ListPolicyVersions operations. The policy document returned in this structure is URL-encoded compliant with RFC
    3986. You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java,
    you can use the decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs
    provide similar functionality."""

    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """The identifier for the policy version. Policy version identifiers always begin with v (always lowercase). When a
    policy is created, the first policy version is v1."""

    is_default_version: Optional[bool] = Field(default=UNSET, alias="IsDefaultVersion")
    """Specifies whether the policy version is set as the policy's default version."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the policy version was created."""


class PolicyVersionDict(TypedDict):
    document: NotRequired[str]
    version_id: NotRequired[str]
    is_default_version: NotRequired[bool]
    create_date: NotRequired[RFC3339DateTime]
