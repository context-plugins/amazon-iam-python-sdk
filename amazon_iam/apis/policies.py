from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.attach_role_policy_error import AttachRolePolicyErrorBody, attach_role_policy_error_mapper
from ..errors.attach_user_policy_error import AttachUserPolicyErrorBody, attach_user_policy_error_mapper
from ..errors.create_policy_error import CreatePolicyErrorBody, create_policy_error_mapper
from ..errors.delete_policy_error import DeletePolicyErrorBody, delete_policy_error_mapper
from ..errors.detach_role_policy_error import DetachRolePolicyErrorBody, detach_role_policy_error_mapper
from ..errors.detach_user_policy_error import DetachUserPolicyErrorBody, detach_user_policy_error_mapper
from ..errors.get_policy_error import GetPolicyErrorBody, get_policy_error_mapper
from ..errors.list_policies_error import ListPoliciesErrorBody, list_policies_error_mapper
from ..errors.tag_policy_error import TagPolicyErrorBody, tag_policy_error_mapper
from ..errors.untag_policy_error import UntagPolicyErrorBody, untag_policy_error_mapper
from ..models.action_attach_role_policy_request import ActionAttachRolePolicyRequest, ActionAttachRolePolicyRequestDict
from ..models.action_attach_user_policy_request import ActionAttachUserPolicyRequest, ActionAttachUserPolicyRequestDict
from ..models.action_create_policy_request import ActionCreatePolicyRequest, ActionCreatePolicyRequestDict
from ..models.action_delete_policy_request import ActionDeletePolicyRequest, ActionDeletePolicyRequestDict
from ..models.action_detach_role_policy_request import ActionDetachRolePolicyRequest, ActionDetachRolePolicyRequestDict
from ..models.action_detach_user_policy_request import ActionDetachUserPolicyRequest, ActionDetachUserPolicyRequestDict
from ..models.action_get_policy_request import ActionGetPolicyRequest, ActionGetPolicyRequestDict
from ..models.action_list_policies_request import ActionListPoliciesRequest, ActionListPoliciesRequestDict
from ..models.action_tag_policy_request import ActionTagPolicyRequest, ActionTagPolicyRequestDict
from ..models.action_untag_policy_request import ActionUntagPolicyRequest, ActionUntagPolicyRequestDict
from ..server.server import Server


class Policies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PoliciesWithRawResponse(client, server, auth)

    def attach_role_policy(
        self,
        body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified managed policy to the specified IAM role. When you attach a managed policy to a role,
        the managed policy becomes part of the role's permission (access) policy. You cannot use a managed policy as the
        role's trust policy. The role's trust policy is created at the same time as the role, using CreateRole . You can
        update a role's trust policy using UpdateAssumerolePolicy . Use this operation to attach a managed policy to a
        role. To embed an inline policy in a role, use PutRolePolicy . For more information about policies, see Managed
        policies and inline policies in the IAM User Guide. As a best practice, you can validate your IAM policies. To
        learn more, see Validating IAM policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException; UnmodifiableEntityException
                LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_role_policy(body, request_options=request_options))

    def attach_user_policy(
        self,
        body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified managed policy to the specified user. You use this operation to attach a managed
        policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate
        your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_user_policy(body, request_options=request_options))

    def create_policy(
        self,
        body: ActionCreatePolicyRequest | ActionCreatePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new managed policy for your Amazon Web Services account. This operation creates a policy version
        with a version identifier of v1 and sets v1 as the policy's default version. For more information about policy
        versions, see Versioning for managed policies in the IAM User Guide. As a best practice, you can validate your
        IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        managed policies in general, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException; MalformedPolicyDocumentException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_policy(body, request_options=request_options))

    def delete_policy(
        self,
        body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified managed policy. Before you can delete a managed policy, you must first detach the
        policy from all users, groups, and roles that it is attached to. In addition, you must delete all the policy's
        versions. The following steps describe the process for deleting a managed policy: Detach the policy from all
        users, groups, and roles that the policy is attached to, using DetachUserPolicy, DetachGroupPolicy, or
        DetachRolePolicy. To list all the users, groups, and roles that a policy is attached to, use
        ListEntitiesForPolicy. Delete all versions of the policy using DeletePolicyVersion. To list the policy's
        versions, use ListPolicyVersions. You cannot use DeletePolicyVersion to delete the version that is marked as the
        default version. You delete the policy's default version in the next step of the process. Delete the policy
        (this automatically deletes the policy's default version) using this operation. For information about managed
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_policy(body, request_options=request_options))

    def detach_role_policy(
        self,
        body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified managed policy from the specified role. A role can also have inline policies embedded
        with it. To delete an inline policy, use DeleteRolePolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; UnmodifiableEntityException LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_role_policy(body, request_options=request_options))

    def detach_user_policy(
        self,
        body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified managed policy from the specified user. A user can also have inline policies embedded
        with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_user_policy(body, request_options=request_options))

    def get_policy(
        self,
        body: ActionGetPolicyRequest | ActionGetPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified managed policy, including the policy's default version and the
        total number of IAM users, groups, and roles to which the policy is attached. To retrieve the list of the
        specific users, groups, and roles that the policy is attached to, use ListEntitiesForPolicy. This operation
        returns metadata about the policy. To retrieve the actual policy document for a specific version of the policy,
        use GetPolicyVersion. This operation retrieves information about managed policies. To retrieve information about
        an inline policy that is embedded with an IAM user, group, or role, use GetUserPolicy, GetGroupPolicy, or
        GetRolePolicy. For more information about policies, see Managed policies and inline policies in the IAM User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_policy(body, request_options=request_options))

    def list_policies(
        self,
        body: ActionListPoliciesRequest | ActionListPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the managed policies that are available in your Amazon Web Services account, including your own
        customer-defined managed policies and all Amazon Web Services managed policies. You can filter the list of
        policies that is returned using the optional OnlyAttached, Scope, and PathPrefix parameters. For example, to
        list only the customer managed policies in your Amazon Web Services account, set Scope to Local. To list only
        Amazon Web Services managed policies, set Scope to AWS. You can paginate the results using the MaxItems and
        Marker parameters. For more information about managed policies, see Managed policies and inline policies in the
        IAM User Guide. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for a customer manged policy, see GetPolicy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_policies(body, request_options=request_options))

    def tag_policy(
        self,
        body: ActionTagPolicyRequest | ActionTagPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM customer managed policy. If a tag with the same key name already exists, then
        that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning
        tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to
        resources to aid in organization and search. For example, you could search for all resources with the key name
        Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only an IAM customer managed policy that has a specified tag attached. For examples of
        policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide.
        If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request
        fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IAM
        User Guide. Amazon Web Services always interprets the tag Value as a single string. If you need to store

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_policy(body, request_options=request_options))

    def untag_policy(
        self,
        body: ActionUntagPolicyRequest | ActionUntagPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the customer managed policy. For more information about tagging, see Tagging
        IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> PoliciesWithRawResponse:
        return self._with_raw_response


class AsyncPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPoliciesWithRawResponse(client, server, auth)

    async def attach_role_policy(
        self,
        body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified managed policy to the specified IAM role. When you attach a managed policy to a role,
        the managed policy becomes part of the role's permission (access) policy. You cannot use a managed policy as the
        role's trust policy. The role's trust policy is created at the same time as the role, using CreateRole . You can
        update a role's trust policy using UpdateAssumerolePolicy . Use this operation to attach a managed policy to a
        role. To embed an inline policy in a role, use PutRolePolicy . For more information about policies, see Managed
        policies and inline policies in the IAM User Guide. As a best practice, you can validate your IAM policies. To
        learn more, see Validating IAM policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException; UnmodifiableEntityException
                LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_role_policy(body, request_options=request_options))

    async def attach_user_policy(
        self,
        body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified managed policy to the specified user. You use this operation to attach a managed
        policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate
        your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_user_policy(body, request_options=request_options))

    async def create_policy(
        self,
        body: ActionCreatePolicyRequest | ActionCreatePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new managed policy for your Amazon Web Services account. This operation creates a policy version
        with a version identifier of v1 and sets v1 as the policy's default version. For more information about policy
        versions, see Versioning for managed policies in the IAM User Guide. As a best practice, you can validate your
        IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        managed policies in general, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException; MalformedPolicyDocumentException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_policy(body, request_options=request_options))

    async def delete_policy(
        self,
        body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified managed policy. Before you can delete a managed policy, you must first detach the
        policy from all users, groups, and roles that it is attached to. In addition, you must delete all the policy's
        versions. The following steps describe the process for deleting a managed policy: Detach the policy from all
        users, groups, and roles that the policy is attached to, using DetachUserPolicy, DetachGroupPolicy, or
        DetachRolePolicy. To list all the users, groups, and roles that a policy is attached to, use
        ListEntitiesForPolicy. Delete all versions of the policy using DeletePolicyVersion. To list the policy's
        versions, use ListPolicyVersions. You cannot use DeletePolicyVersion to delete the version that is marked as the
        default version. You delete the policy's default version in the next step of the process. Delete the policy
        (this automatically deletes the policy's default version) using this operation. For information about managed
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_policy(body, request_options=request_options))

    async def detach_role_policy(
        self,
        body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified managed policy from the specified role. A role can also have inline policies embedded
        with it. To delete an inline policy, use DeleteRolePolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; UnmodifiableEntityException LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_role_policy(body, request_options=request_options))

    async def detach_user_policy(
        self,
        body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified managed policy from the specified user. A user can also have inline policies embedded
        with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_user_policy(body, request_options=request_options))

    async def get_policy(
        self,
        body: ActionGetPolicyRequest | ActionGetPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified managed policy, including the policy's default version and the
        total number of IAM users, groups, and roles to which the policy is attached. To retrieve the list of the
        specific users, groups, and roles that the policy is attached to, use ListEntitiesForPolicy. This operation
        returns metadata about the policy. To retrieve the actual policy document for a specific version of the policy,
        use GetPolicyVersion. This operation retrieves information about managed policies. To retrieve information about
        an inline policy that is embedded with an IAM user, group, or role, use GetUserPolicy, GetGroupPolicy, or
        GetRolePolicy. For more information about policies, see Managed policies and inline policies in the IAM User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_policy(body, request_options=request_options))

    async def list_policies(
        self,
        body: ActionListPoliciesRequest | ActionListPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the managed policies that are available in your Amazon Web Services account, including your own
        customer-defined managed policies and all Amazon Web Services managed policies. You can filter the list of
        policies that is returned using the optional OnlyAttached, Scope, and PathPrefix parameters. For example, to
        list only the customer managed policies in your Amazon Web Services account, set Scope to Local. To list only
        Amazon Web Services managed policies, set Scope to AWS. You can paginate the results using the MaxItems and
        Marker parameters. For more information about managed policies, see Managed policies and inline policies in the
        IAM User Guide. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for a customer manged policy, see GetPolicy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_policies(body, request_options=request_options))

    async def tag_policy(
        self,
        body: ActionTagPolicyRequest | ActionTagPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM customer managed policy. If a tag with the same key name already exists, then
        that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning
        tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to
        resources to aid in organization and search. For example, you could search for all resources with the key name
        Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only an IAM customer managed policy that has a specified tag attached. For examples of
        policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide.
        If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request
        fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IAM
        User Guide. Amazon Web Services always interprets the tag Value as a single string. If you need to store

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_policy(body, request_options=request_options))

    async def untag_policy(
        self,
        body: ActionUntagPolicyRequest | ActionUntagPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the customer managed policy. For more information about tagging, see Tagging
        IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPoliciesWithRawResponse:
        return self._with_raw_response


class PoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_role_policy(
        self,
        body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachRolePolicyErrorBody]:
        """Attaches the specified managed policy to the specified IAM role. When you attach a managed policy to a role,
        the managed policy becomes part of the role's permission (access) policy. You cannot use a managed policy as the
        role's trust policy. The role's trust policy is created at the same time as the role, using CreateRole . You can
        update a role's trust policy using UpdateAssumerolePolicy . Use this operation to attach a managed policy to a
        role. To embed an inline policy in a role, use PutRolePolicy . For more information about policies, see Managed
        policies and inline policies in the IAM User Guide. As a best practice, you can validate your IAM policies. To
        learn more, see Validating IAM policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_role_policy_error_mapper,
            request_options=request_options,
        )

    def attach_user_policy(
        self,
        body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachUserPolicyErrorBody]:
        """Attaches the specified managed policy to the specified user. You use this operation to attach a managed
        policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate
        your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_user_policy_error_mapper,
            request_options=request_options,
        )

    def create_policy(
        self,
        body: ActionCreatePolicyRequest | ActionCreatePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePolicyErrorBody]:
        """Creates a new managed policy for your Amazon Web Services account. This operation creates a policy version
        with a version identifier of v1 and sets v1 as the policy's default version. For more information about policy
        versions, see Versioning for managed policies in the IAM User Guide. As a best practice, you can validate your
        IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        managed policies in general, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreatePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreatePolicyRequest | ActionCreatePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_policy_error_mapper,
            request_options=request_options,
        )

    def delete_policy(
        self,
        body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePolicyErrorBody]:
        """Deletes the specified managed policy. Before you can delete a managed policy, you must first detach the
        policy from all users, groups, and roles that it is attached to. In addition, you must delete all the policy's
        versions. The following steps describe the process for deleting a managed policy: Detach the policy from all
        users, groups, and roles that the policy is attached to, using DetachUserPolicy, DetachGroupPolicy, or
        DetachRolePolicy. To list all the users, groups, and roles that a policy is attached to, use
        ListEntitiesForPolicy. Delete all versions of the policy using DeletePolicyVersion. To list the policy's
        versions, use ListPolicyVersions. You cannot use DeletePolicyVersion to delete the version that is marked as the
        default version. You delete the policy's default version in the next step of the process. Delete the policy
        (this automatically deletes the policy's default version) using this operation. For information about managed
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeletePolicyRequest | ActionDeletePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    def detach_role_policy(
        self,
        body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachRolePolicyErrorBody]:
        """Removes the specified managed policy from the specified role. A role can also have inline policies embedded
        with it. To delete an inline policy, use DeleteRolePolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_role_policy_error_mapper,
            request_options=request_options,
        )

    def detach_user_policy(
        self,
        body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachUserPolicyErrorBody]:
        """Removes the specified managed policy from the specified user. A user can also have inline policies embedded
        with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_user_policy_error_mapper,
            request_options=request_options,
        )

    def get_policy(
        self,
        body: ActionGetPolicyRequest | ActionGetPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPolicyErrorBody]:
        """Retrieves information about the specified managed policy, including the policy's default version and the
        total number of IAM users, groups, and roles to which the policy is attached. To retrieve the list of the
        specific users, groups, and roles that the policy is attached to, use ListEntitiesForPolicy. This operation
        returns metadata about the policy. To retrieve the actual policy document for a specific version of the policy,
        use GetPolicyVersion. This operation retrieves information about managed policies. To retrieve information about
        an inline policy that is embedded with an IAM user, group, or role, use GetUserPolicy, GetGroupPolicy, or
        GetRolePolicy. For more information about policies, see Managed policies and inline policies in the IAM User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetPolicyRequest | ActionGetPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    def list_policies(
        self,
        body: ActionListPoliciesRequest | ActionListPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPoliciesErrorBody]:
        """Lists all the managed policies that are available in your Amazon Web Services account, including your own
        customer-defined managed policies and all Amazon Web Services managed policies. You can filter the list of
        policies that is returned using the optional OnlyAttached, Scope, and PathPrefix parameters. For example, to
        list only the customer managed policies in your Amazon Web Services account, set Scope to Local. To list only
        Amazon Web Services managed policies, set Scope to AWS. You can paginate the results using the MaxItems and
        Marker parameters. For more information about managed policies, see Managed policies and inline policies in the
        IAM User Guide. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for a customer manged policy, see GetPolicy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListPoliciesRequest | ActionListPoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_policies_error_mapper,
            request_options=request_options,
        )

    def tag_policy(
        self,
        body: ActionTagPolicyRequest | ActionTagPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagPolicyErrorBody]:
        """Adds one or more tags to an IAM customer managed policy. If a tag with the same key name already exists, then
        that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning
        tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to
        resources to aid in organization and search. For example, you could search for all resources with the key name
        Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only an IAM customer managed policy that has a specified tag attached. For examples of
        policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide.
        If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request
        fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IAM
        User Guide. Amazon Web Services always interprets the tag Value as a single string. If you need to store

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagPolicyRequest | ActionTagPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_policy_error_mapper,
            request_options=request_options,
        )

    def untag_policy(
        self,
        body: ActionUntagPolicyRequest | ActionUntagPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagPolicyErrorBody]:
        """Removes the specified tags from the customer managed policy. For more information about tagging, see Tagging
        IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagPolicyRequest | ActionUntagPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_role_policy(
        self,
        body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachRolePolicyErrorBody]:
        """Attaches the specified managed policy to the specified IAM role. When you attach a managed policy to a role,
        the managed policy becomes part of the role's permission (access) policy. You cannot use a managed policy as the
        role's trust policy. The role's trust policy is created at the same time as the role, using CreateRole . You can
        update a role's trust policy using UpdateAssumerolePolicy . Use this operation to attach a managed policy to a
        role. To embed an inline policy in a role, use PutRolePolicy . For more information about policies, see Managed
        policies and inline policies in the IAM User Guide. As a best practice, you can validate your IAM policies. To
        learn more, see Validating IAM policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_role_policy_error_mapper,
            request_options=request_options,
        )

    async def attach_user_policy(
        self,
        body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachUserPolicyErrorBody]:
        """Attaches the specified managed policy to the specified user. You use this operation to attach a managed
        policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate
        your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_user_policy_error_mapper,
            request_options=request_options,
        )

    async def create_policy(
        self,
        body: ActionCreatePolicyRequest | ActionCreatePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePolicyErrorBody]:
        """Creates a new managed policy for your Amazon Web Services account. This operation creates a policy version
        with a version identifier of v1 and sets v1 as the policy's default version. For more information about policy
        versions, see Versioning for managed policies in the IAM User Guide. As a best practice, you can validate your
        IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        managed policies in general, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreatePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreatePolicyRequest | ActionCreatePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_policy(
        self,
        body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePolicyErrorBody]:
        """Deletes the specified managed policy. Before you can delete a managed policy, you must first detach the
        policy from all users, groups, and roles that it is attached to. In addition, you must delete all the policy's
        versions. The following steps describe the process for deleting a managed policy: Detach the policy from all
        users, groups, and roles that the policy is attached to, using DetachUserPolicy, DetachGroupPolicy, or
        DetachRolePolicy. To list all the users, groups, and roles that a policy is attached to, use
        ListEntitiesForPolicy. Delete all versions of the policy using DeletePolicyVersion. To list the policy's
        versions, use ListPolicyVersions. You cannot use DeletePolicyVersion to delete the version that is marked as the
        default version. You delete the policy's default version in the next step of the process. Delete the policy
        (this automatically deletes the policy's default version) using this operation. For information about managed
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeletePolicyRequest | ActionDeletePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    async def detach_role_policy(
        self,
        body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachRolePolicyErrorBody]:
        """Removes the specified managed policy from the specified role. A role can also have inline policies embedded
        with it. To delete an inline policy, use DeleteRolePolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_role_policy_error_mapper,
            request_options=request_options,
        )

    async def detach_user_policy(
        self,
        body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachUserPolicyErrorBody]:
        """Removes the specified managed policy from the specified user. A user can also have inline policies embedded
        with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_user_policy_error_mapper,
            request_options=request_options,
        )

    async def get_policy(
        self,
        body: ActionGetPolicyRequest | ActionGetPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPolicyErrorBody]:
        """Retrieves information about the specified managed policy, including the policy's default version and the
        total number of IAM users, groups, and roles to which the policy is attached. To retrieve the list of the
        specific users, groups, and roles that the policy is attached to, use ListEntitiesForPolicy. This operation
        returns metadata about the policy. To retrieve the actual policy document for a specific version of the policy,
        use GetPolicyVersion. This operation retrieves information about managed policies. To retrieve information about
        an inline policy that is embedded with an IAM user, group, or role, use GetUserPolicy, GetGroupPolicy, or
        GetRolePolicy. For more information about policies, see Managed policies and inline policies in the IAM User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetPolicyRequest | ActionGetPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    async def list_policies(
        self,
        body: ActionListPoliciesRequest | ActionListPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPoliciesErrorBody]:
        """Lists all the managed policies that are available in your Amazon Web Services account, including your own
        customer-defined managed policies and all Amazon Web Services managed policies. You can filter the list of
        policies that is returned using the optional OnlyAttached, Scope, and PathPrefix parameters. For example, to
        list only the customer managed policies in your Amazon Web Services account, set Scope to Local. To list only
        Amazon Web Services managed policies, set Scope to AWS. You can paginate the results using the MaxItems and
        Marker parameters. For more information about managed policies, see Managed policies and inline policies in the
        IAM User Guide. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for a customer manged policy, see GetPolicy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListPoliciesRequest | ActionListPoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_policies_error_mapper,
            request_options=request_options,
        )

    async def tag_policy(
        self,
        body: ActionTagPolicyRequest | ActionTagPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagPolicyErrorBody]:
        """Adds one or more tags to an IAM customer managed policy. If a tag with the same key name already exists, then
        that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning
        tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to
        resources to aid in organization and search. For example, you could search for all resources with the key name
        Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only an IAM customer managed policy that has a specified tag attached. For examples of
        policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide.
        If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request
        fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IAM
        User Guide. Amazon Web Services always interprets the tag Value as a single string. If you need to store

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagPolicyRequest | ActionTagPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_policy_error_mapper,
            request_options=request_options,
        )

    async def untag_policy(
        self,
        body: ActionUntagPolicyRequest | ActionUntagPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagPolicyErrorBody]:
        """Removes the specified tags from the customer managed policy. For more information about tagging, see Tagging
        IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagPolicyRequest | ActionUntagPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_policy_error_mapper,
            request_options=request_options,
        )
