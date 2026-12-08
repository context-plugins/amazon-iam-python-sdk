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
from ..errors.create_saml_provider_error import CreateSamlProviderErrorBody, create_saml_provider_error_mapper
from ..errors.delete_saml_provider_error import DeleteSamlProviderErrorBody, delete_saml_provider_error_mapper
from ..errors.get_saml_provider_error import GetSamlProviderErrorBody, get_saml_provider_error_mapper
from ..errors.list_saml_providers_error import ListSamlProvidersErrorBody, list_saml_providers_error_mapper
from ..errors.tag_saml_provider_error import TagSamlProviderErrorBody, tag_saml_provider_error_mapper
from ..errors.untag_saml_provider_error import UntagSamlProviderErrorBody, untag_saml_provider_error_mapper
from ..errors.update_saml_provider_error import UpdateSamlProviderErrorBody, update_saml_provider_error_mapper
from ..models.action_create_saml_provider_request import (
    ActionCreateSamlProviderRequest,
    ActionCreateSamlProviderRequestDict,
)
from ..models.action_delete_saml_provider_request import (
    ActionDeleteSamlProviderRequest,
    ActionDeleteSamlProviderRequestDict,
)
from ..models.action_get_saml_provider_request import ActionGetSamlProviderRequest, ActionGetSamlProviderRequestDict
from ..models.action_list_saml_providers_request import (
    ActionListSamlProvidersRequest,
    ActionListSamlProvidersRequestDict,
)
from ..models.action_tag_saml_provider_request import ActionTagSamlProviderRequest, ActionTagSamlProviderRequestDict
from ..models.action_untag_saml_provider_request import (
    ActionUntagSamlProviderRequest,
    ActionUntagSamlProviderRequestDict,
)
from ..models.action_update_saml_provider_request import (
    ActionUpdateSamlProviderRequest,
    ActionUpdateSamlProviderRequestDict,
)
from ..server.server import Server


class SamlProvider:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SamlProviderWithRawResponse(client, server, auth)

    def create_saml_provider(
        self,
        body: ActionCreateSamlProviderRequest | ActionCreateSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM resource that describes an identity provider (IdP) that supports SAML 2.0. The SAML provider
        resource that you create with this operation can be used as a principal in an IAM role's trust policy. Such a
        policy can enable federated users who sign in using the SAML IdP to assume the role. You can create an IAM role
        that supports Web-based single sign-on (SSO) to the Amazon Web Services Management Console or one that supports
        API access to Amazon Web Services. When you create the SAML provider resource, you upload a SAML metadata
        document that you get from your IdP. That document includes the issuer's name, expiration information, and keys
        that can be used to validate the SAML authentication response (assertions) that the IdP sends. You must generate
        the metadata document using the identity management software that is used as your organization's IdP. This
        operation requires Signature Version 4. For more information, see Enabling SAML 2.0 federated users to access
        the Amazon Web Services Management Console and About SAML 2.0-based federation in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_saml_provider(body, request_options=request_options))

    def delete_saml_provider(
        self,
        body: ActionDeleteSamlProviderRequest | ActionDeleteSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a SAML provider resource in IAM. Deleting the provider resource from IAM does not update any roles
        that reference the SAML provider resource's ARN as a principal in their trust policies. Any attempt to assume a
        role that references a non-existent provider resource ARN fails. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_saml_provider(body, request_options=request_options))

    def get_saml_provider(
        self,
        body: ActionGetSamlProviderRequest | ActionGetSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the SAML provider metadocument that was uploaded when the IAM SAML provider resource object was
        created or updated. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_saml_provider(body, request_options=request_options))

    def list_saml_providers(
        self,
        body: ActionListSamlProvidersRequest | ActionListSamlProvidersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the SAML provider resource objects defined in IAM in the account. IAM resource-listing operations
        return a subset of the available attributes for the resource. For example, this operation does not return tags,
        even though they are an attribute of the returned object. To view all of the information for a SAML provider,
        see GetSAMLProvider. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_saml_providers(body, request_options=request_options))

    def tag_saml_provider(
        self,
        body: ActionTagSamlProviderRequest | ActionTagSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to a Security Assertion Markup Language (SAML) identity provider. For more information
        about these providers, see About SAML 2.0-based federation . If a tag with the same key name already exists,
        then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By
        assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags
        to resources to aid in organization and search. For example, you could search for all resources with the key
        name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only a SAML identity provider that has a specified tag attached. For examples of policies
        that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one
        of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and
        the resource is not created. For more information about tagging, see Tagging IAM resources in the IA

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_saml_provider(body, request_options=request_options))

    def untag_saml_provider(
        self,
        body: ActionUntagSamlProviderRequest | ActionUntagSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the specified Security Assertion Markup Language (SAML) identity provider in
        IAM. For more information about these providers, see About web identity federation. For more information about
        tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_saml_provider(body, request_options=request_options))

    def update_saml_provider(
        self,
        body: ActionUpdateSamlProviderRequest | ActionUpdateSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the metadata document, SAML encryption settings, and private keys for an existing SAML provider. To
        rotate private keys, add your new private key and then remove the old key in a separate request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_saml_provider(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SamlProviderWithRawResponse:
        return self._with_raw_response


class AsyncSamlProvider:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSamlProviderWithRawResponse(client, server, auth)

    async def create_saml_provider(
        self,
        body: ActionCreateSamlProviderRequest | ActionCreateSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM resource that describes an identity provider (IdP) that supports SAML 2.0. The SAML provider
        resource that you create with this operation can be used as a principal in an IAM role's trust policy. Such a
        policy can enable federated users who sign in using the SAML IdP to assume the role. You can create an IAM role
        that supports Web-based single sign-on (SSO) to the Amazon Web Services Management Console or one that supports
        API access to Amazon Web Services. When you create the SAML provider resource, you upload a SAML metadata
        document that you get from your IdP. That document includes the issuer's name, expiration information, and keys
        that can be used to validate the SAML authentication response (assertions) that the IdP sends. You must generate
        the metadata document using the identity management software that is used as your organization's IdP. This
        operation requires Signature Version 4. For more information, see Enabling SAML 2.0 federated users to access
        the Amazon Web Services Management Console and About SAML 2.0-based federation in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_saml_provider(body, request_options=request_options))

    async def delete_saml_provider(
        self,
        body: ActionDeleteSamlProviderRequest | ActionDeleteSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a SAML provider resource in IAM. Deleting the provider resource from IAM does not update any roles
        that reference the SAML provider resource's ARN as a principal in their trust policies. Any attempt to assume a
        role that references a non-existent provider resource ARN fails. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_saml_provider(body, request_options=request_options))

    async def get_saml_provider(
        self,
        body: ActionGetSamlProviderRequest | ActionGetSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the SAML provider metadocument that was uploaded when the IAM SAML provider resource object was
        created or updated. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_saml_provider(body, request_options=request_options))

    async def list_saml_providers(
        self,
        body: ActionListSamlProvidersRequest | ActionListSamlProvidersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the SAML provider resource objects defined in IAM in the account. IAM resource-listing operations
        return a subset of the available attributes for the resource. For example, this operation does not return tags,
        even though they are an attribute of the returned object. To view all of the information for a SAML provider,
        see GetSAMLProvider. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_saml_providers(body, request_options=request_options))

    async def tag_saml_provider(
        self,
        body: ActionTagSamlProviderRequest | ActionTagSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to a Security Assertion Markup Language (SAML) identity provider. For more information
        about these providers, see About SAML 2.0-based federation . If a tag with the same key name already exists,
        then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By
        assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags
        to resources to aid in organization and search. For example, you could search for all resources with the key
        name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only a SAML identity provider that has a specified tag attached. For examples of policies
        that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one
        of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and
        the resource is not created. For more information about tagging, see Tagging IAM resources in the IA

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_saml_provider(body, request_options=request_options))

    async def untag_saml_provider(
        self,
        body: ActionUntagSamlProviderRequest | ActionUntagSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the specified Security Assertion Markup Language (SAML) identity provider in
        IAM. For more information about these providers, see About web identity federation. For more information about
        tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_saml_provider(body, request_options=request_options))

    async def update_saml_provider(
        self,
        body: ActionUpdateSamlProviderRequest | ActionUpdateSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the metadata document, SAML encryption settings, and private keys for an existing SAML provider. To
        rotate private keys, add your new private key and then remove the old key in a separate request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_saml_provider(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSamlProviderWithRawResponse:
        return self._with_raw_response


class SamlProviderWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_saml_provider(
        self,
        body: ActionCreateSamlProviderRequest | ActionCreateSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSamlProviderErrorBody]:
        """Creates an IAM resource that describes an identity provider (IdP) that supports SAML 2.0. The SAML provider
        resource that you create with this operation can be used as a principal in an IAM role's trust policy. Such a
        policy can enable federated users who sign in using the SAML IdP to assume the role. You can create an IAM role
        that supports Web-based single sign-on (SSO) to the Amazon Web Services Management Console or one that supports
        API access to Amazon Web Services. When you create the SAML provider resource, you upload a SAML metadata
        document that you get from your IdP. That document includes the issuer's name, expiration information, and keys
        that can be used to validate the SAML authentication response (assertions) that the IdP sends. You must generate
        the metadata document using the identity management software that is used as your organization's IdP. This
        operation requires Signature Version 4. For more information, see Enabling SAML 2.0 federated users to access
        the Amazon Web Services Management Console and About SAML 2.0-based federation in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSamlProviderRequest | ActionCreateSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_saml_provider_error_mapper,
            request_options=request_options,
        )

    def delete_saml_provider(
        self,
        body: ActionDeleteSamlProviderRequest | ActionDeleteSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSamlProviderErrorBody]:
        """Deletes a SAML provider resource in IAM. Deleting the provider resource from IAM does not update any roles
        that reference the SAML provider resource's ARN as a principal in their trust policies. Any attempt to assume a
        role that references a non-existent provider resource ARN fails. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSamlProviderRequest | ActionDeleteSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_saml_provider_error_mapper,
            request_options=request_options,
        )

    def get_saml_provider(
        self,
        body: ActionGetSamlProviderRequest | ActionGetSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSamlProviderErrorBody]:
        """Returns the SAML provider metadocument that was uploaded when the IAM SAML provider resource object was
        created or updated. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetSamlProviderRequest | ActionGetSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_saml_provider_error_mapper,
            request_options=request_options,
        )

    def list_saml_providers(
        self,
        body: ActionListSamlProvidersRequest | ActionListSamlProvidersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSamlProvidersErrorBody]:
        """Lists the SAML provider resource objects defined in IAM in the account. IAM resource-listing operations
        return a subset of the available attributes for the resource. For example, this operation does not return tags,
        even though they are an attribute of the returned object. To view all of the information for a SAML provider,
        see GetSAMLProvider. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSAMLProviders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListSamlProvidersRequest | ActionListSamlProvidersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_saml_providers_error_mapper,
            request_options=request_options,
        )

    def tag_saml_provider(
        self,
        body: ActionTagSamlProviderRequest | ActionTagSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagSamlProviderErrorBody]:
        """Adds one or more tags to a Security Assertion Markup Language (SAML) identity provider. For more information
        about these providers, see About SAML 2.0-based federation . If a tag with the same key name already exists,
        then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By
        assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags
        to resources to aid in organization and search. For example, you could search for all resources with the key
        name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only a SAML identity provider that has a specified tag attached. For examples of policies
        that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one
        of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and
        the resource is not created. For more information about tagging, see Tagging IAM resources in the IA

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagSamlProviderRequest | ActionTagSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_saml_provider_error_mapper,
            request_options=request_options,
        )

    def untag_saml_provider(
        self,
        body: ActionUntagSamlProviderRequest | ActionUntagSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagSamlProviderErrorBody]:
        """Removes the specified tags from the specified Security Assertion Markup Language (SAML) identity provider in
        IAM. For more information about these providers, see About web identity federation. For more information about
        tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagSamlProviderRequest | ActionUntagSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_saml_provider_error_mapper,
            request_options=request_options,
        )

    def update_saml_provider(
        self,
        body: ActionUpdateSamlProviderRequest | ActionUpdateSamlProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSamlProviderErrorBody]:
        """Updates the metadata document, SAML encryption settings, and private keys for an existing SAML provider. To
        rotate private keys, add your new private key and then remove the old key in a separate request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateSamlProviderRequest | ActionUpdateSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_saml_provider_error_mapper,
            request_options=request_options,
        )


class AsyncSamlProviderWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_saml_provider(
        self,
        body: ActionCreateSamlProviderRequest | ActionCreateSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSamlProviderErrorBody]:
        """Creates an IAM resource that describes an identity provider (IdP) that supports SAML 2.0. The SAML provider
        resource that you create with this operation can be used as a principal in an IAM role's trust policy. Such a
        policy can enable federated users who sign in using the SAML IdP to assume the role. You can create an IAM role
        that supports Web-based single sign-on (SSO) to the Amazon Web Services Management Console or one that supports
        API access to Amazon Web Services. When you create the SAML provider resource, you upload a SAML metadata
        document that you get from your IdP. That document includes the issuer's name, expiration information, and keys
        that can be used to validate the SAML authentication response (assertions) that the IdP sends. You must generate
        the metadata document using the identity management software that is used as your organization's IdP. This
        operation requires Signature Version 4. For more information, see Enabling SAML 2.0 federated users to access
        the Amazon Web Services Management Console and About SAML 2.0-based federation in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSamlProviderRequest | ActionCreateSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_saml_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_saml_provider(
        self,
        body: ActionDeleteSamlProviderRequest | ActionDeleteSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSamlProviderErrorBody]:
        """Deletes a SAML provider resource in IAM. Deleting the provider resource from IAM does not update any roles
        that reference the SAML provider resource's ARN as a principal in their trust policies. Any attempt to assume a
        role that references a non-existent provider resource ARN fails. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSamlProviderRequest | ActionDeleteSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_saml_provider_error_mapper,
            request_options=request_options,
        )

    async def get_saml_provider(
        self,
        body: ActionGetSamlProviderRequest | ActionGetSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSamlProviderErrorBody]:
        """Returns the SAML provider metadocument that was uploaded when the IAM SAML provider resource object was
        created or updated. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetSamlProviderRequest | ActionGetSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_saml_provider_error_mapper,
            request_options=request_options,
        )

    async def list_saml_providers(
        self,
        body: ActionListSamlProvidersRequest | ActionListSamlProvidersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSamlProvidersErrorBody]:
        """Lists the SAML provider resource objects defined in IAM in the account. IAM resource-listing operations
        return a subset of the available attributes for the resource. For example, this operation does not return tags,
        even though they are an attribute of the returned object. To view all of the information for a SAML provider,
        see GetSAMLProvider. This operation requires Signature Version 4.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSAMLProviders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListSamlProvidersRequest | ActionListSamlProvidersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_saml_providers_error_mapper,
            request_options=request_options,
        )

    async def tag_saml_provider(
        self,
        body: ActionTagSamlProviderRequest | ActionTagSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagSamlProviderErrorBody]:
        """Adds one or more tags to a Security Assertion Markup Language (SAML) identity provider. For more information
        about these providers, see About SAML 2.0-based federation . If a tag with the same key name already exists,
        then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By
        assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags
        to resources to aid in organization and search. For example, you could search for all resources with the key
        name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only a SAML identity provider that has a specified tag attached. For examples of policies
        that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one
        of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and
        the resource is not created. For more information about tagging, see Tagging IAM resources in the IA

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagSamlProviderRequest | ActionTagSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_saml_provider_error_mapper,
            request_options=request_options,
        )

    async def untag_saml_provider(
        self,
        body: ActionUntagSamlProviderRequest | ActionUntagSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagSamlProviderErrorBody]:
        """Removes the specified tags from the specified Security Assertion Markup Language (SAML) identity provider in
        IAM. For more information about these providers, see About web identity federation. For more information about
        tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagSamlProviderRequest | ActionUntagSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_saml_provider_error_mapper,
            request_options=request_options,
        )

    async def update_saml_provider(
        self,
        body: ActionUpdateSamlProviderRequest | ActionUpdateSamlProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSamlProviderErrorBody]:
        """Updates the metadata document, SAML encryption settings, and private keys for an existing SAML provider. To
        rotate private keys, add your new private key and then remove the old key in a separate request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateSAMLProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateSamlProviderRequest | ActionUpdateSamlProviderRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_saml_provider_error_mapper,
            request_options=request_options,
        )
