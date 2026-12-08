from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .context_entry import ContextEntry, ContextEntryDict
from .policy_identifier import PolicyIdentifier, PolicyIdentifierDict


class ActionSimulatePrincipalPolicyRequest(SdkBaseModel):
    action: Literal["SimulatePrincipalPolicy"] = Field(default="SimulatePrincipalPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    policy_source_arn: str = Field(alias="PolicySourceArn")
    """The Amazon Resource Name (ARN) of a user, group, or role whose policies you want to include in the simulation. If
    you specify a user, group, or role, the simulation includes all policies that are associated with that entity. If
    you specify a user, the simulation also includes all policies that are attached to any groups the user belongs to.
    The maximum length of the policy document that you can pass in this operation, including whitespace, is listed
    below. To view the maximum character counts of a managed policy with no whitespaces, see IAM and STS character
    quotas. For more information about"""

    policy_input_list: Optional[list[str]] = Field(default=UNSET, alias="PolicyInputList")
    r"""An optional list of additional policy documents to include in the simulation. Each document is specified as a
    string containing the complete, valid JSON text of an IAM policy. The regex pattern used to validate this parameter
    is a string of characters consisting of the following: Any printable ASCII character ranging from the space
    character (\u0020) through the end of the ASCII character range The printable characters in the Basic Latin and
    Latin-1 Supplement character set (through \u00FF) The special characters tab (\u0009), line feed (\u000A), and
    carriage return (\u000D)"""

    permissions_boundary_policy_input_list: Optional[list[str]] = Field(
        default=UNSET, alias="PermissionsBoundaryPolicyInputList"
    )
    """The IAM permissions boundary policy to simulate. The permissions boundary sets the maximum permissions that the
    entity can have. You can input only one permissions boundary when you pass a policy to this operation. An IAM entity
    can only have one permissions boundary in effect at a time. For example, if a permissions boundary is attached to an
    entity and you pass in a different permissions boundary policy using this parameter, then the new permissions
    boundary policy is used for the simulation. For more information about permissions boundaries, see Permissions
    boundaries for IAM entities in th"""

    policy_exclusion_list: Optional[list[PolicyIdentifier]] = Field(default=UNSET, alias="PolicyExclusionList")
    """A list of policies to exclude from the simulation. Use this parameter to test what the simulation result would be
    if a policy were removed, without changing which policies are actually attached to the principal identified by
    PolicySourceArn. Each entry is a PolicyIdentifier that identifies one or more policies to exclude by policy type, by
    Amazon Resource Name (ARN), or by the name of an inline policy and the entity it is attached to. Syntactically
    invalid identifiers, such as malformed ARNs or wildcards in disallowed positions, cause the request to fail with an
    InvalidInput error. Syntactical"""

    action_names: list[str] = Field(alias="ActionNames")
    """A list of names of API operations to evaluate in the simulation. Each operation is evaluated for each resource.
    Each operation must include the service identifier, such as iam:CreateUser."""

    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="ResourceArns")
    """A list of ARNs of Amazon Web Services resources to include in the simulation. If this parameter is not provided,
    then the value defaults to * (all resources). Each API in the ActionNames parameter is evaluated for each resource
    in this list. The simulation determines the access result (allowed or denied) of each combination and reports it in
    the response. You can simulate resources that don't exist in your account. The simulation does not automatically
    retrieve policies for the specified resources. If you want to include a resource policy in the simulation, then you
    must include the policy as"""

    resource_policy: Optional[str] = Field(default=UNSET, alias="ResourcePolicy")
    """A resource-based policy to include in the simulation provided as a string. Each resource in the simulation is
    treated as if it had this policy attached. You can include only one resource-based policy in a simulation. The
    maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To
    view the maximum character counts of a managed policy with no whitespaces, see IAM and STS character quotas. The
    regex pattern used to validate this parameter is a string of characters consisting of the following: Any printable
    ASCII character ranging from the s"""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """An Amazon Web Services account ID that specifies the owner of any simulated resource that does not identify its
    owner in the resource ARN. Examples of resource ARNs include an S3 bucket or object. If ResourceOwner is specified,
    it is also used as the account owner of any ResourcePolicy included in the simulation. If the ResourceOwner
    parameter is not specified, then the owner of the resources and the resource policy defaults to the account of the
    identity provided in CallerArn. This parameter is required only if you specify a resource-based policy and account
    that owns the resource is differen"""

    caller_arn: Optional[str] = Field(default=UNSET, alias="CallerArn")
    """The ARN of the IAM user, group, or role that you want to specify as the simulated caller of the API operations.
    If you do not specify a CallerArn, it defaults to the ARN of the user, group, or role that you specify in
    PolicySourceArn. If you include both a PolicySourceArn (for example, arn:aws:iam::123456789012:user/David) and a
    CallerArn (for example, arn:aws:iam::123456789012:user/Bob), the result is that you simulate calling the API
    operations as Bob, as if Bob had David's policies. You can specify the ARN of an IAM user, group, or role. You
    cannot specify the ARN of an assumed role, federa"""

    context_entries: Optional[list[ContextEntry]] = Field(default=UNSET, alias="ContextEntries")
    """A list of context keys and corresponding values for the simulation to use. Whenever a context key is evaluated in
    one of the simulated IAM permissions policies, the corresponding value is supplied."""

    resource_handling_option: Optional[str] = Field(default=UNSET, alias="ResourceHandlingOption")
    """Specifies the type of simulation to run. Different API operations that support resource-based policies require
    different combinations of resources. By specifying the type of simulation to run, you enable the policy simulator to
    enforce the presence of the required resources to ensure reliable simulation results. If your simulation does not
    match one of the following scenarios, then you can omit this parameter. The following list shows each of the
    supported scenario values and the resources that you must define to run the simulation. Each of the Amazon EC2
    scenarios requires that you specify in"""

    max_items: Optional[int] = Field(default=UNSET, alias="MaxItems")
    """Use this only when paginating results to indicate the maximum number of items you want in the response. If
    additional items exist beyond the maximum you specify, the IsTruncated response element is true. If you do not
    include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when
    there are more results available. In that case, the IsTruncated response element returns true, and Marker contains a
    value to include in the subsequent call that tells the service where to continue from."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter only when paginating results and only after you receive a response indicating that the results
    are truncated. Set it to the value of the Marker element in the response that you received to indicate where the
    next call should start."""


class ActionSimulatePrincipalPolicyRequestDict(TypedDict):
    action: Literal["SimulatePrincipalPolicy"]
    version: Literal["2010-05-08"]
    policy_source_arn: str
    policy_input_list: NotRequired[list[str]]
    permissions_boundary_policy_input_list: NotRequired[list[str]]
    policy_exclusion_list: NotRequired[list[PolicyIdentifierDict]]
    action_names: list[str]
    resource_arns: NotRequired[list[str]]
    resource_policy: NotRequired[str]
    resource_owner: NotRequired[str]
    caller_arn: NotRequired[str]
    context_entries: NotRequired[list[ContextEntryDict]]
    resource_handling_option: NotRequired[str]
    max_items: NotRequired[int]
    marker: NotRequired[str]
