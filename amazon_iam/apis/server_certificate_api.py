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
from ..errors.delete_server_certificate_error import (
    DeleteServerCertificateErrorBody,
    delete_server_certificate_error_mapper,
)
from ..errors.get_server_certificate_error import GetServerCertificateErrorBody, get_server_certificate_error_mapper
from ..errors.list_server_certificates_error import (
    ListServerCertificatesErrorBody,
    list_server_certificates_error_mapper,
)
from ..errors.tag_server_certificate_error import TagServerCertificateErrorBody, tag_server_certificate_error_mapper
from ..errors.untag_server_certificate_error import (
    UntagServerCertificateErrorBody,
    untag_server_certificate_error_mapper,
)
from ..errors.update_server_certificate_error import (
    UpdateServerCertificateErrorBody,
    update_server_certificate_error_mapper,
)
from ..models.action_delete_server_certificate_request import (
    ActionDeleteServerCertificateRequest,
    ActionDeleteServerCertificateRequestDict,
)
from ..models.action_get_server_certificate_request import (
    ActionGetServerCertificateRequest,
    ActionGetServerCertificateRequestDict,
)
from ..models.action_list_server_certificates_request import (
    ActionListServerCertificatesRequest,
    ActionListServerCertificatesRequestDict,
)
from ..models.action_tag_server_certificate_request import (
    ActionTagServerCertificateRequest,
    ActionTagServerCertificateRequestDict,
)
from ..models.action_untag_server_certificate_request import (
    ActionUntagServerCertificateRequest,
    ActionUntagServerCertificateRequestDict,
)
from ..models.action_update_server_certificate_request import (
    ActionUpdateServerCertificateRequest,
    ActionUpdateServerCertificateRequestDict,
)
from ..server.server import Server


class ServerCertificateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ServerCertificateApiWithRawResponse(client, server, auth)

    def delete_server_certificate(
        self,
        body: ActionDeleteServerCertificateRequest | ActionDeleteServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified server certificate. For more information about working with server certificates, see
        Working with server certificates in the IAM User Guide. This topic also includes a list of Amazon Web Services
        services that can use the server certificates that you manage with IAM. If you are using a server certificate
        with Elastic Load Balancing, deleting the certificate could have implications for your application. If Elastic
        Load Balancing doesn't detect the deletion of bound certificates, it may continue to use the certificates. This
        could cause Elastic Load Balancing to stop accepting traffic. We recommend that you remove the reference to the
        certificate from Elastic Load Balancing before using this command to delete the certificate. For more
        information, see DeleteLoadBalancerListeners in the Elastic Load Balancing API Reference.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_server_certificate(body, request_options=request_options))

    def get_server_certificate(
        self,
        body: ActionGetServerCertificateRequest | ActionGetServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified server certificate stored in IAM. For more information about
        working with server certificates, see Working with server certificates in the IAM User Guide. This topic
        includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_server_certificate(body, request_options=request_options))

    def list_server_certificates(
        self,
        body: ActionListServerCertificatesRequest | ActionListServerCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the server certificates stored in IAM that have the specified path prefix. If none exist, the operation
        returns an empty list. You can paginate the results using the MaxItems and Marker parameters. For more
        information about working with server certificates, see Working with server certificates in the IAM User Guide.
        This topic also includes a list of Amazon Web Services services that can use the server certificates that you
        manage with IAM. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for a servercertificate, see GetServerCertificate.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_server_certificates(body, request_options=request_options))

    def tag_server_certificate(
        self,
        body: ActionTagServerCertificateRequest | ActionTagServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM server certificate. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. For certificates in a Region supported by Certificate Manager (ACM), we
        recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your
        server certificates. For more information about IAM server certificates, Working with server certificates in the
        IAM User Guide. A tag consists of a key name and an associated value. By assigning tags to your resources, you
        can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization
        and search. For example, you could search for all resources with the key name Project and the value
        MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access
        control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to
        only a server certificate that has a specified tag attached. For examples of policies that show how to use tags
        to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to hel

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_server_certificate(body, request_options=request_options))

    def untag_server_certificate(
        self,
        body: ActionUntagServerCertificateRequest | ActionUntagServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the IAM server certificate. For more information about tagging, see Tagging
        IAM resources in the IAM User Guide. For certificates in a Region supported by Certificate Manager (ACM), we
        recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your
        server certificates. For more information about IAM server certificates, Working with server certificates in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_server_certificate(body, request_options=request_options))

    def update_server_certificate(
        self,
        body: ActionUpdateServerCertificateRequest | ActionUpdateServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name and/or the path of the specified server certificate stored in IAM. For more information
        about working with server certificates, see Working with server certificates in the IAM User Guide. This topic
        also includes a list of Amazon Web Services services that can use the server certificates that you manage with
        IAM. You should understand the implications of changing a server certificate's path or name. For more
        information, see Renaming a server certificate in the IAM User Guide. The person making the request (the
        principal), must have permission to change the server certificate with the old name and the new name. For
        example, to change the certificate named ProductionCert to ProdCert, the principal must have a policy that
        allows them to update both certificates. If the principal has permission to update the ProductionCert group, but
        not the ProdCert certificate, then the update fails. For more information about permissions, see Access
        management in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_server_certificate(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ServerCertificateApiWithRawResponse:
        return self._with_raw_response


class AsyncServerCertificateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncServerCertificateApiWithRawResponse(client, server, auth)

    async def delete_server_certificate(
        self,
        body: ActionDeleteServerCertificateRequest | ActionDeleteServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified server certificate. For more information about working with server certificates, see
        Working with server certificates in the IAM User Guide. This topic also includes a list of Amazon Web Services
        services that can use the server certificates that you manage with IAM. If you are using a server certificate
        with Elastic Load Balancing, deleting the certificate could have implications for your application. If Elastic
        Load Balancing doesn't detect the deletion of bound certificates, it may continue to use the certificates. This
        could cause Elastic Load Balancing to stop accepting traffic. We recommend that you remove the reference to the
        certificate from Elastic Load Balancing before using this command to delete the certificate. For more
        information, see DeleteLoadBalancerListeners in the Elastic Load Balancing API Reference.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_server_certificate(body, request_options=request_options))

    async def get_server_certificate(
        self,
        body: ActionGetServerCertificateRequest | ActionGetServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified server certificate stored in IAM. For more information about
        working with server certificates, see Working with server certificates in the IAM User Guide. This topic
        includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_server_certificate(body, request_options=request_options))

    async def list_server_certificates(
        self,
        body: ActionListServerCertificatesRequest | ActionListServerCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the server certificates stored in IAM that have the specified path prefix. If none exist, the operation
        returns an empty list. You can paginate the results using the MaxItems and Marker parameters. For more
        information about working with server certificates, see Working with server certificates in the IAM User Guide.
        This topic also includes a list of Amazon Web Services services that can use the server certificates that you
        manage with IAM. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for a servercertificate, see GetServerCertificate.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_server_certificates(body, request_options=request_options))

    async def tag_server_certificate(
        self,
        body: ActionTagServerCertificateRequest | ActionTagServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM server certificate. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. For certificates in a Region supported by Certificate Manager (ACM), we
        recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your
        server certificates. For more information about IAM server certificates, Working with server certificates in the
        IAM User Guide. A tag consists of a key name and an associated value. By assigning tags to your resources, you
        can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization
        and search. For example, you could search for all resources with the key name Project and the value
        MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access
        control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to
        only a server certificate that has a specified tag attached. For examples of policies that show how to use tags
        to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to hel

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_server_certificate(body, request_options=request_options))

    async def untag_server_certificate(
        self,
        body: ActionUntagServerCertificateRequest | ActionUntagServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the IAM server certificate. For more information about tagging, see Tagging
        IAM resources in the IAM User Guide. For certificates in a Region supported by Certificate Manager (ACM), we
        recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your
        server certificates. For more information about IAM server certificates, Working with server certificates in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_server_certificate(body, request_options=request_options))

    async def update_server_certificate(
        self,
        body: ActionUpdateServerCertificateRequest | ActionUpdateServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name and/or the path of the specified server certificate stored in IAM. For more information
        about working with server certificates, see Working with server certificates in the IAM User Guide. This topic
        also includes a list of Amazon Web Services services that can use the server certificates that you manage with
        IAM. You should understand the implications of changing a server certificate's path or name. For more
        information, see Renaming a server certificate in the IAM User Guide. The person making the request (the
        principal), must have permission to change the server certificate with the old name and the new name. For
        example, to change the certificate named ProductionCert to ProdCert, the principal must have a policy that
        allows them to update both certificates. If the principal has permission to update the ProductionCert group, but
        not the ProdCert certificate, then the update fails. For more information about permissions, see Access
        management in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_server_certificate(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncServerCertificateApiWithRawResponse:
        return self._with_raw_response


class ServerCertificateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_server_certificate(
        self,
        body: ActionDeleteServerCertificateRequest | ActionDeleteServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServerCertificateErrorBody]:
        """Deletes the specified server certificate. For more information about working with server certificates, see
        Working with server certificates in the IAM User Guide. This topic also includes a list of Amazon Web Services
        services that can use the server certificates that you manage with IAM. If you are using a server certificate
        with Elastic Load Balancing, deleting the certificate could have implications for your application. If Elastic
        Load Balancing doesn't detect the deletion of bound certificates, it may continue to use the certificates. This
        could cause Elastic Load Balancing to stop accepting traffic. We recommend that you remove the reference to the
        certificate from Elastic Load Balancing before using this command to delete the certificate. For more
        information, see DeleteLoadBalancerListeners in the Elastic Load Balancing API Reference.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteServerCertificateRequest | ActionDeleteServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_server_certificate_error_mapper,
            request_options=request_options,
        )

    def get_server_certificate(
        self,
        body: ActionGetServerCertificateRequest | ActionGetServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServerCertificateErrorBody]:
        """Retrieves information about the specified server certificate stored in IAM. For more information about
        working with server certificates, see Working with server certificates in the IAM User Guide. This topic
        includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetServerCertificateRequest | ActionGetServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_server_certificate_error_mapper,
            request_options=request_options,
        )

    def list_server_certificates(
        self,
        body: ActionListServerCertificatesRequest | ActionListServerCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListServerCertificatesErrorBody]:
        """Lists the server certificates stored in IAM that have the specified path prefix. If none exist, the operation
        returns an empty list. You can paginate the results using the MaxItems and Marker parameters. For more
        information about working with server certificates, see Working with server certificates in the IAM User Guide.
        This topic also includes a list of Amazon Web Services services that can use the server certificates that you
        manage with IAM. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for a servercertificate, see GetServerCertificate.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListServerCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListServerCertificatesRequest | ActionListServerCertificatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_server_certificates_error_mapper,
            request_options=request_options,
        )

    def tag_server_certificate(
        self,
        body: ActionTagServerCertificateRequest | ActionTagServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagServerCertificateErrorBody]:
        """Adds one or more tags to an IAM server certificate. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. For certificates in a Region supported by Certificate Manager (ACM), we
        recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your
        server certificates. For more information about IAM server certificates, Working with server certificates in the
        IAM User Guide. A tag consists of a key name and an associated value. By assigning tags to your resources, you
        can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization
        and search. For example, you could search for all resources with the key name Project and the value
        MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access
        control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to
        only a server certificate that has a specified tag attached. For examples of policies that show how to use tags
        to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to hel

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionTagServerCertificateRequest | ActionTagServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_server_certificate_error_mapper,
            request_options=request_options,
        )

    def untag_server_certificate(
        self,
        body: ActionUntagServerCertificateRequest | ActionUntagServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagServerCertificateErrorBody]:
        """Removes the specified tags from the IAM server certificate. For more information about tagging, see Tagging
        IAM resources in the IAM User Guide. For certificates in a Region supported by Certificate Manager (ACM), we
        recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your
        server certificates. For more information about IAM server certificates, Working with server certificates in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUntagServerCertificateRequest | ActionUntagServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_server_certificate_error_mapper,
            request_options=request_options,
        )

    def update_server_certificate(
        self,
        body: ActionUpdateServerCertificateRequest | ActionUpdateServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServerCertificateErrorBody]:
        """Updates the name and/or the path of the specified server certificate stored in IAM. For more information
        about working with server certificates, see Working with server certificates in the IAM User Guide. This topic
        also includes a list of Amazon Web Services services that can use the server certificates that you manage with
        IAM. You should understand the implications of changing a server certificate's path or name. For more
        information, see Renaming a server certificate in the IAM User Guide. The person making the request (the
        principal), must have permission to change the server certificate with the old name and the new name. For
        example, to change the certificate named ProductionCert to ProdCert, the principal must have a policy that
        allows them to update both certificates. If the principal has permission to update the ProductionCert group, but
        not the ProdCert certificate, then the update fails. For more information about permissions, see Access
        management in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateServerCertificateRequest | ActionUpdateServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_server_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncServerCertificateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_server_certificate(
        self,
        body: ActionDeleteServerCertificateRequest | ActionDeleteServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServerCertificateErrorBody]:
        """Deletes the specified server certificate. For more information about working with server certificates, see
        Working with server certificates in the IAM User Guide. This topic also includes a list of Amazon Web Services
        services that can use the server certificates that you manage with IAM. If you are using a server certificate
        with Elastic Load Balancing, deleting the certificate could have implications for your application. If Elastic
        Load Balancing doesn't detect the deletion of bound certificates, it may continue to use the certificates. This
        could cause Elastic Load Balancing to stop accepting traffic. We recommend that you remove the reference to the
        certificate from Elastic Load Balancing before using this command to delete the certificate. For more
        information, see DeleteLoadBalancerListeners in the Elastic Load Balancing API Reference.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteServerCertificateRequest | ActionDeleteServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_server_certificate_error_mapper,
            request_options=request_options,
        )

    async def get_server_certificate(
        self,
        body: ActionGetServerCertificateRequest | ActionGetServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServerCertificateErrorBody]:
        """Retrieves information about the specified server certificate stored in IAM. For more information about
        working with server certificates, see Working with server certificates in the IAM User Guide. This topic
        includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetServerCertificateRequest | ActionGetServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_server_certificate_error_mapper,
            request_options=request_options,
        )

    async def list_server_certificates(
        self,
        body: ActionListServerCertificatesRequest | ActionListServerCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListServerCertificatesErrorBody]:
        """Lists the server certificates stored in IAM that have the specified path prefix. If none exist, the operation
        returns an empty list. You can paginate the results using the MaxItems and Marker parameters. For more
        information about working with server certificates, see Working with server certificates in the IAM User Guide.
        This topic also includes a list of Amazon Web Services services that can use the server certificates that you
        manage with IAM. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for a servercertificate, see GetServerCertificate.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListServerCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListServerCertificatesRequest | ActionListServerCertificatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_server_certificates_error_mapper,
            request_options=request_options,
        )

    async def tag_server_certificate(
        self,
        body: ActionTagServerCertificateRequest | ActionTagServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagServerCertificateErrorBody]:
        """Adds one or more tags to an IAM server certificate. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. For certificates in a Region supported by Certificate Manager (ACM), we
        recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your
        server certificates. For more information about IAM server certificates, Working with server certificates in the
        IAM User Guide. A tag consists of a key name and an associated value. By assigning tags to your resources, you
        can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization
        and search. For example, you could search for all resources with the key name Project and the value
        MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access
        control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to
        only a server certificate that has a specified tag attached. For examples of policies that show how to use tags
        to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to hel

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionTagServerCertificateRequest | ActionTagServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_server_certificate_error_mapper,
            request_options=request_options,
        )

    async def untag_server_certificate(
        self,
        body: ActionUntagServerCertificateRequest | ActionUntagServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagServerCertificateErrorBody]:
        """Removes the specified tags from the IAM server certificate. For more information about tagging, see Tagging
        IAM resources in the IAM User Guide. For certificates in a Region supported by Certificate Manager (ACM), we
        recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your
        server certificates. For more information about IAM server certificates, Working with server certificates in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUntagServerCertificateRequest | ActionUntagServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_server_certificate_error_mapper,
            request_options=request_options,
        )

    async def update_server_certificate(
        self,
        body: ActionUpdateServerCertificateRequest | ActionUpdateServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServerCertificateErrorBody]:
        """Updates the name and/or the path of the specified server certificate stored in IAM. For more information
        about working with server certificates, see Working with server certificates in the IAM User Guide. This topic
        also includes a list of Amazon Web Services services that can use the server certificates that you manage with
        IAM. You should understand the implications of changing a server certificate's path or name. For more
        information, see Renaming a server certificate in the IAM User Guide. The person making the request (the
        principal), must have permission to change the server certificate with the old name and the new name. For
        example, to change the certificate named ProductionCert to ProdCert, the principal must have a policy that
        allows them to update both certificates. If the principal has permission to update the ProductionCert group, but
        not the ProdCert certificate, then the update fails. For more information about permissions, see Access
        management in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateServerCertificateRequest | ActionUpdateServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_server_certificate_error_mapper,
            request_options=request_options,
        )
