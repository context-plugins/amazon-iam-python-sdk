from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.eval_decision_details import EvalDecisionDetailsOrStr
from .enums.eval_resource_decision import EvalResourceDecisionOrStr
from .permissions_boundary_decision_detail import (
    PermissionsBoundaryDecisionDetail,
    PermissionsBoundaryDecisionDetailDict,
)
from .statement import Statement, StatementDict


class ResourceSpecificResult(SdkBaseModel):
    eval_resource_name: str = Field(alias="EvalResourceName")
    """The name of the simulated resource, in Amazon Resource Name (ARN) format."""

    eval_resource_decision: EvalResourceDecisionOrStr = Field(alias="EvalResourceDecision")
    """The result of the simulation of the simulated API operation on the resource specified in EvalResourceName."""

    matched_statements: Optional[list[Statement]] = Field(default=UNSET, alias="MatchedStatements")
    """A list of the statements in the input policies that determine the result for this part of the simulation.
    Remember that even if multiple statements allow the operation on the resource, if any statement denies that
    operation, then the explicit deny overrides any allow. In addition, the deny statement is the only entry included in
    the result."""

    missing_context_values: Optional[list[str]] = Field(default=UNSET, alias="MissingContextValues")
    """A list of context keys that are required by the included input policies but that were not provided by one of the
    input parameters. This list is used when a list of ARNs is included in the ResourceArns parameter instead of "*". If
    you do not specify individual resources, by setting ResourceArns to "*" or by not including the ResourceArns
    parameter, then any missing context values are instead included under the EvaluationResults section. To discover the
    context keys used by a set of policies, you can call GetContextKeysForCustomPolicy or
    GetContextKeysForPrincipalPolicy."""

    eval_decision_details: Optional[dict[str, EvalDecisionDetailsOrStr]] = Field(
        default=UNSET, alias="EvalDecisionDetails"
    )
    """Additional details about the results of the evaluation decision on a single resource. This parameter is returned
    only for cross-account simulations. This parameter explains how each policy type contributes to the
    resource-specific evaluation decision."""

    permissions_boundary_decision_detail: Optional[PermissionsBoundaryDecisionDetail] = Field(
        default=UNSET, alias="PermissionsBoundaryDecisionDetail"
    )


class ResourceSpecificResultDict(TypedDict):
    eval_resource_name: str
    eval_resource_decision: EvalResourceDecisionOrStr
    matched_statements: NotRequired[list[StatementDict]]
    missing_context_values: NotRequired[list[str]]
    eval_decision_details: NotRequired[dict[str, EvalDecisionDetailsOrStr]]
    permissions_boundary_decision_detail: NotRequired[PermissionsBoundaryDecisionDetailDict]
