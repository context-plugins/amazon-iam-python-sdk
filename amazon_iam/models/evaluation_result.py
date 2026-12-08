from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.eval_decision import EvalDecisionOrStr
from .enums.eval_decision_details import EvalDecisionDetailsOrStr
from .organizations_decision_detail import OrganizationsDecisionDetail, OrganizationsDecisionDetailDict
from .permissions_boundary_decision_detail import (
    PermissionsBoundaryDecisionDetail,
    PermissionsBoundaryDecisionDetailDict,
)
from .resource_specific_result import ResourceSpecificResult, ResourceSpecificResultDict
from .statement import Statement, StatementDict


class EvaluationResult(SdkBaseModel):
    eval_action_name: str = Field(alias="EvalActionName")
    """The name of the API operation tested on the indicated resource."""

    eval_resource_name: Optional[str] = Field(default=UNSET, alias="EvalResourceName")
    """The ARN template for the simulated resource type (for example, arn:${Partition}:s3:::${BucketName}/${KeyName}),
    or * if no ARN format is defined for the action. This is not a specific customer-provided resource ARN. To find the
    decision for a specific resource, use ResourceSpecificResults. If you previously relied on EvalResourceName to
    identify which specific resource a result applies to, you must now use the EvalResourceName field within individual
    entries in ResourceSpecificResults instead."""

    eval_decision: EvalDecisionOrStr = Field(alias="EvalDecision")
    """The result of the simulation."""

    matched_statements: Optional[list[Statement]] = Field(default=UNSET, alias="MatchedStatements")
    """A list of the statements in the input policies that determine the result for this scenario. Remember that even if
    multiple statements allow the operation on the resource, if only one statement denies that operation, then the
    explicit deny overrides any allow. In addition, the deny statement is the only entry included in the result. In the
    top-level result, this field contains the union of matched statements across all requested resources. Only
    statements that contributed to the reported decision are included. For per-resource matched statements, see
    ResourceSpecificResults. This field doesn't"""

    missing_context_values: Optional[list[str]] = Field(default=UNSET, alias="MissingContextValues")
    """A list of context keys that are required by the included input policies but that were not provided by one of the
    input parameters. This list is used when the resource in a simulation is "*", either explicitly, or when the
    ResourceArns parameter blank. If you include a list of resources, then any missing context values are instead
    included under the ResourceSpecificResults section. To discover the context keys used by a set of policies, you can
    call GetContextKeysForCustomPolicy or GetContextKeysForPrincipalPolicy. In the top-level result, this field contains
    the deduplicated set of missing con"""

    organizations_decision_detail: Optional[OrganizationsDecisionDetail] = Field(
        default=UNSET, alias="OrganizationsDecisionDetail"
    )
    permissions_boundary_decision_detail: Optional[PermissionsBoundaryDecisionDetail] = Field(
        default=UNSET, alias="PermissionsBoundaryDecisionDetail"
    )
    eval_decision_details: Optional[dict[str, EvalDecisionDetailsOrStr]] = Field(
        default=UNSET, alias="EvalDecisionDetails"
    )
    """Additional details about the results of the cross-account evaluation decision. This parameter is populated for
    only cross-account simulations. It contains a brief summary of how each policy type contributes to the final
    evaluation decision. In the top-level result, this map reports the most restrictive decision per policy type across
    all requested resources. If the simulation evaluates policies within the same account and includes a resource ARN,
    then the parameter is present but the response is empty. If the simulation evaluates policies within the same
    account and specifies all resources (*)"""

    resource_specific_results: Optional[list[ResourceSpecificResult]] = Field(
        default=UNSET, alias="ResourceSpecificResults"
    )
    """The individual results of the simulation of the API operation specified in EvalActionName on each resource."""


class EvaluationResultDict(TypedDict):
    eval_action_name: str
    eval_resource_name: NotRequired[str]
    eval_decision: EvalDecisionOrStr
    matched_statements: NotRequired[list[StatementDict]]
    missing_context_values: NotRequired[list[str]]
    organizations_decision_detail: NotRequired[OrganizationsDecisionDetailDict]
    permissions_boundary_decision_detail: NotRequired[PermissionsBoundaryDecisionDetailDict]
    eval_decision_details: NotRequired[dict[str, EvalDecisionDetailsOrStr]]
    resource_specific_results: NotRequired[list[ResourceSpecificResultDict]]
