from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_descriptor_type import PolicyDescriptorType, PolicyDescriptorTypeDict
from .provided_context import ProvidedContext, ProvidedContextDict
from .sts_tag import StsTag, StsTagDict


class ActionAssumeRoleRequest(SdkBaseModel):
    action: Literal["AssumeRole"] = Field(default="AssumeRole", alias="Action")
    version: Literal["2011-06-15"] = Field(default="2011-06-15", alias="Version")
    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of the role to assume."""

    role_session_name: str = Field(alias="RoleSessionName")
    """An identifier for the assumed role session. Use the role session name to uniquely identify a session when the
    same role is assumed by different principals or for different reasons. In cross-account scenarios, the role session
    name is visible to, and can be logged by the account that owns the role. The role session name is also used in the
    ARN of the assumed role principal. This means that subsequent cross-account API requests that use the temporary
    security credentials will expose the role session name to the external account in their CloudTrail logs. For
    security purposes, administrators can"""

    policy_arns: Optional[list[PolicyDescriptorType]] = Field(default=UNSET, alias="PolicyArns")
    """The Amazon Resource Names (ARNs) of the IAM managed policies that you want to use as managed session policies.
    The policies must exist in the same account as the role. This parameter is optional. You can provide up to 10
    managed policy ARNs. However, the plaintext that you use for both inline and managed session policies can't exceed
    2,048 characters. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service
    Namespaces in the Amazon Web Services General Reference. An Amazon Web Services conversion compresses the passed
    inline session policy, managed poli"""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """An IAM policy in JSON format that you want to use as an inline session policy. This parameter is optional.
    Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the
    intersection of the role's identity-based policy and the session policies. You can use the role's temporary
    credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You
    cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role
    that is being assumed. For more informatio"""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="DurationSeconds")
    """The duration, in seconds, of the role session. The value specified can range from 900 seconds (15 minutes) up to
    the maximum session duration set for the role. The maximum session duration setting can have a value from 1 hour to
    12 hours. If you specify a value higher than this setting or the administrator setting (whichever is lower), the
    operation fails. For example, if you specify a session duration of 12 hours, but your administrator set the maximum
    session duration to 6 hours, your operation fails. Role chaining limits your Amazon Web Services CLI or Amazon Web
    Services API role session t"""

    tags: Optional[list[StsTag]] = Field(default=UNSET, alias="Tags")
    """A list of session tags that you want to pass. Each session tag consists of a key name and an associated value.
    For more information about session tags, see Tagging Amazon Web Services STS Sessions in the IAM User Guide. This
    parameter is optional. You can pass up to 50 session tags. The plaintext session tag keys can’t exceed 128
    characters, and the values can’t exceed 256 characters. For these and additional limits, see IAM and STS Character
    Limits in the IAM User Guide. An Amazon Web Services conversion compresses the passed inline session policy, managed
    policy ARNs, and session tags into a"""

    transitive_tag_keys: Optional[list[str]] = Field(default=UNSET, alias="TransitiveTagKeys")
    """A list of keys for session tags that you want to set as transitive. If you set a tag key as transitive, the
    corresponding key and value passes to subsequent sessions in a role chain. For more information, see Chaining Roles
    with Session Tags in the IAM User Guide. This parameter is optional. The transitive status of a session tag does not
    impact its packed binary size. If you choose not to specify a transitive tag key, then no tags are passed from this
    session to any subsequent sessions."""

    external_id: Optional[str] = Field(default=UNSET, alias="ExternalId")
    """A unique identifier that might be required when you assume a role in another account. If the administrator of the
    account to which the role belongs provided you with an external ID, then provide that value in the ExternalId
    parameter. This value can be any string, such as a passphrase or account number. A cross-account role is usually set
    up to trust everyone in an account. Therefore, the administrator of the trusting account might send an external ID
    to the administrator of the trusted account. That way, only someone with the ID can assume the role, rather than
    everyone in the account. For mo"""

    serial_number: Optional[str] = Field(default=UNSET, alias="SerialNumber")
    """The identification number of the MFA device that is associated with the user who is making the AssumeRole call.
    Specify this value if the trust policy of the role being assumed includes a condition that requires MFA
    authentication. The value is either the serial number for a hardware device (such as GAHT12345678) or an Amazon
    Resource Name (ARN) for a virtual device (such as arn:aws:iam::123456789012:mfa/user). The regex used to validate
    this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces.
    You can also include underscores or any o"""

    token_code: Optional[str] = Field(default=UNSET, alias="TokenCode")
    """The value provided by the MFA device, if the trust policy of the role being assumed requires MFA. (In other
    words, if the policy includes a condition that tests for MFA). If the role being assumed requires MFA and if the
    TokenCode value is missing or expired, the AssumeRole call returns an "access denied" error. The format for this
    parameter, as described by its regex pattern, is a sequence of six numeric digits."""

    source_identity: Optional[str] = Field(default=UNSET, alias="SourceIdentity")
    """The source identity specified by the principal that is calling the AssumeRole operation. The source identity
    value persists across chained role sessions. You can require users to specify a source identity when they assume a
    role. You do this by using the sts:SourceIdentity condition key in a role trust policy. You can use source identity
    information in CloudTrail logs to determine who took actions with a role. You can use the aws:SourceIdentity
    condition key to further control access to Amazon Web Services resources based on the value of source identity. For
    more information about using source"""

    provided_contexts: Optional[list[ProvidedContext]] = Field(default=UNSET, alias="ProvidedContexts")
    """A list of previously acquired trusted context assertions in the format of a JSON array. The trusted context
    assertion is signed and encrypted by Amazon Web Services STS. The following is an example of a ProvidedContext value
    that includes a single trusted context assertion and the ARN of the context provider from which the trusted context
    assertion was generated.
    [{"ProviderArn":"arn:aws:iam::aws:contextProvider/IdentityCenter","ContextAssertion":"trusted-context-assertion"}]"""

    minimum_session_token_size: Optional[int] = Field(default=UNSET, alias="MinimumSessionTokenSize")


class ActionAssumeRoleRequestDict(TypedDict):
    action: Literal["AssumeRole"]
    version: Literal["2011-06-15"]
    role_arn: str
    role_session_name: str
    policy_arns: NotRequired[list[PolicyDescriptorTypeDict]]
    policy: NotRequired[str]
    duration_seconds: NotRequired[int]
    tags: NotRequired[list[StsTagDict]]
    transitive_tag_keys: NotRequired[list[str]]
    external_id: NotRequired[str]
    serial_number: NotRequired[str]
    token_code: NotRequired[str]
    source_identity: NotRequired[str]
    provided_contexts: NotRequired[list[ProvidedContextDict]]
    minimum_session_token_size: NotRequired[int]
