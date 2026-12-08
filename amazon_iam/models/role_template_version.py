from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.managed_by_type import ManagedByTypeOrStr
from .inline_policy import InlinePolicy, InlinePolicyDict
from .parameter_definition import ParameterDefinition, ParameterDefinitionDict
from .tag_template import TagTemplate, TagTemplateDict


class RoleTemplateVersion(SdkBaseModel):
    template_arn: Optional[str] = Field(default=UNSET, alias="TemplateArn")
    """The Amazon Resource Name (ARN) that identifies the role template. For more information about ARNs, see Amazon
    Resource Names (ARNs) in the Amazon Web Services General Reference."""

    template_name: Optional[str] = Field(default=UNSET, alias="TemplateName")
    """The friendly name that identifies the role template."""

    template_version_id: Optional[str] = Field(default=UNSET, alias="TemplateVersionId")
    """The identifier of the role template version."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the role template."""

    major_version: Optional[int] = Field(default=UNSET, alias="MajorVersion")
    """The major version number of the role template."""

    default_minor_version: Optional[int] = Field(default=UNSET, alias="DefaultMinorVersion")
    """The minor version that the service uses by default when you create a role from this template without specifying a
    minor version."""

    managed_by_type: Optional[ManagedByTypeOrStr] = Field(default=UNSET, alias="ManagedByType")
    """Indicates that the role template is managed by an Amazon Web Services service."""

    managed_by_value: Optional[str] = Field(default=UNSET, alias="ManagedByValue")
    """The identifier of the Amazon Web Services service that manages the role template."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies whether the role template is enabled. When a template is disabled, you cannot create roles from it."""

    minor_version: Optional[int] = Field(default=UNSET, alias="MinorVersion")
    """The minor version number of this role template version."""

    role_name_pattern: Optional[str] = Field(default=UNSET, alias="RoleNamePattern")
    """The pattern that is used to generate the name of a role that is created from this template. The pattern can
    include @{parameter} placeholders that are replaced with the values you supply in the ReplacementValues parameter of
    AcquireRole."""

    role_path_pattern: Optional[str] = Field(default=UNSET, alias="RolePathPattern")
    """The pattern that is used to generate the path of a role that is created from this template."""

    role_description_pattern: Optional[str] = Field(default=UNSET, alias="RoleDescriptionPattern")
    """The pattern that is used to generate the description of a role that is created from this template."""

    assume_role_policy_document_template: Optional[str] = Field(default=UNSET, alias="AssumeRolePolicyDocumentTemplate")
    """The trust policy template that grants an entity permission to assume roles that you create from this template."""

    inline_policy_templates: Optional[list[InlinePolicy]] = Field(default=UNSET, alias="InlinePolicyTemplates")
    """A list of inline policy templates that the service embeds in roles that you create from this template."""

    managed_policy_arns: Optional[list[str]] = Field(default=UNSET, alias="ManagedPolicyArns")
    """A list of the ARNs of the managed policies that the service attaches to roles that you create from this
    template."""

    permission_boundary_arn: Optional[str] = Field(default=UNSET, alias="PermissionBoundaryArn")
    """The ARN of the policy that sets the permissions boundary for roles that you create from this template. For more
    information about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    parameters_definition: Optional[list[ParameterDefinition]] = Field(default=UNSET, alias="ParametersDefinition")
    """A list of the parameters that are defined for this role template version. You supply values for these parameters
    when you create a role with AcquireRole."""

    role_tags_template: Optional[list[TagTemplate]] = Field(default=UNSET, alias="RoleTagsTemplate")
    """A list of tag templates that are applied to roles that are created from this template."""

    max_session_duration: Optional[int] = Field(default=UNSET, alias="MaxSessionDuration")
    """The maximum session duration (in seconds) for roles that are created from this template."""

    version_enabled: Optional[bool] = Field(default=UNSET, alias="VersionEnabled")
    """Specifies whether this specific minor version of the role template is enabled."""

    create_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTimestamp")
    """The date and time, in ISO 8601 date-time format, when the role template version was created."""

    update_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateTimestamp")
    """The date and time, in ISO 8601 date-time format, when the role template version was last updated."""


class RoleTemplateVersionDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    template_version_id: NotRequired[str]
    description: NotRequired[str]
    major_version: NotRequired[int]
    default_minor_version: NotRequired[int]
    managed_by_type: NotRequired[ManagedByTypeOrStr]
    managed_by_value: NotRequired[str]
    enabled: NotRequired[bool]
    minor_version: NotRequired[int]
    role_name_pattern: NotRequired[str]
    role_path_pattern: NotRequired[str]
    role_description_pattern: NotRequired[str]
    assume_role_policy_document_template: NotRequired[str]
    inline_policy_templates: NotRequired[list[InlinePolicyDict]]
    managed_policy_arns: NotRequired[list[str]]
    permission_boundary_arn: NotRequired[str]
    parameters_definition: NotRequired[list[ParameterDefinitionDict]]
    role_tags_template: NotRequired[list[TagTemplateDict]]
    max_session_duration: NotRequired[int]
    version_enabled: NotRequired[bool]
    create_timestamp: NotRequired[RFC3339DateTime]
    update_timestamp: NotRequired[RFC3339DateTime]
