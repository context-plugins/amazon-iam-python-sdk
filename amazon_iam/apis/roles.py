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
from ..errors.add_role_to_instance_profile_error import (
    AddRoleToInstanceProfileErrorBody,
    add_role_to_instance_profile_error_mapper,
)
from ..errors.assume_role2_error import AssumeRole2ErrorBody, assume_role2_error_mapper
from ..errors.create_role_error import CreateRoleErrorBody, create_role_error_mapper
from ..errors.delete_role_error import DeleteRoleErrorBody, delete_role_error_mapper
from ..errors.get_role_error import GetRoleErrorBody, get_role_error_mapper
from ..errors.list_roles_error import ListRolesErrorBody, list_roles_error_mapper
from ..errors.remove_role_from_instance_profile_error import (
    RemoveRoleFromInstanceProfileErrorBody,
    remove_role_from_instance_profile_error_mapper,
)
from ..errors.tag_role_error import TagRoleErrorBody, tag_role_error_mapper
from ..errors.untag_role_error import UntagRoleErrorBody, untag_role_error_mapper
from ..errors.update_role_error import UpdateRoleErrorBody, update_role_error_mapper
from ..models.action_add_role_to_instance_profile_request import (
    ActionAddRoleToInstanceProfileRequest,
    ActionAddRoleToInstanceProfileRequestDict,
)
from ..models.action_assume_role_request import ActionAssumeRoleRequest, ActionAssumeRoleRequestDict
from ..models.action_create_role_request import ActionCreateRoleRequest, ActionCreateRoleRequestDict
from ..models.action_delete_role_request import ActionDeleteRoleRequest, ActionDeleteRoleRequestDict
from ..models.action_get_role_request import ActionGetRoleRequest, ActionGetRoleRequestDict
from ..models.action_list_roles_request import ActionListRolesRequest, ActionListRolesRequestDict
from ..models.action_remove_role_from_instance_profile_request import (
    ActionRemoveRoleFromInstanceProfileRequest,
    ActionRemoveRoleFromInstanceProfileRequestDict,
)
from ..models.action_tag_role_request import ActionTagRoleRequest, ActionTagRoleRequestDict
from ..models.action_untag_role_request import ActionUntagRoleRequest, ActionUntagRoleRequestDict
from ..models.action_update_role_request import ActionUpdateRoleRequest, ActionUpdateRoleRequestDict
from ..server.server import Server


class Roles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RolesWithRawResponse(client, server, auth)

    def add_role_to_instance_profile(
        self,
        body: ActionAddRoleToInstanceProfileRequest | ActionAddRoleToInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified IAM role to the specified instance profile. An instance profile can contain only one role,
        and this quota cannot be increased. You can remove the existing role and then add a different role to an
        instance profile. You must then wait for the change to appear across all of Amazon Web Services because of
        eventual consistency. To force the change, you must disassociate the instance profile and then associate the
        instance profile, or you can stop your instance and then restart it. The caller of this operation must be
        granted the PassRole permission on the IAM role by a permissions policy. When using the
        iam:AssociatedResourceArn condition in a policy to restrict the PassRole IAM action, special considerations
        apply if the policy is intended to define access for the AddRoleToInstanceProfile action. In this case, you
        cannot specify a Region or instance ID in the EC2 instance ARN. The ARN value must be
        arn:aws:ec2:*:CallerAccountId:instance/*. Using any other ARN value may lead to unexpected evaluation results.
        For more information about roles, see IAM roles in the IAM User Guide. For more information about instance
        profiles, see Using instance profiles in the IAM User G

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException ServiceFailureException
                UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_role_to_instance_profile(body, request_options=request_options))

    def assume_role2(
        self,
        body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary security credentials that you can use to access Amazon Web Services resources.
        These temporary credentials consist of an access key ID, a secret access key, and a security token. Typically,
        you use AssumeRole within your account or for cross-account access. For a comparison of AssumeRole with other
        API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS
        credentials in the IAM User Guide. Permissions The temporary security credentials created by AssumeRole can be
        used to make API calls to any Amazon Web Services service with the following exception: You cannot call the
        Amazon Web Services STS GetFederationToken or GetSessionToken API operations. (Optional) You can pass inline or
        managed session policies to this operation. You can pass a single JSON policy document to use as an inline
        session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed
        session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048
        characters. Passing policies to this operation returns new temporary credentials. The resulting session's

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTokenException; MalformedPolicyDocumentException; PackedPolicyTooLargeException
                RegionDisabledException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.assume_role2(body, request_options=request_options))

    def create_role(
        self,
        body: ActionCreateRoleRequest | ActionCreateRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new role for your Amazon Web Services account. For more information about roles, see IAM roles in
        the IAM User Guide. For information about quotas for role names and the number of roles you can create, see IAM
        and STS quotas in the IAM User Guide.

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
        return unwrap(self._with_raw_response.create_role(body, request_options=request_options))

    def delete_role(
        self,
        body: ActionDeleteRoleRequest | ActionDeleteRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified role. Unlike the Amazon Web Services Management Console, when you delete a role
        programmatically, you must delete the items attached to the role manually, or the deletion fails. For more
        information, see Deleting an IAM role. Before attempting to delete a role, remove the following attached items:
        Inline policies (DeleteRolePolicy) Attached managed policies (DetachRolePolicy) Instance profile
        (RemoveRoleFromInstanceProfile) Optional – Delete instance profile after detaching from role for resource clean
        up (DeleteInstanceProfile) Make sure that you do not have any Amazon EC2 instances running with the role you are
        about to delete. Deleting a role or instance profile that is associated with a running instance will break any
        applications running on the instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; DeleteConflictException; LimitExceededException
                NoSuchEntityException ServiceFailureException UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_role(body, request_options=request_options))

    def get_role(
        self,
        body: ActionGetRoleRequest | ActionGetRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified role, including the role's path, GUID, ARN, and the role's trust
        policy that grants permission to assume the role. For more information about roles, see IAM roles in the IAM
        User Guide. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL
        decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the
        decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar
        functionality, and some SDKs do this decoding automatically.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_role(body, request_options=request_options))

    def list_roles(
        self,
        body: ActionListRolesRequest | ActionListRolesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM roles that have the specified path prefix. If there are none, the operation returns an empty
        list. For more information about roles, see IAM roles in the IAM User Guide. IAM resource-listing operations
        return a subset of the available attributes for the resource. This operation does not return the following
        attributes, even though they are an attribute of the returned object: PermissionsBoundary RoleLastUsed Tags To
        view all of the information for a role, see GetRole. You can paginate the results using the MaxItems and Marker
        parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_roles(body, request_options=request_options))

    def remove_role_from_instance_profile(
        self,
        body: ActionRemoveRoleFromInstanceProfileRequest | ActionRemoveRoleFromInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified IAM role from the specified Amazon EC2 instance profile. Make sure that you do not have
        any Amazon EC2 instances running with the role you are about to remove from the instance profile. Removing a
        role from an instance profile that is associated with a running instance might break any applications running on
        the instance. For more information about roles, see IAM roles in the IAM User Guide. For more information about
        instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException UnmodifiableEntityException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_role_from_instance_profile(body, request_options=request_options))

    def tag_role(
        self,
        body: ActionTagRoleRequest | ActionTagRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM role. The role can be a regular role or a service-linked role. If a tag with
        the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name
        and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping
        and discovery - Attach tags to resources to aid in organization and search. For example, you could search for
        all resources with the key name Project and the value MyImportantProject. Or search for all resources with the
        key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based
        policies. You can use tags to restrict access to only an IAM role that has a specified tag attached. You can
        also restrict access to only those resources that have a certain tag attached. For examples of policies that
        show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation
        - Use tags to help track which individuals and teams are using which Amazon Web Services resources. If any one
        of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire req

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_role(body, request_options=request_options))

    def untag_role(
        self,
        body: ActionUntagRoleRequest | ActionUntagRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the role. For more information about tagging, see Tagging IAM resources in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException NoSuchEntityException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.untag_role(body, request_options=request_options))

    def update_role(
        self,
        body: ActionUpdateRoleRequest | ActionUpdateRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the description or maximum session duration setting of a role.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException UnmodifiableEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_role(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RolesWithRawResponse:
        return self._with_raw_response


class AsyncRoles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRolesWithRawResponse(client, server, auth)

    async def add_role_to_instance_profile(
        self,
        body: ActionAddRoleToInstanceProfileRequest | ActionAddRoleToInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified IAM role to the specified instance profile. An instance profile can contain only one role,
        and this quota cannot be increased. You can remove the existing role and then add a different role to an
        instance profile. You must then wait for the change to appear across all of Amazon Web Services because of
        eventual consistency. To force the change, you must disassociate the instance profile and then associate the
        instance profile, or you can stop your instance and then restart it. The caller of this operation must be
        granted the PassRole permission on the IAM role by a permissions policy. When using the
        iam:AssociatedResourceArn condition in a policy to restrict the PassRole IAM action, special considerations
        apply if the policy is intended to define access for the AddRoleToInstanceProfile action. In this case, you
        cannot specify a Region or instance ID in the EC2 instance ARN. The ARN value must be
        arn:aws:ec2:*:CallerAccountId:instance/*. Using any other ARN value may lead to unexpected evaluation results.
        For more information about roles, see IAM roles in the IAM User Guide. For more information about instance
        profiles, see Using instance profiles in the IAM User G

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException ServiceFailureException
                UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_role_to_instance_profile(body, request_options=request_options))

    async def assume_role2(
        self,
        body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary security credentials that you can use to access Amazon Web Services resources.
        These temporary credentials consist of an access key ID, a secret access key, and a security token. Typically,
        you use AssumeRole within your account or for cross-account access. For a comparison of AssumeRole with other
        API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS
        credentials in the IAM User Guide. Permissions The temporary security credentials created by AssumeRole can be
        used to make API calls to any Amazon Web Services service with the following exception: You cannot call the
        Amazon Web Services STS GetFederationToken or GetSessionToken API operations. (Optional) You can pass inline or
        managed session policies to this operation. You can pass a single JSON policy document to use as an inline
        session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed
        session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048
        characters. Passing policies to this operation returns new temporary credentials. The resulting session's

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTokenException; MalformedPolicyDocumentException; PackedPolicyTooLargeException
                RegionDisabledException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.assume_role2(body, request_options=request_options))

    async def create_role(
        self,
        body: ActionCreateRoleRequest | ActionCreateRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new role for your Amazon Web Services account. For more information about roles, see IAM roles in
        the IAM User Guide. For information about quotas for role names and the number of roles you can create, see IAM
        and STS quotas in the IAM User Guide.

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
        return unwrap(await self._with_raw_response.create_role(body, request_options=request_options))

    async def delete_role(
        self,
        body: ActionDeleteRoleRequest | ActionDeleteRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified role. Unlike the Amazon Web Services Management Console, when you delete a role
        programmatically, you must delete the items attached to the role manually, or the deletion fails. For more
        information, see Deleting an IAM role. Before attempting to delete a role, remove the following attached items:
        Inline policies (DeleteRolePolicy) Attached managed policies (DetachRolePolicy) Instance profile
        (RemoveRoleFromInstanceProfile) Optional – Delete instance profile after detaching from role for resource clean
        up (DeleteInstanceProfile) Make sure that you do not have any Amazon EC2 instances running with the role you are
        about to delete. Deleting a role or instance profile that is associated with a running instance will break any
        applications running on the instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; DeleteConflictException; LimitExceededException
                NoSuchEntityException ServiceFailureException UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_role(body, request_options=request_options))

    async def get_role(
        self,
        body: ActionGetRoleRequest | ActionGetRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified role, including the role's path, GUID, ARN, and the role's trust
        policy that grants permission to assume the role. For more information about roles, see IAM roles in the IAM
        User Guide. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL
        decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the
        decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar
        functionality, and some SDKs do this decoding automatically.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_role(body, request_options=request_options))

    async def list_roles(
        self,
        body: ActionListRolesRequest | ActionListRolesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM roles that have the specified path prefix. If there are none, the operation returns an empty
        list. For more information about roles, see IAM roles in the IAM User Guide. IAM resource-listing operations
        return a subset of the available attributes for the resource. This operation does not return the following
        attributes, even though they are an attribute of the returned object: PermissionsBoundary RoleLastUsed Tags To
        view all of the information for a role, see GetRole. You can paginate the results using the MaxItems and Marker
        parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_roles(body, request_options=request_options))

    async def remove_role_from_instance_profile(
        self,
        body: ActionRemoveRoleFromInstanceProfileRequest | ActionRemoveRoleFromInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified IAM role from the specified Amazon EC2 instance profile. Make sure that you do not have
        any Amazon EC2 instances running with the role you are about to remove from the instance profile. Removing a
        role from an instance profile that is associated with a running instance might break any applications running on
        the instance. For more information about roles, see IAM roles in the IAM User Guide. For more information about
        instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException UnmodifiableEntityException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_role_from_instance_profile(body, request_options=request_options)
        )

    async def tag_role(
        self,
        body: ActionTagRoleRequest | ActionTagRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM role. The role can be a regular role or a service-linked role. If a tag with
        the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name
        and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping
        and discovery - Attach tags to resources to aid in organization and search. For example, you could search for
        all resources with the key name Project and the value MyImportantProject. Or search for all resources with the
        key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based
        policies. You can use tags to restrict access to only an IAM role that has a specified tag attached. You can
        also restrict access to only those resources that have a certain tag attached. For examples of policies that
        show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation
        - Use tags to help track which individuals and teams are using which Amazon Web Services resources. If any one
        of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire req

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_role(body, request_options=request_options))

    async def untag_role(
        self,
        body: ActionUntagRoleRequest | ActionUntagRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the role. For more information about tagging, see Tagging IAM resources in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException NoSuchEntityException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.untag_role(body, request_options=request_options))

    async def update_role(
        self,
        body: ActionUpdateRoleRequest | ActionUpdateRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the description or maximum session duration setting of a role.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException UnmodifiableEntityException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_role(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRolesWithRawResponse:
        return self._with_raw_response


class RolesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_role_to_instance_profile(
        self,
        body: ActionAddRoleToInstanceProfileRequest | ActionAddRoleToInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddRoleToInstanceProfileErrorBody]:
        """Adds the specified IAM role to the specified instance profile. An instance profile can contain only one role,
        and this quota cannot be increased. You can remove the existing role and then add a different role to an
        instance profile. You must then wait for the change to appear across all of Amazon Web Services because of
        eventual consistency. To force the change, you must disassociate the instance profile and then associate the
        instance profile, or you can stop your instance and then restart it. The caller of this operation must be
        granted the PassRole permission on the IAM role by a permissions policy. When using the
        iam:AssociatedResourceArn condition in a policy to restrict the PassRole IAM action, special considerations
        apply if the policy is intended to define access for the AddRoleToInstanceProfile action. In this case, you
        cannot specify a Region or instance ID in the EC2 instance ARN. The ARN value must be
        arn:aws:ec2:*:CallerAccountId:instance/*. Using any other ARN value may lead to unexpected evaluation results.
        For more information about roles, see IAM roles in the IAM User Guide. For more information about instance
        profiles, see Using instance profiles in the IAM User G

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddRoleToInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAddRoleToInstanceProfileRequest | ActionAddRoleToInstanceProfileRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_role_to_instance_profile_error_mapper,
            request_options=request_options,
        )

    def assume_role2(
        self,
        body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRole2ErrorBody]:
        """Returns a set of temporary security credentials that you can use to access Amazon Web Services resources.
        These temporary credentials consist of an access key ID, a secret access key, and a security token. Typically,
        you use AssumeRole within your account or for cross-account access. For a comparison of AssumeRole with other
        API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS
        credentials in the IAM User Guide. Permissions The temporary security credentials created by AssumeRole can be
        used to make API calls to any Amazon Web Services service with the following exception: You cannot call the
        Amazon Web Services STS GetFederationToken or GetSessionToken API operations. (Optional) You can pass inline or
        managed session policies to this operation. You can pass a single JSON policy document to use as an inline
        session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed
        session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048
        characters. Passing policies to this operation returns new temporary credentials. The resulting session's

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=AssumeRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAssumeRoleRequest | ActionAssumeRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=assume_role2_error_mapper,
            request_options=request_options,
        )

    def create_role(
        self,
        body: ActionCreateRoleRequest | ActionCreateRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRoleErrorBody]:
        """Creates a new role for your Amazon Web Services account. For more information about roles, see IAM roles in
        the IAM User Guide. For information about quotas for role names and the number of roles you can create, see IAM
        and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateRoleRequest | ActionCreateRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_role_error_mapper,
            request_options=request_options,
        )

    def delete_role(
        self,
        body: ActionDeleteRoleRequest | ActionDeleteRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRoleErrorBody]:
        """Deletes the specified role. Unlike the Amazon Web Services Management Console, when you delete a role
        programmatically, you must delete the items attached to the role manually, or the deletion fails. For more
        information, see Deleting an IAM role. Before attempting to delete a role, remove the following attached items:
        Inline policies (DeleteRolePolicy) Attached managed policies (DetachRolePolicy) Instance profile
        (RemoveRoleFromInstanceProfile) Optional – Delete instance profile after detaching from role for resource clean
        up (DeleteInstanceProfile) Make sure that you do not have any Amazon EC2 instances running with the role you are
        about to delete. Deleting a role or instance profile that is associated with a running instance will break any
        applications running on the instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRoleRequest | ActionDeleteRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_role_error_mapper,
            request_options=request_options,
        )

    def get_role(
        self,
        body: ActionGetRoleRequest | ActionGetRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRoleErrorBody]:
        """Retrieves information about the specified role, including the role's path, GUID, ARN, and the role's trust
        policy that grants permission to assume the role. For more information about roles, see IAM roles in the IAM
        User Guide. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL
        decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the
        decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar
        functionality, and some SDKs do this decoding automatically.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetRoleRequest | ActionGetRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_role_error_mapper,
            request_options=request_options,
        )

    def list_roles(
        self,
        body: ActionListRolesRequest | ActionListRolesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRolesErrorBody]:
        """Lists the IAM roles that have the specified path prefix. If there are none, the operation returns an empty
        list. For more information about roles, see IAM roles in the IAM User Guide. IAM resource-listing operations
        return a subset of the available attributes for the resource. This operation does not return the following
        attributes, even though they are an attribute of the returned object: PermissionsBoundary RoleLastUsed Tags To
        view all of the information for a role, see GetRole. You can paginate the results using the MaxItems and Marker
        parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListRoles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListRolesRequest | ActionListRolesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_roles_error_mapper,
            request_options=request_options,
        )

    def remove_role_from_instance_profile(
        self,
        body: ActionRemoveRoleFromInstanceProfileRequest | ActionRemoveRoleFromInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveRoleFromInstanceProfileErrorBody]:
        """Removes the specified IAM role from the specified Amazon EC2 instance profile. Make sure that you do not have
        any Amazon EC2 instances running with the role you are about to remove from the instance profile. Removing a
        role from an instance profile that is associated with a running instance might break any applications running on
        the instance. For more information about roles, see IAM roles in the IAM User Guide. For more information about
        instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveRoleFromInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveRoleFromInstanceProfileRequest | ActionRemoveRoleFromInstanceProfileRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_role_from_instance_profile_error_mapper,
            request_options=request_options,
        )

    def tag_role(
        self,
        body: ActionTagRoleRequest | ActionTagRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagRoleErrorBody]:
        """Adds one or more tags to an IAM role. The role can be a regular role or a service-linked role. If a tag with
        the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name
        and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping
        and discovery - Attach tags to resources to aid in organization and search. For example, you could search for
        all resources with the key name Project and the value MyImportantProject. Or search for all resources with the
        key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based
        policies. You can use tags to restrict access to only an IAM role that has a specified tag attached. You can
        also restrict access to only those resources that have a certain tag attached. For examples of policies that
        show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation
        - Use tags to help track which individuals and teams are using which Amazon Web Services resources. If any one
        of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire req

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagRoleRequest | ActionTagRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_role_error_mapper,
            request_options=request_options,
        )

    def untag_role(
        self,
        body: ActionUntagRoleRequest | ActionUntagRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagRoleErrorBody]:
        """Removes the specified tags from the role. For more information about tagging, see Tagging IAM resources in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagRoleRequest | ActionUntagRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_role_error_mapper,
            request_options=request_options,
        )

    def update_role(
        self,
        body: ActionUpdateRoleRequest | ActionUpdateRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRoleErrorBody]:
        """Updates the description or maximum session duration setting of a role.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateRoleRequest | ActionUpdateRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_role_error_mapper,
            request_options=request_options,
        )


class AsyncRolesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_role_to_instance_profile(
        self,
        body: ActionAddRoleToInstanceProfileRequest | ActionAddRoleToInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddRoleToInstanceProfileErrorBody]:
        """Adds the specified IAM role to the specified instance profile. An instance profile can contain only one role,
        and this quota cannot be increased. You can remove the existing role and then add a different role to an
        instance profile. You must then wait for the change to appear across all of Amazon Web Services because of
        eventual consistency. To force the change, you must disassociate the instance profile and then associate the
        instance profile, or you can stop your instance and then restart it. The caller of this operation must be
        granted the PassRole permission on the IAM role by a permissions policy. When using the
        iam:AssociatedResourceArn condition in a policy to restrict the PassRole IAM action, special considerations
        apply if the policy is intended to define access for the AddRoleToInstanceProfile action. In this case, you
        cannot specify a Region or instance ID in the EC2 instance ARN. The ARN value must be
        arn:aws:ec2:*:CallerAccountId:instance/*. Using any other ARN value may lead to unexpected evaluation results.
        For more information about roles, see IAM roles in the IAM User Guide. For more information about instance
        profiles, see Using instance profiles in the IAM User G

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddRoleToInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAddRoleToInstanceProfileRequest | ActionAddRoleToInstanceProfileRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_role_to_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def assume_role2(
        self,
        body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRole2ErrorBody]:
        """Returns a set of temporary security credentials that you can use to access Amazon Web Services resources.
        These temporary credentials consist of an access key ID, a secret access key, and a security token. Typically,
        you use AssumeRole within your account or for cross-account access. For a comparison of AssumeRole with other
        API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS
        credentials in the IAM User Guide. Permissions The temporary security credentials created by AssumeRole can be
        used to make API calls to any Amazon Web Services service with the following exception: You cannot call the
        Amazon Web Services STS GetFederationToken or GetSessionToken API operations. (Optional) You can pass inline or
        managed session policies to this operation. You can pass a single JSON policy document to use as an inline
        session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed
        session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048
        characters. Passing policies to this operation returns new temporary credentials. The resulting session's

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=AssumeRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAssumeRoleRequest | ActionAssumeRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=assume_role2_error_mapper,
            request_options=request_options,
        )

    async def create_role(
        self,
        body: ActionCreateRoleRequest | ActionCreateRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRoleErrorBody]:
        """Creates a new role for your Amazon Web Services account. For more information about roles, see IAM roles in
        the IAM User Guide. For information about quotas for role names and the number of roles you can create, see IAM
        and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateRoleRequest | ActionCreateRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_role_error_mapper,
            request_options=request_options,
        )

    async def delete_role(
        self,
        body: ActionDeleteRoleRequest | ActionDeleteRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRoleErrorBody]:
        """Deletes the specified role. Unlike the Amazon Web Services Management Console, when you delete a role
        programmatically, you must delete the items attached to the role manually, or the deletion fails. For more
        information, see Deleting an IAM role. Before attempting to delete a role, remove the following attached items:
        Inline policies (DeleteRolePolicy) Attached managed policies (DetachRolePolicy) Instance profile
        (RemoveRoleFromInstanceProfile) Optional – Delete instance profile after detaching from role for resource clean
        up (DeleteInstanceProfile) Make sure that you do not have any Amazon EC2 instances running with the role you are
        about to delete. Deleting a role or instance profile that is associated with a running instance will break any
        applications running on the instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRoleRequest | ActionDeleteRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_role_error_mapper,
            request_options=request_options,
        )

    async def get_role(
        self,
        body: ActionGetRoleRequest | ActionGetRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRoleErrorBody]:
        """Retrieves information about the specified role, including the role's path, GUID, ARN, and the role's trust
        policy that grants permission to assume the role. For more information about roles, see IAM roles in the IAM
        User Guide. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL
        decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the
        decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar
        functionality, and some SDKs do this decoding automatically.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetRoleRequest | ActionGetRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_role_error_mapper,
            request_options=request_options,
        )

    async def list_roles(
        self,
        body: ActionListRolesRequest | ActionListRolesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRolesErrorBody]:
        """Lists the IAM roles that have the specified path prefix. If there are none, the operation returns an empty
        list. For more information about roles, see IAM roles in the IAM User Guide. IAM resource-listing operations
        return a subset of the available attributes for the resource. This operation does not return the following
        attributes, even though they are an attribute of the returned object: PermissionsBoundary RoleLastUsed Tags To
        view all of the information for a role, see GetRole. You can paginate the results using the MaxItems and Marker
        parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListRoles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListRolesRequest | ActionListRolesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_roles_error_mapper,
            request_options=request_options,
        )

    async def remove_role_from_instance_profile(
        self,
        body: ActionRemoveRoleFromInstanceProfileRequest | ActionRemoveRoleFromInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveRoleFromInstanceProfileErrorBody]:
        """Removes the specified IAM role from the specified Amazon EC2 instance profile. Make sure that you do not have
        any Amazon EC2 instances running with the role you are about to remove from the instance profile. Removing a
        role from an instance profile that is associated with a running instance might break any applications running on
        the instance. For more information about roles, see IAM roles in the IAM User Guide. For more information about
        instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveRoleFromInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveRoleFromInstanceProfileRequest | ActionRemoveRoleFromInstanceProfileRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_role_from_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def tag_role(
        self,
        body: ActionTagRoleRequest | ActionTagRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagRoleErrorBody]:
        """Adds one or more tags to an IAM role. The role can be a regular role or a service-linked role. If a tag with
        the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name
        and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping
        and discovery - Attach tags to resources to aid in organization and search. For example, you could search for
        all resources with the key name Project and the value MyImportantProject. Or search for all resources with the
        key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based
        policies. You can use tags to restrict access to only an IAM role that has a specified tag attached. You can
        also restrict access to only those resources that have a certain tag attached. For examples of policies that
        show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation
        - Use tags to help track which individuals and teams are using which Amazon Web Services resources. If any one
        of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire req

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagRoleRequest | ActionTagRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_role_error_mapper,
            request_options=request_options,
        )

    async def untag_role(
        self,
        body: ActionUntagRoleRequest | ActionUntagRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagRoleErrorBody]:
        """Removes the specified tags from the role. For more information about tagging, see Tagging IAM resources in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagRoleRequest | ActionUntagRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_role_error_mapper,
            request_options=request_options,
        )

    async def update_role(
        self,
        body: ActionUpdateRoleRequest | ActionUpdateRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRoleErrorBody]:
        """Updates the description or maximum session duration setting of a role.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateRoleRequest | ActionUpdateRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_role_error_mapper,
            request_options=request_options,
        )
