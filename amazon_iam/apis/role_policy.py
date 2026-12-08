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
from ..errors.attach_role_policy2_error import AttachRolePolicy2ErrorBody, attach_role_policy2_error_mapper
from ..errors.delete_role_policy_error import DeleteRolePolicyErrorBody, delete_role_policy_error_mapper
from ..errors.detach_role_policy2_error import DetachRolePolicy2ErrorBody, detach_role_policy2_error_mapper
from ..errors.get_role_policy_error import GetRolePolicyErrorBody, get_role_policy_error_mapper
from ..errors.list_role_policies_error import ListRolePoliciesErrorBody, list_role_policies_error_mapper
from ..errors.put_role_policy_error import PutRolePolicyErrorBody, put_role_policy_error_mapper
from ..models.action_attach_role_policy_request import ActionAttachRolePolicyRequest, ActionAttachRolePolicyRequestDict
from ..models.action_delete_role_policy_request import ActionDeleteRolePolicyRequest, ActionDeleteRolePolicyRequestDict
from ..models.action_detach_role_policy_request import ActionDetachRolePolicyRequest, ActionDetachRolePolicyRequestDict
from ..models.action_get_role_policy_request import ActionGetRolePolicyRequest, ActionGetRolePolicyRequestDict
from ..models.action_list_role_policies_request import ActionListRolePoliciesRequest, ActionListRolePoliciesRequestDict
from ..models.action_put_role_policy_request import ActionPutRolePolicyRequest, ActionPutRolePolicyRequestDict
from ..server.server import Server


class RolePolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RolePolicyWithRawResponse(client, server, auth)

    def attach_role_policy2(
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
        return unwrap(self._with_raw_response.attach_role_policy2(body, request_options=request_options))

    def delete_role_policy(
        self,
        body: ActionDeleteRolePolicyRequest | ActionDeleteRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified inline policy that is embedded in the specified IAM role. A role can also have managed
        policies attached to it. To detach a managed policy from a role, use DetachRolePolicy. For more information
        about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException UnmodifiableEntityException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_role_policy(body, request_options=request_options))

    def detach_role_policy2(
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
        return unwrap(self._with_raw_response.detach_role_policy2(body, request_options=request_options))

    def get_role_policy(
        self,
        body: ActionGetRolePolicyRequest | ActionGetRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified inline policy document that is embedded with the specified IAM role. Policies
        returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert
        the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM role can also have managed policies attached to it. To retrieve
        a managed policy document that is attached to a role, use GetPolicy to determine the policy's default version,
        then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed
        policies and inline policies in the IAM User Guide. For more information about roles, see IAM roles in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_role_policy(body, request_options=request_options))

    def list_role_policies(
        self,
        body: ActionListRolePoliciesRequest | ActionListRolePoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the names of the inline policies that are embedded in the specified IAM role. An IAM role can also have
        managed policies attached to it. To list the managed policies that are attached to a role, use
        ListAttachedRolePolicies. For more information about policies, see Managed policies and inline policies in the
        IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline
        policies embedded with the specified role, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_role_policies(body, request_options=request_options))

    def put_role_policy(
        self,
        body: ActionPutRolePolicyRequest | ActionPutRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an inline policy document that is embedded in the specified IAM role. When you embed an
        inline policy in a role, the inline policy is used as part of the role's access (permissions) policy. The role's
        trust policy is created at the same time as the role, using CreateRole . You can update a role's trust policy
        using UpdateAssumeRolePolicy . For more information about roles, see IAM roles in the IAM User Guide. A role can
        also have a managed policy attached to it. To attach a managed policy to a role, use AttachRolePolicy . To
        create a new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline
        policies in the IAM User Guide. For information about the maximum number of inline policies that you can embed
        with a role, see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use
        POST rather than GET when calling PutRolePolicy. For general information about using the Query API with IAM, see
        Making query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException MalformedPolicyDocumentException; UnmodifiableEntityException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_role_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RolePolicyWithRawResponse:
        return self._with_raw_response


class AsyncRolePolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRolePolicyWithRawResponse(client, server, auth)

    async def attach_role_policy2(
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
        return unwrap(await self._with_raw_response.attach_role_policy2(body, request_options=request_options))

    async def delete_role_policy(
        self,
        body: ActionDeleteRolePolicyRequest | ActionDeleteRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified inline policy that is embedded in the specified IAM role. A role can also have managed
        policies attached to it. To detach a managed policy from a role, use DetachRolePolicy. For more information
        about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException UnmodifiableEntityException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_role_policy(body, request_options=request_options))

    async def detach_role_policy2(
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
        return unwrap(await self._with_raw_response.detach_role_policy2(body, request_options=request_options))

    async def get_role_policy(
        self,
        body: ActionGetRolePolicyRequest | ActionGetRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified inline policy document that is embedded with the specified IAM role. Policies
        returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert
        the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM role can also have managed policies attached to it. To retrieve
        a managed policy document that is attached to a role, use GetPolicy to determine the policy's default version,
        then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed
        policies and inline policies in the IAM User Guide. For more information about roles, see IAM roles in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_role_policy(body, request_options=request_options))

    async def list_role_policies(
        self,
        body: ActionListRolePoliciesRequest | ActionListRolePoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the names of the inline policies that are embedded in the specified IAM role. An IAM role can also have
        managed policies attached to it. To list the managed policies that are attached to a role, use
        ListAttachedRolePolicies. For more information about policies, see Managed policies and inline policies in the
        IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline
        policies embedded with the specified role, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_role_policies(body, request_options=request_options))

    async def put_role_policy(
        self,
        body: ActionPutRolePolicyRequest | ActionPutRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an inline policy document that is embedded in the specified IAM role. When you embed an
        inline policy in a role, the inline policy is used as part of the role's access (permissions) policy. The role's
        trust policy is created at the same time as the role, using CreateRole . You can update a role's trust policy
        using UpdateAssumeRolePolicy . For more information about roles, see IAM roles in the IAM User Guide. A role can
        also have a managed policy attached to it. To attach a managed policy to a role, use AttachRolePolicy . To
        create a new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline
        policies in the IAM User Guide. For information about the maximum number of inline policies that you can embed
        with a role, see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use
        POST rather than GET when calling PutRolePolicy. For general information about using the Query API with IAM, see
        Making query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException MalformedPolicyDocumentException; UnmodifiableEntityException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_role_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRolePolicyWithRawResponse:
        return self._with_raw_response


class RolePolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_role_policy2(
        self,
        body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachRolePolicy2ErrorBody]:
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
            error_mapper=attach_role_policy2_error_mapper,
            request_options=request_options,
        )

    def delete_role_policy(
        self,
        body: ActionDeleteRolePolicyRequest | ActionDeleteRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRolePolicyErrorBody]:
        """Deletes the specified inline policy that is embedded in the specified IAM role. A role can also have managed
        policies attached to it. To detach a managed policy from a role, use DetachRolePolicy. For more information
        about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRolePolicyRequest | ActionDeleteRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_role_policy_error_mapper,
            request_options=request_options,
        )

    def detach_role_policy2(
        self,
        body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachRolePolicy2ErrorBody]:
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
            error_mapper=detach_role_policy2_error_mapper,
            request_options=request_options,
        )

    def get_role_policy(
        self,
        body: ActionGetRolePolicyRequest | ActionGetRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRolePolicyErrorBody]:
        """Retrieves the specified inline policy document that is embedded with the specified IAM role. Policies
        returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert
        the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM role can also have managed policies attached to it. To retrieve
        a managed policy document that is attached to a role, use GetPolicy to determine the policy's default version,
        then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed
        policies and inline policies in the IAM User Guide. For more information about roles, see IAM roles in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetRolePolicyRequest | ActionGetRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_role_policy_error_mapper,
            request_options=request_options,
        )

    def list_role_policies(
        self,
        body: ActionListRolePoliciesRequest | ActionListRolePoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRolePoliciesErrorBody]:
        """Lists the names of the inline policies that are embedded in the specified IAM role. An IAM role can also have
        managed policies attached to it. To list the managed policies that are attached to a role, use
        ListAttachedRolePolicies. For more information about policies, see Managed policies and inline policies in the
        IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline
        policies embedded with the specified role, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListRolePolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListRolePoliciesRequest | ActionListRolePoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_role_policies_error_mapper,
            request_options=request_options,
        )

    def put_role_policy(
        self,
        body: ActionPutRolePolicyRequest | ActionPutRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRolePolicyErrorBody]:
        """Adds or updates an inline policy document that is embedded in the specified IAM role. When you embed an
        inline policy in a role, the inline policy is used as part of the role's access (permissions) policy. The role's
        trust policy is created at the same time as the role, using CreateRole . You can update a role's trust policy
        using UpdateAssumeRolePolicy . For more information about roles, see IAM roles in the IAM User Guide. A role can
        also have a managed policy attached to it. To attach a managed policy to a role, use AttachRolePolicy . To
        create a new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline
        policies in the IAM User Guide. For information about the maximum number of inline policies that you can embed
        with a role, see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use
        POST rather than GET when calling PutRolePolicy. For general information about using the Query API with IAM, see
        Making query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutRolePolicyRequest | ActionPutRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_role_policy_error_mapper,
            request_options=request_options,
        )


class AsyncRolePolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_role_policy2(
        self,
        body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachRolePolicy2ErrorBody]:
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
            error_mapper=attach_role_policy2_error_mapper,
            request_options=request_options,
        )

    async def delete_role_policy(
        self,
        body: ActionDeleteRolePolicyRequest | ActionDeleteRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRolePolicyErrorBody]:
        """Deletes the specified inline policy that is embedded in the specified IAM role. A role can also have managed
        policies attached to it. To detach a managed policy from a role, use DetachRolePolicy. For more information
        about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRolePolicyRequest | ActionDeleteRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_role_policy_error_mapper,
            request_options=request_options,
        )

    async def detach_role_policy2(
        self,
        body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachRolePolicy2ErrorBody]:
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
            error_mapper=detach_role_policy2_error_mapper,
            request_options=request_options,
        )

    async def get_role_policy(
        self,
        body: ActionGetRolePolicyRequest | ActionGetRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRolePolicyErrorBody]:
        """Retrieves the specified inline policy document that is embedded with the specified IAM role. Policies
        returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert
        the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM role can also have managed policies attached to it. To retrieve
        a managed policy document that is attached to a role, use GetPolicy to determine the policy's default version,
        then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed
        policies and inline policies in the IAM User Guide. For more information about roles, see IAM roles in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetRolePolicyRequest | ActionGetRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_role_policy_error_mapper,
            request_options=request_options,
        )

    async def list_role_policies(
        self,
        body: ActionListRolePoliciesRequest | ActionListRolePoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRolePoliciesErrorBody]:
        """Lists the names of the inline policies that are embedded in the specified IAM role. An IAM role can also have
        managed policies attached to it. To list the managed policies that are attached to a role, use
        ListAttachedRolePolicies. For more information about policies, see Managed policies and inline policies in the
        IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline
        policies embedded with the specified role, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListRolePolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListRolePoliciesRequest | ActionListRolePoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_role_policies_error_mapper,
            request_options=request_options,
        )

    async def put_role_policy(
        self,
        body: ActionPutRolePolicyRequest | ActionPutRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRolePolicyErrorBody]:
        """Adds or updates an inline policy document that is embedded in the specified IAM role. When you embed an
        inline policy in a role, the inline policy is used as part of the role's access (permissions) policy. The role's
        trust policy is created at the same time as the role, using CreateRole . You can update a role's trust policy
        using UpdateAssumeRolePolicy . For more information about roles, see IAM roles in the IAM User Guide. A role can
        also have a managed policy attached to it. To attach a managed policy to a role, use AttachRolePolicy . To
        create a new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline
        policies in the IAM User Guide. For information about the maximum number of inline policies that you can embed
        with a role, see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use
        POST rather than GET when calling PutRolePolicy. For general information about using the Query API with IAM, see
        Making query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutRolePolicyRequest | ActionPutRolePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_role_policy_error_mapper,
            request_options=request_options,
        )
