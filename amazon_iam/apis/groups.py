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
from ..errors.add_user_to_group_error import AddUserToGroupErrorBody, add_user_to_group_error_mapper
from ..errors.create_group_error import CreateGroupErrorBody, create_group_error_mapper
from ..errors.delete_group_error import DeleteGroupErrorBody, delete_group_error_mapper
from ..errors.get_group_error import GetGroupErrorBody, get_group_error_mapper
from ..errors.list_groups_error import ListGroupsErrorBody, list_groups_error_mapper
from ..errors.list_groups_for_user_error import ListGroupsForUserErrorBody, list_groups_for_user_error_mapper
from ..errors.remove_user_from_group_error import RemoveUserFromGroupErrorBody, remove_user_from_group_error_mapper
from ..errors.update_group_error import UpdateGroupErrorBody, update_group_error_mapper
from ..models.action_add_user_to_group_request import ActionAddUserToGroupRequest, ActionAddUserToGroupRequestDict
from ..models.action_create_group_request import ActionCreateGroupRequest, ActionCreateGroupRequestDict
from ..models.action_delete_group_request import ActionDeleteGroupRequest, ActionDeleteGroupRequestDict
from ..models.action_get_group_request import ActionGetGroupRequest, ActionGetGroupRequestDict
from ..models.action_list_groups_for_user_request import (
    ActionListGroupsForUserRequest,
    ActionListGroupsForUserRequestDict,
)
from ..models.action_list_groups_request import ActionListGroupsRequest, ActionListGroupsRequestDict
from ..models.action_remove_user_from_group_request import (
    ActionRemoveUserFromGroupRequest,
    ActionRemoveUserFromGroupRequestDict,
)
from ..models.action_update_group_request import ActionUpdateGroupRequest, ActionUpdateGroupRequestDict
from ..server.server import Server


class Groups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroupsWithRawResponse(client, server, auth)

    def add_user_to_group(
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
        return unwrap(self._with_raw_response.add_user_to_group(body, request_options=request_options))

    def create_group(
        self,
        body: ActionCreateGroupRequest | ActionCreateGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new group. For information about the number of groups you can create, see IAM and STS quotas in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_group(body, request_options=request_options))

    def delete_group(
        self,
        body: ActionDeleteGroupRequest | ActionDeleteGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified IAM group. The group must not contain any users or have any attached policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_group(body, request_options=request_options))

    def get_group(
        self,
        body: ActionGetGroupRequest | ActionGetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of IAM users that are in the specified IAM group. You can paginate the results using the
        MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_group(body, request_options=request_options))

    def list_groups(
        self,
        body: ActionListGroupsRequest | ActionListGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM groups that have the specified path prefix. You can paginate the results using the MaxItems and
        Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_groups(body, request_options=request_options))

    def list_groups_for_user(
        self,
        body: ActionListGroupsForUserRequest | ActionListGroupsForUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM groups that the specified IAM user belongs to. You can paginate the results using the MaxItems
        and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_groups_for_user(body, request_options=request_options))

    def remove_user_from_group(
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
        return unwrap(self._with_raw_response.remove_user_from_group(body, request_options=request_options))

    def update_group(
        self,
        body: ActionUpdateGroupRequest | ActionUpdateGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name and/or the path of the specified IAM group. You should understand the implications of
        changing a group's path or name. For more information, see Renaming users and groups in the IAM User Guide. The
        person making the request (the principal), must have permission to change the role group with the old name and
        the new name. For example, to change the group named Managers to MGRs, the principal must have a policy that
        allows them to update both groups. If the principal has permission to update the Managers group, but not the
        MGRs group, then the update fails. For more information about permissions, see Access management.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> GroupsWithRawResponse:
        return self._with_raw_response


class AsyncGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroupsWithRawResponse(client, server, auth)

    async def add_user_to_group(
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
        return unwrap(await self._with_raw_response.add_user_to_group(body, request_options=request_options))

    async def create_group(
        self,
        body: ActionCreateGroupRequest | ActionCreateGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new group. For information about the number of groups you can create, see IAM and STS quotas in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_group(body, request_options=request_options))

    async def delete_group(
        self,
        body: ActionDeleteGroupRequest | ActionDeleteGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified IAM group. The group must not contain any users or have any attached policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_group(body, request_options=request_options))

    async def get_group(
        self,
        body: ActionGetGroupRequest | ActionGetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of IAM users that are in the specified IAM group. You can paginate the results using the
        MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_group(body, request_options=request_options))

    async def list_groups(
        self,
        body: ActionListGroupsRequest | ActionListGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM groups that have the specified path prefix. You can paginate the results using the MaxItems and
        Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_groups(body, request_options=request_options))

    async def list_groups_for_user(
        self,
        body: ActionListGroupsForUserRequest | ActionListGroupsForUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM groups that the specified IAM user belongs to. You can paginate the results using the MaxItems
        and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_groups_for_user(body, request_options=request_options))

    async def remove_user_from_group(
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
        return unwrap(await self._with_raw_response.remove_user_from_group(body, request_options=request_options))

    async def update_group(
        self,
        body: ActionUpdateGroupRequest | ActionUpdateGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name and/or the path of the specified IAM group. You should understand the implications of
        changing a group's path or name. For more information, see Renaming users and groups in the IAM User Guide. The
        person making the request (the principal), must have permission to change the role group with the old name and
        the new name. For example, to change the group named Managers to MGRs, the principal must have a policy that
        allows them to update both groups. If the principal has permission to update the Managers group, but not the
        MGRs group, then the update fails. For more information about permissions, see Access management.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGroupsWithRawResponse:
        return self._with_raw_response


class GroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_user_to_group(
        self,
        body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddUserToGroupErrorBody]:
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
            error_mapper=add_user_to_group_error_mapper,
            request_options=request_options,
        )

    def create_group(
        self,
        body: ActionCreateGroupRequest | ActionCreateGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGroupErrorBody]:
        """Creates a new group. For information about the number of groups you can create, see IAM and STS quotas in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateGroupRequest | ActionCreateGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    def delete_group(
        self,
        body: ActionDeleteGroupRequest | ActionDeleteGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGroupErrorBody]:
        """Deletes the specified IAM group. The group must not contain any users or have any attached policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteGroupRequest | ActionDeleteGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    def get_group(
        self,
        body: ActionGetGroupRequest | ActionGetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetGroupErrorBody]:
        """Returns a list of IAM users that are in the specified IAM group. You can paginate the results using the
        MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetGroupRequest | ActionGetGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_group_error_mapper,
            request_options=request_options,
        )

    def list_groups(
        self,
        body: ActionListGroupsRequest | ActionListGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupsErrorBody]:
        """Lists the IAM groups that have the specified path prefix. You can paginate the results using the MaxItems and
        Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListGroupsRequest | ActionListGroupsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )

    def list_groups_for_user(
        self,
        body: ActionListGroupsForUserRequest | ActionListGroupsForUserRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupsForUserErrorBody]:
        """Lists the IAM groups that the specified IAM user belongs to. You can paginate the results using the MaxItems
        and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListGroupsForUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListGroupsForUserRequest | ActionListGroupsForUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_groups_for_user_error_mapper,
            request_options=request_options,
        )

    def remove_user_from_group(
        self,
        body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveUserFromGroupErrorBody]:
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
            error_mapper=remove_user_from_group_error_mapper,
            request_options=request_options,
        )

    def update_group(
        self,
        body: ActionUpdateGroupRequest | ActionUpdateGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateGroupErrorBody]:
        """Updates the name and/or the path of the specified IAM group. You should understand the implications of
        changing a group's path or name. For more information, see Renaming users and groups in the IAM User Guide. The
        person making the request (the principal), must have permission to change the role group with the old name and
        the new name. For example, to change the group named Managers to MGRs, the principal must have a policy that
        allows them to update both groups. If the principal has permission to update the Managers group, but not the
        MGRs group, then the update fails. For more information about permissions, see Access management.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateGroupRequest | ActionUpdateGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )


class AsyncGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_user_to_group(
        self,
        body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddUserToGroupErrorBody]:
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
            error_mapper=add_user_to_group_error_mapper,
            request_options=request_options,
        )

    async def create_group(
        self,
        body: ActionCreateGroupRequest | ActionCreateGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGroupErrorBody]:
        """Creates a new group. For information about the number of groups you can create, see IAM and STS quotas in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateGroupRequest | ActionCreateGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    async def delete_group(
        self,
        body: ActionDeleteGroupRequest | ActionDeleteGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGroupErrorBody]:
        """Deletes the specified IAM group. The group must not contain any users or have any attached policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteGroupRequest | ActionDeleteGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    async def get_group(
        self,
        body: ActionGetGroupRequest | ActionGetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetGroupErrorBody]:
        """Returns a list of IAM users that are in the specified IAM group. You can paginate the results using the
        MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetGroupRequest | ActionGetGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_group_error_mapper,
            request_options=request_options,
        )

    async def list_groups(
        self,
        body: ActionListGroupsRequest | ActionListGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupsErrorBody]:
        """Lists the IAM groups that have the specified path prefix. You can paginate the results using the MaxItems and
        Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListGroupsRequest | ActionListGroupsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )

    async def list_groups_for_user(
        self,
        body: ActionListGroupsForUserRequest | ActionListGroupsForUserRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupsForUserErrorBody]:
        """Lists the IAM groups that the specified IAM user belongs to. You can paginate the results using the MaxItems
        and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListGroupsForUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListGroupsForUserRequest | ActionListGroupsForUserRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_groups_for_user_error_mapper,
            request_options=request_options,
        )

    async def remove_user_from_group(
        self,
        body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveUserFromGroupErrorBody]:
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
            error_mapper=remove_user_from_group_error_mapper,
            request_options=request_options,
        )

    async def update_group(
        self,
        body: ActionUpdateGroupRequest | ActionUpdateGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateGroupErrorBody]:
        """Updates the name and/or the path of the specified IAM group. You should understand the implications of
        changing a group's path or name. For more information, see Renaming users and groups in the IAM User Guide. The
        person making the request (the principal), must have permission to change the role group with the old name and
        the new name. For example, to change the group named Managers to MGRs, the principal must have a policy that
        allows them to update both groups. If the principal has permission to update the Managers group, but not the
        MGRs group, then the update fails. For more information about permissions, see Access management.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateGroupRequest | ActionUpdateGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )
