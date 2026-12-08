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
from ..errors.add_user_to_group2_error import AddUserToGroup2ErrorBody, add_user_to_group2_error_mapper
from ..errors.create_user_error import CreateUserErrorBody, create_user_error_mapper
from ..errors.delete_user_error import DeleteUserErrorBody, delete_user_error_mapper
from ..errors.get_user_error import GetUserErrorBody, get_user_error_mapper
from ..errors.list_users_error import ListUsersErrorBody, list_users_error_mapper
from ..errors.remove_user_from_group2_error import RemoveUserFromGroup2ErrorBody, remove_user_from_group2_error_mapper
from ..errors.tag_user_error import TagUserErrorBody, tag_user_error_mapper
from ..errors.untag_user_error import UntagUserErrorBody, untag_user_error_mapper
from ..errors.update_user_error import UpdateUserErrorBody, update_user_error_mapper
from ..models.action_add_user_to_group_request import ActionAddUserToGroupRequest, ActionAddUserToGroupRequestDict
from ..models.action_create_user_request import ActionCreateUserRequest, ActionCreateUserRequestDict
from ..models.action_delete_user_request import ActionDeleteUserRequest, ActionDeleteUserRequestDict
from ..models.action_get_user_request import ActionGetUserRequest, ActionGetUserRequestDict
from ..models.action_list_users_request import ActionListUsersRequest, ActionListUsersRequestDict
from ..models.action_remove_user_from_group_request import (
    ActionRemoveUserFromGroupRequest,
    ActionRemoveUserFromGroupRequestDict,
)
from ..models.action_tag_user_request import ActionTagUserRequest, ActionTagUserRequestDict
from ..models.action_untag_user_request import ActionUntagUserRequest, ActionUntagUserRequestDict
from ..models.action_update_user_request import ActionUpdateUserRequest, ActionUpdateUserRequestDict
from ..server.server import Server


class Users:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsersWithRawResponse(client, server, auth)

    def add_user_to_group2(
        self,
        body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified user to the specified group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_user_to_group2(body, request_options=request_options))

    def create_user(
        self,
        body: ActionCreateUserRequest | ActionCreateUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new IAM user for your Amazon Web Services account. For information about quotas for the number of
        IAM users you can create, see IAM and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_user(body, request_options=request_options))

    def delete_user(
        self,
        body: ActionDeleteUserRequest | ActionDeleteUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified IAM user. Unlike the Amazon Web Services Management Console, when you delete a user
        programmatically, you must delete the items attached to the user manually, or the deletion fails. For more
        information, see Deleting an IAM user. Before attempting to delete a user, remove the following items: Password
        (DeleteLoginProfile) Access keys (DeleteAccessKey) Signing certificate (DeleteSigningCertificate) SSH public key
        (DeleteSSHPublicKey) Git credentials (DeleteServiceSpecificCredential) Multi-factor authentication (MFA) device
        (DeactivateMFADevice, DeleteVirtualMFADevice) Inline policies (DeleteUserPolicy) Attached managed policies
        (DetachUserPolicy) Group memberships (RemoveUserFromGroup)

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; DeleteConflictException; LimitExceededException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user(body, request_options=request_options))

    def get_user(
        self,
        body: ActionGetUserRequest | ActionGetUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified IAM user, including the user's creation date, path, unique ID, and
        ARN. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services
        access key ID used to sign the request to this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_user(body, request_options=request_options))

    def list_users(
        self,
        body: ActionListUsersRequest | ActionListUsersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM users that have the specified path prefix. If no path prefix is specified, the operation
        returns all users in the Amazon Web Services account. If there are none, the operation returns an empty list.
        IAM resource-listing operations return a subset of the available attributes for the resource. This operation
        does not return the following attributes, even though they are an attribute of the returned object:
        PermissionsBoundary Tags To view all of the information for a user, see GetUser. You can paginate the results
        using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_users(body, request_options=request_options))

    def remove_user_from_group2(
        self,
        body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified user from the specified group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_user_from_group2(body, request_options=request_options))

    def tag_user(
        self,
        body: ActionTagUserRequest | ActionTagUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM user. If a tag with the same key name already exists, then that tag is
        overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your
        resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in
        organization and search. For example, you could search for all resources with the key name Project and the value
        MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access
        control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict access to
        only an IAM requesting user that has a specified tag attached. You can also restrict access to only those
        resources that have a certain tag attached. For examples of policies that show how to use tags to control
        access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to help track which
        individuals and teams are using which Amazon Web Services resources. If any one of the tags is invalid or if you
        exceed the allowed maximum number of tags, then the entire request fails and the resource is not created

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_user(body, request_options=request_options))

    def untag_user(
        self,
        body: ActionUntagUserRequest | ActionUntagUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the user. For more information about tagging, see Tagging IAM resources in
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
        return unwrap(self._with_raw_response.untag_user(body, request_options=request_options))

    def update_user(
        self,
        body: ActionUpdateUserRequest | ActionUpdateUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name and/or the path of the specified IAM user. You should understand the implications of
        changing an IAM user's path or name. For more information, see Renaming an IAM user and Renaming an IAM group in
        the IAM User Guide. To change a user name, the requester must have appropriate permissions on both the source
        object and the target object. For example, to change Bob to Robert, the entity making the request must have
        permission on Bob and Robert, or must have permission on all (*). For more information about permissions, see
        Permissions and policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException;
                EntityTemporarilyUnmodifiableException; LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_user(body, request_options=request_options))

    @property
    def with_raw_response(self) -> UsersWithRawResponse:
        return self._with_raw_response


class AsyncUsers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsersWithRawResponse(client, server, auth)

    async def add_user_to_group2(
        self,
        body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified user to the specified group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_user_to_group2(body, request_options=request_options))

    async def create_user(
        self,
        body: ActionCreateUserRequest | ActionCreateUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new IAM user for your Amazon Web Services account. For information about quotas for the number of
        IAM users you can create, see IAM and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_user(body, request_options=request_options))

    async def delete_user(
        self,
        body: ActionDeleteUserRequest | ActionDeleteUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified IAM user. Unlike the Amazon Web Services Management Console, when you delete a user
        programmatically, you must delete the items attached to the user manually, or the deletion fails. For more
        information, see Deleting an IAM user. Before attempting to delete a user, remove the following items: Password
        (DeleteLoginProfile) Access keys (DeleteAccessKey) Signing certificate (DeleteSigningCertificate) SSH public key
        (DeleteSSHPublicKey) Git credentials (DeleteServiceSpecificCredential) Multi-factor authentication (MFA) device
        (DeactivateMFADevice, DeleteVirtualMFADevice) Inline policies (DeleteUserPolicy) Attached managed policies
        (DetachUserPolicy) Group memberships (RemoveUserFromGroup)

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; DeleteConflictException; LimitExceededException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_user(body, request_options=request_options))

    async def get_user(
        self,
        body: ActionGetUserRequest | ActionGetUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified IAM user, including the user's creation date, path, unique ID, and
        ARN. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services
        access key ID used to sign the request to this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_user(body, request_options=request_options))

    async def list_users(
        self,
        body: ActionListUsersRequest | ActionListUsersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM users that have the specified path prefix. If no path prefix is specified, the operation
        returns all users in the Amazon Web Services account. If there are none, the operation returns an empty list.
        IAM resource-listing operations return a subset of the available attributes for the resource. This operation
        does not return the following attributes, even though they are an attribute of the returned object:
        PermissionsBoundary Tags To view all of the information for a user, see GetUser. You can paginate the results
        using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_users(body, request_options=request_options))

    async def remove_user_from_group2(
        self,
        body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified user from the specified group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_user_from_group2(body, request_options=request_options))

    async def tag_user(
        self,
        body: ActionTagUserRequest | ActionTagUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM user. If a tag with the same key name already exists, then that tag is
        overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your
        resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in
        organization and search. For example, you could search for all resources with the key name Project and the value
        MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access
        control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict access to
        only an IAM requesting user that has a specified tag attached. You can also restrict access to only those
        resources that have a certain tag attached. For examples of policies that show how to use tags to control
        access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to help track which
        individuals and teams are using which Amazon Web Services resources. If any one of the tags is invalid or if you
        exceed the allowed maximum number of tags, then the entire request fails and the resource is not created

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_user(body, request_options=request_options))

    async def untag_user(
        self,
        body: ActionUntagUserRequest | ActionUntagUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the user. For more information about tagging, see Tagging IAM resources in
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
        return unwrap(await self._with_raw_response.untag_user(body, request_options=request_options))

    async def update_user(
        self,
        body: ActionUpdateUserRequest | ActionUpdateUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name and/or the path of the specified IAM user. You should understand the implications of
        changing an IAM user's path or name. For more information, see Renaming an IAM user and Renaming an IAM group in
        the IAM User Guide. To change a user name, the requester must have appropriate permissions on both the source
        object and the target object. For example, to change Bob to Robert, the entity making the request must have
        permission on Bob and Robert, or must have permission on all (*). For more information about permissions, see
        Permissions and policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException;
                EntityTemporarilyUnmodifiableException; LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_user(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUsersWithRawResponse:
        return self._with_raw_response


class UsersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_user_to_group2(
        self,
        body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddUserToGroup2ErrorBody]:
        """Adds the specified user to the specified group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddUserToGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_user_to_group2_error_mapper,
            request_options=request_options,
        )

    def create_user(
        self,
        body: ActionCreateUserRequest | ActionCreateUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserErrorBody]:
        """Creates a new IAM user for your Amazon Web Services account. For information about quotas for the number of
        IAM users you can create, see IAM and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateUserRequest | ActionCreateUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    def delete_user(
        self,
        body: ActionDeleteUserRequest | ActionDeleteUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """Deletes the specified IAM user. Unlike the Amazon Web Services Management Console, when you delete a user
        programmatically, you must delete the items attached to the user manually, or the deletion fails. For more
        information, see Deleting an IAM user. Before attempting to delete a user, remove the following items: Password
        (DeleteLoginProfile) Access keys (DeleteAccessKey) Signing certificate (DeleteSigningCertificate) SSH public key
        (DeleteSSHPublicKey) Git credentials (DeleteServiceSpecificCredential) Multi-factor authentication (MFA) device
        (DeactivateMFADevice, DeleteVirtualMFADevice) Inline policies (DeleteUserPolicy) Attached managed policies
        (DetachUserPolicy) Group memberships (RemoveUserFromGroup)

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteUserRequest | ActionDeleteUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    def get_user(
        self,
        body: ActionGetUserRequest | ActionGetUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserErrorBody]:
        """Retrieves information about the specified IAM user, including the user's creation date, path, unique ID, and
        ARN. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services
        access key ID used to sign the request to this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetUserRequest | ActionGetUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_error_mapper,
            request_options=request_options,
        )

    def list_users(
        self,
        body: ActionListUsersRequest | ActionListUsersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUsersErrorBody]:
        """Lists the IAM users that have the specified path prefix. If no path prefix is specified, the operation
        returns all users in the Amazon Web Services account. If there are none, the operation returns an empty list.
        IAM resource-listing operations return a subset of the available attributes for the resource. This operation
        does not return the following attributes, even though they are an attribute of the returned object:
        PermissionsBoundary Tags To view all of the information for a user, see GetUser. You can paginate the results
        using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListUsers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListUsersRequest | ActionListUsersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_users_error_mapper,
            request_options=request_options,
        )

    def remove_user_from_group2(
        self,
        body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveUserFromGroup2ErrorBody]:
        """Removes the specified user from the specified group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveUserFromGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_user_from_group2_error_mapper,
            request_options=request_options,
        )

    def tag_user(
        self,
        body: ActionTagUserRequest | ActionTagUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagUserErrorBody]:
        """Adds one or more tags to an IAM user. If a tag with the same key name already exists, then that tag is
        overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your
        resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in
        organization and search. For example, you could search for all resources with the key name Project and the value
        MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access
        control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict access to
        only an IAM requesting user that has a specified tag attached. You can also restrict access to only those
        resources that have a certain tag attached. For examples of policies that show how to use tags to control
        access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to help track which
        individuals and teams are using which Amazon Web Services resources. If any one of the tags is invalid or if you
        exceed the allowed maximum number of tags, then the entire request fails and the resource is not created

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagUserRequest | ActionTagUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_user_error_mapper,
            request_options=request_options,
        )

    def untag_user(
        self,
        body: ActionUntagUserRequest | ActionUntagUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagUserErrorBody]:
        """Removes the specified tags from the user. For more information about tagging, see Tagging IAM resources in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagUserRequest | ActionUntagUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_user_error_mapper,
            request_options=request_options,
        )

    def update_user(
        self,
        body: ActionUpdateUserRequest | ActionUpdateUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateUserErrorBody]:
        """Updates the name and/or the path of the specified IAM user. You should understand the implications of
        changing an IAM user's path or name. For more information, see Renaming an IAM user and Renaming an IAM group in
        the IAM User Guide. To change a user name, the requester must have appropriate permissions on both the source
        object and the target object. For example, to change Bob to Robert, the entity making the request must have
        permission on Bob and Robert, or must have permission on all (*). For more information about permissions, see
        Permissions and policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateUserRequest | ActionUpdateUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_user_error_mapper,
            request_options=request_options,
        )


class AsyncUsersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_user_to_group2(
        self,
        body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddUserToGroup2ErrorBody]:
        """Adds the specified user to the specified group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddUserToGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_user_to_group2_error_mapper,
            request_options=request_options,
        )

    async def create_user(
        self,
        body: ActionCreateUserRequest | ActionCreateUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserErrorBody]:
        """Creates a new IAM user for your Amazon Web Services account. For information about quotas for the number of
        IAM users you can create, see IAM and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateUserRequest | ActionCreateUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    async def delete_user(
        self,
        body: ActionDeleteUserRequest | ActionDeleteUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """Deletes the specified IAM user. Unlike the Amazon Web Services Management Console, when you delete a user
        programmatically, you must delete the items attached to the user manually, or the deletion fails. For more
        information, see Deleting an IAM user. Before attempting to delete a user, remove the following items: Password
        (DeleteLoginProfile) Access keys (DeleteAccessKey) Signing certificate (DeleteSigningCertificate) SSH public key
        (DeleteSSHPublicKey) Git credentials (DeleteServiceSpecificCredential) Multi-factor authentication (MFA) device
        (DeactivateMFADevice, DeleteVirtualMFADevice) Inline policies (DeleteUserPolicy) Attached managed policies
        (DetachUserPolicy) Group memberships (RemoveUserFromGroup)

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteUserRequest | ActionDeleteUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    async def get_user(
        self,
        body: ActionGetUserRequest | ActionGetUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserErrorBody]:
        """Retrieves information about the specified IAM user, including the user's creation date, path, unique ID, and
        ARN. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services
        access key ID used to sign the request to this operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetUserRequest | ActionGetUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_error_mapper,
            request_options=request_options,
        )

    async def list_users(
        self,
        body: ActionListUsersRequest | ActionListUsersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUsersErrorBody]:
        """Lists the IAM users that have the specified path prefix. If no path prefix is specified, the operation
        returns all users in the Amazon Web Services account. If there are none, the operation returns an empty list.
        IAM resource-listing operations return a subset of the available attributes for the resource. This operation
        does not return the following attributes, even though they are an attribute of the returned object:
        PermissionsBoundary Tags To view all of the information for a user, see GetUser. You can paginate the results
        using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListUsers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListUsersRequest | ActionListUsersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_users_error_mapper,
            request_options=request_options,
        )

    async def remove_user_from_group2(
        self,
        body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveUserFromGroup2ErrorBody]:
        """Removes the specified user from the specified group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveUserFromGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_user_from_group2_error_mapper,
            request_options=request_options,
        )

    async def tag_user(
        self,
        body: ActionTagUserRequest | ActionTagUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagUserErrorBody]:
        """Adds one or more tags to an IAM user. If a tag with the same key name already exists, then that tag is
        overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your
        resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in
        organization and search. For example, you could search for all resources with the key name Project and the value
        MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access
        control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict access to
        only an IAM requesting user that has a specified tag attached. You can also restrict access to only those
        resources that have a certain tag attached. For examples of policies that show how to use tags to control
        access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to help track which
        individuals and teams are using which Amazon Web Services resources. If any one of the tags is invalid or if you
        exceed the allowed maximum number of tags, then the entire request fails and the resource is not created

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagUserRequest | ActionTagUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_user_error_mapper,
            request_options=request_options,
        )

    async def untag_user(
        self,
        body: ActionUntagUserRequest | ActionUntagUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagUserErrorBody]:
        """Removes the specified tags from the user. For more information about tagging, see Tagging IAM resources in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagUserRequest | ActionUntagUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_user_error_mapper,
            request_options=request_options,
        )

    async def update_user(
        self,
        body: ActionUpdateUserRequest | ActionUpdateUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateUserErrorBody]:
        """Updates the name and/or the path of the specified IAM user. You should understand the implications of
        changing an IAM user's path or name. For more information, see Renaming an IAM user and Renaming an IAM group in
        the IAM User Guide. To change a user name, the requester must have appropriate permissions on both the source
        object and the target object. For example, to change Bob to Robert, the entity making the request must have
        permission on Bob and Robert, or must have permission on all (*). For more information about permissions, see
        Permissions and policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateUserRequest | ActionUpdateUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_user_error_mapper,
            request_options=request_options,
        )
