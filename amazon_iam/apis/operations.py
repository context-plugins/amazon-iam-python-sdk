from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    form_body,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.acquire_role_error import AcquireRoleErrorBody, acquire_role_error_mapper
from ..errors.add_client_id_to_open_id_connect_provider_error import (
    AddClientIdToOpenIdConnectProviderErrorBody,
    add_client_id_to_open_id_connect_provider_error_mapper,
)
from ..errors.assume_role_error import AssumeRoleErrorBody, assume_role_error_mapper
from ..errors.assume_role_with_saml_error import AssumeRoleWithSamlErrorBody, assume_role_with_saml_error_mapper
from ..errors.assume_role_with_web_identity_error import (
    AssumeRoleWithWebIdentityErrorBody,
    assume_role_with_web_identity_error_mapper,
)
from ..errors.assume_root_error import AssumeRootErrorBody, assume_root_error_mapper
from ..errors.change_password_error import ChangePasswordErrorBody, change_password_error_mapper
from ..errors.create_account_alias_error import CreateAccountAliasErrorBody, create_account_alias_error_mapper
from ..errors.create_profile_error import CreateProfileErrorBody, create_profile_error_mapper
from ..errors.create_service_linked_role_error import (
    CreateServiceLinkedRoleErrorBody,
    create_service_linked_role_error_mapper,
)
from ..errors.create_trust_anchor_error import CreateTrustAnchorErrorBody, create_trust_anchor_error_mapper
from ..errors.deactivate_mfa_device_error import DeactivateMfaDeviceErrorBody, deactivate_mfa_device_error_mapper
from ..errors.decode_authorization_message_error import (
    DecodeAuthorizationMessageErrorBody,
    decode_authorization_message_error_mapper,
)
from ..errors.delete_account_alias_error import DeleteAccountAliasErrorBody, delete_account_alias_error_mapper
from ..errors.delete_attribute_mapping_error import (
    DeleteAttributeMappingErrorBody,
    delete_attribute_mapping_error_mapper,
)
from ..errors.delete_role_permissions_boundary_error import (
    DeleteRolePermissionsBoundaryErrorBody,
    delete_role_permissions_boundary_error_mapper,
)
from ..errors.delete_service_linked_role_error import (
    DeleteServiceLinkedRoleErrorBody,
    delete_service_linked_role_error_mapper,
)
from ..errors.delete_user_permissions_boundary_error import (
    DeleteUserPermissionsBoundaryErrorBody,
    delete_user_permissions_boundary_error_mapper,
)
from ..errors.disable_organizations_root_credentials_management_error import (
    DisableOrganizationsRootCredentialsManagementErrorBody,
    disable_organizations_root_credentials_management_error_mapper,
)
from ..errors.disable_organizations_root_sessions_error import (
    DisableOrganizationsRootSessionsErrorBody,
    disable_organizations_root_sessions_error_mapper,
)
from ..errors.disable_outbound_web_identity_federation_error import (
    DisableOutboundWebIdentityFederationErrorBody,
    disable_outbound_web_identity_federation_error_mapper,
)
from ..errors.enable_organizations_root_credentials_management_error import (
    EnableOrganizationsRootCredentialsManagementErrorBody,
    enable_organizations_root_credentials_management_error_mapper,
)
from ..errors.enable_organizations_root_sessions_error import (
    EnableOrganizationsRootSessionsErrorBody,
    enable_organizations_root_sessions_error_mapper,
)
from ..errors.enable_outbound_web_identity_federation_error import (
    EnableOutboundWebIdentityFederationErrorBody,
    enable_outbound_web_identity_federation_error_mapper,
)
from ..errors.generate_credential_report_error import (
    GenerateCredentialReportErrorBody,
    generate_credential_report_error_mapper,
)
from ..errors.generate_organizations_access_report_error import (
    GenerateOrganizationsAccessReportErrorBody,
    generate_organizations_access_report_error_mapper,
)
from ..errors.get_account_authorization_details_error import (
    GetAccountAuthorizationDetailsErrorBody,
    get_account_authorization_details_error_mapper,
)
from ..errors.get_account_properties_error import GetAccountPropertiesErrorBody, get_account_properties_error_mapper
from ..errors.get_account_summary_error import GetAccountSummaryErrorBody, get_account_summary_error_mapper
from ..errors.get_context_keys_for_custom_policy_error import (
    GetContextKeysForCustomPolicyErrorBody,
    get_context_keys_for_custom_policy_error_mapper,
)
from ..errors.get_context_keys_for_principal_policy_error import (
    GetContextKeysForPrincipalPolicyErrorBody,
    get_context_keys_for_principal_policy_error_mapper,
)
from ..errors.get_credential_report_error import GetCredentialReportErrorBody, get_credential_report_error_mapper
from ..errors.get_delegated_access_token_error import (
    GetDelegatedAccessTokenErrorBody,
    get_delegated_access_token_error_mapper,
)
from ..errors.get_federation_token_error import GetFederationTokenErrorBody, get_federation_token_error_mapper
from ..errors.get_human_readable_summary_error import (
    GetHumanReadableSummaryErrorBody,
    get_human_readable_summary_error_mapper,
)
from ..errors.get_organizations_access_report_error import (
    GetOrganizationsAccessReportErrorBody,
    get_organizations_access_report_error_mapper,
)
from ..errors.get_outbound_web_identity_federation_info_error import (
    GetOutboundWebIdentityFederationInfoErrorBody,
    get_outbound_web_identity_federation_info_error_mapper,
)
from ..errors.get_role_template_version_error import (
    GetRoleTemplateVersionErrorBody,
    get_role_template_version_error_mapper,
)
from ..errors.get_service_linked_role_deletion_status_error import (
    GetServiceLinkedRoleDeletionStatusErrorBody,
    get_service_linked_role_deletion_status_error_mapper,
)
from ..errors.get_session_token_error import GetSessionTokenErrorBody, get_session_token_error_mapper
from ..errors.get_subject_error import GetSubjectErrorBody, get_subject_error_mapper
from ..errors.get_web_identity_token_error import GetWebIdentityTokenErrorBody, get_web_identity_token_error_mapper
from ..errors.import_crl2_error import ImportCrl2ErrorBody, import_crl2_error_mapper
from ..errors.list_account_aliases_error import ListAccountAliasesErrorBody, list_account_aliases_error_mapper
from ..errors.list_attached_group_policies_error import (
    ListAttachedGroupPoliciesErrorBody,
    list_attached_group_policies_error_mapper,
)
from ..errors.list_attached_role_policies_error import (
    ListAttachedRolePoliciesErrorBody,
    list_attached_role_policies_error_mapper,
)
from ..errors.list_attached_user_policies_error import (
    ListAttachedUserPoliciesErrorBody,
    list_attached_user_policies_error_mapper,
)
from ..errors.list_crls2_error import ListCrls2ErrorBody, list_crls2_error_mapper
from ..errors.list_entities_for_policy_error import (
    ListEntitiesForPolicyErrorBody,
    list_entities_for_policy_error_mapper,
)
from ..errors.list_instance_profile_tags_error import (
    ListInstanceProfileTagsErrorBody,
    list_instance_profile_tags_error_mapper,
)
from ..errors.list_mfa_device_tags_error import ListMfaDeviceTagsErrorBody, list_mfa_device_tags_error_mapper
from ..errors.list_open_id_connect_provider_tags_error import (
    ListOpenIdConnectProviderTagsErrorBody,
    list_open_id_connect_provider_tags_error_mapper,
)
from ..errors.list_organizations_features_error import (
    ListOrganizationsFeaturesErrorBody,
    list_organizations_features_error_mapper,
)
from ..errors.list_policies_granting_service_access_error import (
    ListPoliciesGrantingServiceAccessErrorBody,
    list_policies_granting_service_access_error_mapper,
)
from ..errors.list_policy_tags_error import ListPolicyTagsErrorBody, list_policy_tags_error_mapper
from ..errors.list_profiles_error import ListProfilesErrorBody, list_profiles_error_mapper
from ..errors.list_role_tags_error import ListRoleTagsErrorBody, list_role_tags_error_mapper
from ..errors.list_saml_provider_tags_error import ListSamlProviderTagsErrorBody, list_saml_provider_tags_error_mapper
from ..errors.list_server_certificate_tags_error import (
    ListServerCertificateTagsErrorBody,
    list_server_certificate_tags_error_mapper,
)
from ..errors.list_subjects_error import ListSubjectsErrorBody, list_subjects_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.list_trust_anchors_error import ListTrustAnchorsErrorBody, list_trust_anchors_error_mapper
from ..errors.list_user_tags_error import ListUserTagsErrorBody, list_user_tags_error_mapper
from ..errors.put_account_properties_error import PutAccountPropertiesErrorBody, put_account_properties_error_mapper
from ..errors.put_attribute_mapping_error import PutAttributeMappingErrorBody, put_attribute_mapping_error_mapper
from ..errors.put_notification_settings_error import (
    PutNotificationSettingsErrorBody,
    put_notification_settings_error_mapper,
)
from ..errors.put_role_permissions_boundary_error import (
    PutRolePermissionsBoundaryErrorBody,
    put_role_permissions_boundary_error_mapper,
)
from ..errors.put_user_permissions_boundary_error import (
    PutUserPermissionsBoundaryErrorBody,
    put_user_permissions_boundary_error_mapper,
)
from ..errors.remove_client_id_from_open_id_connect_provider_error import (
    RemoveClientIdFromOpenIdConnectProviderErrorBody,
    remove_client_id_from_open_id_connect_provider_error_mapper,
)
from ..errors.reset_notification_settings_error import (
    ResetNotificationSettingsErrorBody,
    reset_notification_settings_error_mapper,
)
from ..errors.resync_mfa_device_error import ResyncMfaDeviceErrorBody, resync_mfa_device_error_mapper
from ..errors.send_delegation_token_error import SendDelegationTokenErrorBody, send_delegation_token_error_mapper
from ..errors.set_default_policy_version_error import (
    SetDefaultPolicyVersionErrorBody,
    set_default_policy_version_error_mapper,
)
from ..errors.set_security_token_service_preferences_error import (
    SetSecurityTokenServicePreferencesErrorBody,
    set_security_token_service_preferences_error_mapper,
)
from ..errors.simulate_custom_policy_error import SimulateCustomPolicyErrorBody, simulate_custom_policy_error_mapper
from ..errors.simulate_principal_policy_error import (
    SimulatePrincipalPolicyErrorBody,
    simulate_principal_policy_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_assume_role_policy_error import (
    UpdateAssumeRolePolicyErrorBody,
    update_assume_role_policy_error_mapper,
)
from ..errors.update_open_id_connect_provider_thumbprint_error import (
    UpdateOpenIdConnectProviderThumbprintErrorBody,
    update_open_id_connect_provider_thumbprint_error_mapper,
)
from ..errors.update_role_description_error import UpdateRoleDescriptionErrorBody, update_role_description_error_mapper
from ..errors.upload_server_certificate_error import (
    UploadServerCertificateErrorBody,
    upload_server_certificate_error_mapper,
)
from ..errors.upload_signing_certificate_error import (
    UploadSigningCertificateErrorBody,
    upload_signing_certificate_error_mapper,
)
from ..errors.upload_ssh_public_key_error import UploadSshPublicKeyErrorBody, upload_ssh_public_key_error_mapper
from ..models.action_acquire_role_request import ActionAcquireRoleRequest, ActionAcquireRoleRequestDict
from ..models.action_add_client_id_to_open_id_connect_provider_request import (
    ActionAddClientIdToOpenIdConnectProviderRequest,
    ActionAddClientIdToOpenIdConnectProviderRequestDict,
)
from ..models.action_assume_role_request import ActionAssumeRoleRequest, ActionAssumeRoleRequestDict
from ..models.action_assume_role_with_saml_request import (
    ActionAssumeRoleWithSamlRequest,
    ActionAssumeRoleWithSamlRequestDict,
)
from ..models.action_assume_role_with_web_identity_request import (
    ActionAssumeRoleWithWebIdentityRequest,
    ActionAssumeRoleWithWebIdentityRequestDict,
)
from ..models.action_assume_root_request import ActionAssumeRootRequest, ActionAssumeRootRequestDict
from ..models.action_change_password_request import ActionChangePasswordRequest, ActionChangePasswordRequestDict
from ..models.action_create_account_alias_request import (
    ActionCreateAccountAliasRequest,
    ActionCreateAccountAliasRequestDict,
)
from ..models.action_create_service_linked_role_request import (
    ActionCreateServiceLinkedRoleRequest,
    ActionCreateServiceLinkedRoleRequestDict,
)
from ..models.action_deactivate_mfa_device_request import (
    ActionDeactivateMfaDeviceRequest,
    ActionDeactivateMfaDeviceRequestDict,
)
from ..models.action_decode_authorization_message_request import (
    ActionDecodeAuthorizationMessageRequest,
    ActionDecodeAuthorizationMessageRequestDict,
)
from ..models.action_delete_account_alias_request import (
    ActionDeleteAccountAliasRequest,
    ActionDeleteAccountAliasRequestDict,
)
from ..models.action_delete_role_permissions_boundary_request import (
    ActionDeleteRolePermissionsBoundaryRequest,
    ActionDeleteRolePermissionsBoundaryRequestDict,
)
from ..models.action_delete_service_linked_role_request import (
    ActionDeleteServiceLinkedRoleRequest,
    ActionDeleteServiceLinkedRoleRequestDict,
)
from ..models.action_delete_user_permissions_boundary_request import (
    ActionDeleteUserPermissionsBoundaryRequest,
    ActionDeleteUserPermissionsBoundaryRequestDict,
)
from ..models.action_disable_organizations_root_credentials_management_request import (
    ActionDisableOrganizationsRootCredentialsManagementRequest,
    ActionDisableOrganizationsRootCredentialsManagementRequestDict,
)
from ..models.action_disable_organizations_root_sessions_request import (
    ActionDisableOrganizationsRootSessionsRequest,
    ActionDisableOrganizationsRootSessionsRequestDict,
)
from ..models.action_disable_outbound_web_identity_federation_request import (
    ActionDisableOutboundWebIdentityFederationRequest,
    ActionDisableOutboundWebIdentityFederationRequestDict,
)
from ..models.action_enable_organizations_root_credentials_management_request import (
    ActionEnableOrganizationsRootCredentialsManagementRequest,
    ActionEnableOrganizationsRootCredentialsManagementRequestDict,
)
from ..models.action_enable_organizations_root_sessions_request import (
    ActionEnableOrganizationsRootSessionsRequest,
    ActionEnableOrganizationsRootSessionsRequestDict,
)
from ..models.action_enable_outbound_web_identity_federation_request import (
    ActionEnableOutboundWebIdentityFederationRequest,
    ActionEnableOutboundWebIdentityFederationRequestDict,
)
from ..models.action_generate_credential_report_request import (
    ActionGenerateCredentialReportRequest,
    ActionGenerateCredentialReportRequestDict,
)
from ..models.action_generate_organizations_access_report_request import (
    ActionGenerateOrganizationsAccessReportRequest,
    ActionGenerateOrganizationsAccessReportRequestDict,
)
from ..models.action_get_access_key_info_request import ActionGetAccessKeyInfoRequest, ActionGetAccessKeyInfoRequestDict
from ..models.action_get_access_key_last_used_request import (
    ActionGetAccessKeyLastUsedRequest,
    ActionGetAccessKeyLastUsedRequestDict,
)
from ..models.action_get_account_authorization_details_request import (
    ActionGetAccountAuthorizationDetailsRequest,
    ActionGetAccountAuthorizationDetailsRequestDict,
)
from ..models.action_get_account_properties_request import (
    ActionGetAccountPropertiesRequest,
    ActionGetAccountPropertiesRequestDict,
)
from ..models.action_get_account_summary_request import (
    ActionGetAccountSummaryRequest,
    ActionGetAccountSummaryRequestDict,
)
from ..models.action_get_caller_identity_request import (
    ActionGetCallerIdentityRequest,
    ActionGetCallerIdentityRequestDict,
)
from ..models.action_get_context_keys_for_custom_policy_request import (
    ActionGetContextKeysForCustomPolicyRequest,
    ActionGetContextKeysForCustomPolicyRequestDict,
)
from ..models.action_get_context_keys_for_principal_policy_request import (
    ActionGetContextKeysForPrincipalPolicyRequest,
    ActionGetContextKeysForPrincipalPolicyRequestDict,
)
from ..models.action_get_credential_report_request import (
    ActionGetCredentialReportRequest,
    ActionGetCredentialReportRequestDict,
)
from ..models.action_get_delegated_access_token_request import (
    ActionGetDelegatedAccessTokenRequest,
    ActionGetDelegatedAccessTokenRequestDict,
)
from ..models.action_get_federation_token_request import (
    ActionGetFederationTokenRequest,
    ActionGetFederationTokenRequestDict,
)
from ..models.action_get_human_readable_summary_request import (
    ActionGetHumanReadableSummaryRequest,
    ActionGetHumanReadableSummaryRequestDict,
)
from ..models.action_get_organizations_access_report_request import (
    ActionGetOrganizationsAccessReportRequest,
    ActionGetOrganizationsAccessReportRequestDict,
)
from ..models.action_get_outbound_web_identity_federation_info_request import (
    ActionGetOutboundWebIdentityFederationInfoRequest,
    ActionGetOutboundWebIdentityFederationInfoRequestDict,
)
from ..models.action_get_role_template_version_request import (
    ActionGetRoleTemplateVersionRequest,
    ActionGetRoleTemplateVersionRequestDict,
)
from ..models.action_get_service_linked_role_deletion_status_request import (
    ActionGetServiceLinkedRoleDeletionStatusRequest,
    ActionGetServiceLinkedRoleDeletionStatusRequestDict,
)
from ..models.action_get_session_token_request import ActionGetSessionTokenRequest, ActionGetSessionTokenRequestDict
from ..models.action_get_web_identity_token_request import (
    ActionGetWebIdentityTokenRequest,
    ActionGetWebIdentityTokenRequestDict,
)
from ..models.action_list_account_aliases_request import (
    ActionListAccountAliasesRequest,
    ActionListAccountAliasesRequestDict,
)
from ..models.action_list_attached_group_policies_request import (
    ActionListAttachedGroupPoliciesRequest,
    ActionListAttachedGroupPoliciesRequestDict,
)
from ..models.action_list_attached_role_policies_request import (
    ActionListAttachedRolePoliciesRequest,
    ActionListAttachedRolePoliciesRequestDict,
)
from ..models.action_list_attached_user_policies_request import (
    ActionListAttachedUserPoliciesRequest,
    ActionListAttachedUserPoliciesRequestDict,
)
from ..models.action_list_entities_for_policy_request import (
    ActionListEntitiesForPolicyRequest,
    ActionListEntitiesForPolicyRequestDict,
)
from ..models.action_list_instance_profile_tags_request import (
    ActionListInstanceProfileTagsRequest,
    ActionListInstanceProfileTagsRequestDict,
)
from ..models.action_list_mfa_device_tags_request import (
    ActionListMfaDeviceTagsRequest,
    ActionListMfaDeviceTagsRequestDict,
)
from ..models.action_list_open_id_connect_provider_tags_request import (
    ActionListOpenIdConnectProviderTagsRequest,
    ActionListOpenIdConnectProviderTagsRequestDict,
)
from ..models.action_list_organizations_features_request import (
    ActionListOrganizationsFeaturesRequest,
    ActionListOrganizationsFeaturesRequestDict,
)
from ..models.action_list_policies_granting_service_access_request import (
    ActionListPoliciesGrantingServiceAccessRequest,
    ActionListPoliciesGrantingServiceAccessRequestDict,
)
from ..models.action_list_policy_tags_request import ActionListPolicyTagsRequest, ActionListPolicyTagsRequestDict
from ..models.action_list_role_tags_request import ActionListRoleTagsRequest, ActionListRoleTagsRequestDict
from ..models.action_list_saml_provider_tags_request import (
    ActionListSamlProviderTagsRequest,
    ActionListSamlProviderTagsRequestDict,
)
from ..models.action_list_server_certificate_tags_request import (
    ActionListServerCertificateTagsRequest,
    ActionListServerCertificateTagsRequestDict,
)
from ..models.action_list_user_tags_request import ActionListUserTagsRequest, ActionListUserTagsRequestDict
from ..models.action_put_account_properties_request import (
    ActionPutAccountPropertiesRequest,
    ActionPutAccountPropertiesRequestDict,
)
from ..models.action_put_role_permissions_boundary_request import (
    ActionPutRolePermissionsBoundaryRequest,
    ActionPutRolePermissionsBoundaryRequestDict,
)
from ..models.action_put_user_permissions_boundary_request import (
    ActionPutUserPermissionsBoundaryRequest,
    ActionPutUserPermissionsBoundaryRequestDict,
)
from ..models.action_remove_client_id_from_open_id_connect_provider_request import (
    ActionRemoveClientIdFromOpenIdConnectProviderRequest,
    ActionRemoveClientIdFromOpenIdConnectProviderRequestDict,
)
from ..models.action_resync_mfa_device_request import ActionResyncMfaDeviceRequest, ActionResyncMfaDeviceRequestDict
from ..models.action_send_delegation_token_request import (
    ActionSendDelegationTokenRequest,
    ActionSendDelegationTokenRequestDict,
)
from ..models.action_set_default_policy_version_request import (
    ActionSetDefaultPolicyVersionRequest,
    ActionSetDefaultPolicyVersionRequestDict,
)
from ..models.action_set_security_token_service_preferences_request import (
    ActionSetSecurityTokenServicePreferencesRequest,
    ActionSetSecurityTokenServicePreferencesRequestDict,
)
from ..models.action_simulate_custom_policy_request import (
    ActionSimulateCustomPolicyRequest,
    ActionSimulateCustomPolicyRequestDict,
)
from ..models.action_simulate_principal_policy_request import (
    ActionSimulatePrincipalPolicyRequest,
    ActionSimulatePrincipalPolicyRequestDict,
)
from ..models.action_update_assume_role_policy_request import (
    ActionUpdateAssumeRolePolicyRequest,
    ActionUpdateAssumeRolePolicyRequestDict,
)
from ..models.action_update_open_id_connect_provider_thumbprint_request import (
    ActionUpdateOpenIdConnectProviderThumbprintRequest,
    ActionUpdateOpenIdConnectProviderThumbprintRequestDict,
)
from ..models.action_update_role_description_request import (
    ActionUpdateRoleDescriptionRequest,
    ActionUpdateRoleDescriptionRequestDict,
)
from ..models.action_upload_server_certificate_request import (
    ActionUploadServerCertificateRequest,
    ActionUploadServerCertificateRequestDict,
)
from ..models.action_upload_signing_certificate_request import (
    ActionUploadSigningCertificateRequest,
    ActionUploadSigningCertificateRequestDict,
)
from ..models.action_upload_ssh_public_key_request import (
    ActionUploadSshPublicKeyRequest,
    ActionUploadSshPublicKeyRequestDict,
)
from ..models.crl_detail_response import CrlDetailResponse
from ..models.crls_request import CrlsRequest, CrlsRequestDict
from ..models.delete_attribute_mapping_response import DeleteAttributeMappingResponse
from ..models.list_crls_response import ListCrlsResponse
from ..models.list_profiles_response import ListProfilesResponse
from ..models.list_subjects_response import ListSubjectsResponse
from ..models.list_tags_for_resource_response import ListTagsForResourceResponse
from ..models.list_trust_anchors_response import ListTrustAnchorsResponse
from ..models.profile_detail_response import ProfileDetailResponse
from ..models.profiles_mappings_request import ProfilesMappingsRequest, ProfilesMappingsRequestDict
from ..models.profiles_request import ProfilesRequest, ProfilesRequestDict
from ..models.put_attribute_mapping_response import PutAttributeMappingResponse
from ..models.put_notification_settings_response import PutNotificationSettingsResponse
from ..models.put_notifications_settings_request import (
    PutNotificationsSettingsRequest,
    PutNotificationsSettingsRequestDict,
)
from ..models.reset_notification_settings_response import ResetNotificationSettingsResponse
from ..models.reset_notifications_settings_request import (
    ResetNotificationsSettingsRequest,
    ResetNotificationsSettingsRequestDict,
)
from ..models.subject_detail_response import SubjectDetailResponse
from ..models.tag_resource_request import TagResourceRequest, TagResourceRequestDict
from ..models.trust_anchor_detail_response import TrustAnchorDetailResponse
from ..models.trustanchors_request import TrustanchorsRequest, TrustanchorsRequestDict
from ..models.untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def acquire_role(
        self,
        body: ActionAcquireRoleRequest | ActionAcquireRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM role from the specified role template. The new role takes its configuration—including its
        name, path, trust policy, inline and managed policies, permissions boundary, tags, and maximum session
        duration—from the role template version that you specify. For more information about roles, see IAM roles in the
        IAM User Guide. If the template version defines parameters, use the ReplacementValues parameter to supply the
        values that the service substitutes into the role during creation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException;
                NameConflictException; RoleModifiedException InvalidInputException; MalformedPolicyDocumentException;
                RoleTemplateDisabledException NoSuchEntityException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.acquire_role(body, request_options=request_options))

    def add_client_id_to_open_id_connect_provider(
        self,
        body: ActionAddClientIdToOpenIdConnectProviderRequest | ActionAddClientIdToOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a new client ID (also known as audience) to the list of client IDs already registered for the specified
        IAM OpenID Connect (OIDC) provider resource. This operation is idempotent; it does not fail or return an error
        if you add an existing client ID to the provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.add_client_id_to_open_id_connect_provider(body, request_options=request_options)
        )

    def assume_role(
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
        return unwrap(self._with_raw_response.assume_role(body, request_options=request_options))

    def assume_role_with_saml(
        self,
        body: ActionAssumeRoleWithSamlRequest | ActionAssumeRoleWithSamlRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary security credentials for users who have been authenticated via a SAML
        authentication response. This operation provides a mechanism for tying an enterprise identity store or directory
        to role-based Amazon Web Services access without user-specific credentials or configuration. For a comparison of
        AssumeRoleWithSAML with the other API operations that produce temporary credentials, see Requesting Temporary
        Security Credentials and Compare STS credentials in the IAM User Guide. The temporary security credentials
        returned by this operation consist of an access key ID, a secret access key, and a security token. Applications
        can use these temporary security credentials to sign calls to Amazon Web Services services. AssumeRoleWithSAML
        will not work on IAM Identity Center managed roles. These roles' names start with AWSReservedSSO_. Session
        Duration By default, the temporary security credentials created by AssumeRoleWithSAML last for one hour.
        However, you can use the optional DurationSeconds parameter to specify the duration of your session. Your role
        session lasts for the duration that you specify, or until the time specified in the SAML authentication
        response's

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTokenException; InvalidIdentityTokenException; MalformedPolicyDocumentException;
                PackedPolicyTooLargeException IDPRejectedClaimException; RegionDisabledException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.assume_role_with_saml(body, request_options=request_options))

    def assume_role_with_web_identity(
        self,
        body: ActionAssumeRoleWithWebIdentityRequest | ActionAssumeRoleWithWebIdentityRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary security credentials for users who have been authenticated in a mobile or web
        application with a web identity provider. Example providers include the OAuth 2.0 providers Login with Amazon
        and Facebook, or any OpenID Connect-compatible identity provider such as Google or Amazon Cognito federated
        identities. For mobile applications, we recommend that you use Amazon Cognito. You can use Amazon Cognito with
        the Amazon Web Services SDK for iOS Developer Guide and the Amazon Web Services SDK for Android Developer Guide
        to uniquely identify a user. You can also supply the user with a consistent identity throughout the lifetime of
        an application. To learn more about Amazon Cognito, see Amazon Cognito identity pools in Amazon Cognito
        Developer Guide. Calling AssumeRoleWithWebIdentity does not require the use of Amazon Web Services security
        credentials. Therefore, you can distribute an application (for example, on mobile devices) that requests
        temporary security credentials without including long-term Amazon Web Services credentials in the application.
        You also don't need to deploy server-based proxy services that use long-term Amazon Web Services credentials.
        Inst

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTokenException; IDPCommunicationErrorException; InvalidIdentityTokenException;
                MalformedPolicyDocumentException; PackedPolicyTooLargeException IDPRejectedClaimException;
                RegionDisabledException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.assume_role_with_web_identity(body, request_options=request_options))

    def assume_root(
        self,
        body: ActionAssumeRootRequest | ActionAssumeRootRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of short term credentials you can use to perform privileged tasks on a member account in your
        organization. You must use credentials from an Organizations management account or a delegated administrator
        account for IAM to call AssumeRoot. You cannot use root user credentials to make this call. Before you can
        launch a privileged session, you must have centralized root access in your organization. For steps to enable
        this feature, see Centralize root access for member accounts in the IAM User Guide. The STS global endpoint is
        not supported for AssumeRoot. You must send this request to a Regional STS endpoint. For more information, see
        Endpoints. You can track AssumeRoot in CloudTrail logs to determine what actions were performed in a session.
        For more information, see Track privileged tasks in CloudTrail in the IAM User Guide. When granting access to
        privileged tasks you should only grant the necessary permissions required to perform that task. For more
        information, see Security best practices in IAM. In addition, you can use service control policies (SCPs) to
        manage and limit permissions in your organization. See General examples in the Organizations User Guide for mor

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTokenException RegionDisabledException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.assume_root(body, request_options=request_options))

    def change_password(
        self,
        body: ActionChangePasswordRequest | ActionChangePasswordRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the password of the IAM user who is calling this operation. This operation can be performed using the
        CLI, the Amazon Web Services API, or the My Security Credentials page in the Amazon Web Services Management
        Console. The Amazon Web Services account root user password is not affected by this operation. Use
        UpdateLoginProfile to use the CLI, the Amazon Web Services API, or the Users page in the IAM console to change
        the password for any IAM user. For more information about modifying passwords, see Managing passwords in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityTemporarilyUnmodifiableException; LimitExceededException InvalidUserTypeException;
                PasswordPolicyViolationException NoSuchEntityException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.change_password(body, request_options=request_options))

    def create_account_alias(
        self,
        body: ActionCreateAccountAliasRequest | ActionCreateAccountAliasRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an alias for your Amazon Web Services account. For information about using an Amazon Web Services
        account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web
        Services Sign-In User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_account_alias(body, request_options=request_options))

    def create_profile(
        self,
        *,
        body: ProfilesRequest | ProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileDetailResponse:
        """Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to
        intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_profile(body=body, request_options=request_options))

    def create_service_linked_role(
        self,
        body: ActionCreateServiceLinkedRoleRequest | ActionCreateServiceLinkedRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM role that is linked to a specific Amazon Web Services service. The service controls the
        attached policies and when the role can be deleted. This helps ensure that the service is not broken by an
        unexpectedly changed or deleted role, which could put your Amazon Web Services resources into an unknown state.
        Allowing the service to control the role helps improve service stability and proper cleanup when a service and
        its role are no longer needed. For more information, see Using service-linked roles in the IAM User Guide. To
        attach a policy to this service-linked role, you must make the request using the Amazon Web Services service
        that depends on this role.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_service_linked_role(body, request_options=request_options))

    def create_trust_anchor(
        self,
        *,
        body: TrustanchorsRequest | TrustanchorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustAnchorDetailResponse:
        """Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You
        can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA
        certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued
        by the CA in exchange for temporary Amazon Web Services credentials. Required permissions:
        rolesanywhere:CreateTrustAnchor.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_trust_anchor(body=body, request_options=request_options))

    def deactivate_mfa_device(
        self,
        body: ActionDeactivateMfaDeviceRequest | ActionDeactivateMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates the specified MFA device and removes it from association with the user name for which it was
        originally enabled. For more information about creating and working with virtual MFA devices, see Enabling a
        virtual multi-factor authentication (MFA) device in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityTemporarilyUnmodifiableException; LimitExceededException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deactivate_mfa_device(body, request_options=request_options))

    def decode_authorization_message(
        self,
        body: ActionDecodeAuthorizationMessageRequest | ActionDecodeAuthorizationMessageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Decodes additional information about the authorization status of a request from an encoded message returned
        in response to an Amazon Web Services request. For example, if a user is not authorized to perform an operation
        that he or she has requested, the request returns a Client.UnauthorizedOperation response (an HTTP 403
        response). Some Amazon Web Services operations additionally return an encoded message that can provide details
        about this authorization failure. Only certain Amazon Web Services operations return an encoded authorization
        message. The documentation for an individual operation indicates whether that operation returns an encoded
        message in addition to returning an HTTP code. The message is encoded because the details of the authorization
        status can contain privileged information that the user who requested the operation should not see. To decode an
        authorization status message, a user must be granted permissions through an IAM policy to request the
        DecodeAuthorizationMessage (sts:DecodeAuthorizationMessage) action. The decoded message includes the following
        type of information: Whether the request was denied due to an explicit deny or due to the absence of an explicit

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidAuthorizationMessageException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.decode_authorization_message(body, request_options=request_options))

    def delete_account_alias(
        self,
        body: ActionDeleteAccountAliasRequest | ActionDeleteAccountAliasRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Amazon Web Services account alias. For information about using an Amazon Web Services
        account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web
        Services Sign-In User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_account_alias(body, request_options=request_options))

    def delete_attribute_mapping(
        self,
        profile_id: str,
        certificate_field: str,
        *,
        specifiers: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteAttributeMappingResponse:
        """Delete an entry from the attribute mapping rules enforced by a given profile.

        Args:
            profile_id: The unique identifier of the profile.
            certificate_field: Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates.
            specifiers: A list of specifiers of a certificate field; for example, CN, OU, UID from a Subject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_attribute_mapping(
                profile_id, certificate_field, specifiers=specifiers, request_options=request_options
            ),
        )

    def delete_role_permissions_boundary(
        self,
        body: ActionDeleteRolePermissionsBoundaryRequest | ActionDeleteRolePermissionsBoundaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the permissions boundary for the specified IAM role. You cannot set the boundary for a service-linked
        role. Deleting the permissions boundary for a role might increase its permissions. For example, it might allow
        anyone who assumes the role to perform all the actions granted in its permissions policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException UnmodifiableEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_role_permissions_boundary(body, request_options=request_options))

    def delete_service_linked_role(
        self,
        body: ActionDeleteServiceLinkedRoleRequest | ActionDeleteServiceLinkedRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Submits a service-linked role deletion request and returns a DeletionTaskId, which you can use to check the
        status of the deletion. Before you call this operation, confirm that the role has no active sessions and that
        any resources used by the role in the linked service are deleted. If you call this operation more than once for
        the same service-linked role and an earlier deletion task is not complete, then the DeletionTaskId of the
        earlier request is returned. If you submit a deletion request for a service-linked role whose linked service is
        still accessing a resource, then the deletion task fails. If it fails, the GetServiceLinkedRoleDeletionStatus
        operation returns the reason for the failure, usually including the resources that must be deleted. To delete
        the service-linked role, you must first remove those resources from the linked service and then submit the
        deletion request again. Resources are specific to the service that is linked to the role. For more information
        about removing resources from a service, see the Amazon Web Services documentation for your service. For more
        information about service-linked roles, see Roles terms and concepts: Amazon Web Services service-linked

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_service_linked_role(body, request_options=request_options))

    def delete_user_permissions_boundary(
        self,
        body: ActionDeleteUserPermissionsBoundaryRequest | ActionDeleteUserPermissionsBoundaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the permissions boundary for the specified IAM user. Deleting the permissions boundary for a user
        might increase its permissions by allowing the user to perform all the actions granted in its permissions
        policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user_permissions_boundary(body, request_options=request_options))

    def disable_organizations_root_credentials_management(
        self,
        body: (
            ActionDisableOrganizationsRootCredentialsManagementRequest
            | ActionDisableOrganizationsRootCredentialsManagementRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the management of privileged root user credentials across member accounts in your organization. When
        you disable this feature, the management account and the delegated administrator for IAM can no longer manage
        root user credentials for member accounts in your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; OrganizationNotFoundException;
                OrganizationNotInAllFeaturesModeException; ServiceAccessNotEnabledException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_organizations_root_credentials_management(
                body, request_options=request_options
            ),
        )

    def disable_organizations_root_sessions(
        self,
        body: ActionDisableOrganizationsRootSessionsRequest | ActionDisableOrganizationsRootSessionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables root user sessions for privileged tasks across member accounts in your organization. When you
        disable this feature, the management account and the delegated administrator for IAM can no longer perform
        privileged tasks on member accounts in your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; OrganizationNotFoundException;
                OrganizationNotInAllFeaturesModeException; ServiceAccessNotEnabledException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_organizations_root_sessions(body, request_options=request_options)
        )

    def disable_outbound_web_identity_federation(
        self,
        body: ActionDisableOutboundWebIdentityFederationRequest | ActionDisableOutboundWebIdentityFederationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the outbound identity federation feature for your Amazon Web Services account. When disabled, IAM
        principals in the account cannot use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for
        authentication with external services. This operation does not affect tokens that were issued before the feature
        was disabled.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureDisabledException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_outbound_web_identity_federation(body, request_options=request_options)
        )

    def enable_organizations_root_credentials_management(
        self,
        body: (
            ActionEnableOrganizationsRootCredentialsManagementRequest
            | ActionEnableOrganizationsRootCredentialsManagementRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the management of privileged root user credentials across member accounts in your organization. When
        you enable root credentials management for centralized root access, the management account and the delegated
        administrator for IAM can manage root user credentials for member accounts in your organization. Before you
        enable centralized root access, you must have an account configured with the following settings: You must manage
        your Amazon Web Services accounts in Organizations. Enable trusted access for Identity and Access Management in
        Organizations. For details, see IAM and Organizations in the Organizations User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; CallerIsNotManagementAccountException;
                OrganizationNotFoundException; OrganizationNotInAllFeaturesModeException;
                ServiceAccessNotEnabledException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_organizations_root_credentials_management(
                body, request_options=request_options
            ),
        )

    def enable_organizations_root_sessions(
        self,
        body: ActionEnableOrganizationsRootSessionsRequest | ActionEnableOrganizationsRootSessionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Allows the management account or delegated administrator to perform privileged tasks on member accounts in
        your organization. For more information, see Centrally manage root access for member accounts in the Identity
        and Access Management User Guide. Before you enable this feature, you must have an account configured with the
        following settings: You must manage your Amazon Web Services accounts in Organizations. Enable trusted access
        for Identity and Access Management in Organizations. For details, see IAM and Organizations in the Organizations
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; CallerIsNotManagementAccountException;
                OrganizationNotFoundException; OrganizationNotInAllFeaturesModeException;
                ServiceAccessNotEnabledException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_organizations_root_sessions(body, request_options=request_options))

    def enable_outbound_web_identity_federation(
        self,
        body: ActionEnableOutboundWebIdentityFederationRequest | ActionEnableOutboundWebIdentityFederationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the outbound identity federation feature for your Amazon Web Services account. When enabled, IAM
        principals in your account can use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for secure
        authentication with external services. This operation also generates a unique issuer URL for your Amazon Web
        Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureEnabledException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_outbound_web_identity_federation(body, request_options=request_options)
        )

    def generate_credential_report(
        self,
        body: ActionGenerateCredentialReportRequest | ActionGenerateCredentialReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a credential report for the Amazon Web Services account. For more information about the credential
        report, see Getting credential reports in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.generate_credential_report(body, request_options=request_options))

    def generate_organizations_access_report(
        self,
        body: ActionGenerateOrganizationsAccessReportRequest | ActionGenerateOrganizationsAccessReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a report for service last accessed data for Organizations. You can generate a report for any
        entities (organization root, organizational unit, or account) or policies in your organization. To call this
        operation, you must be signed in using your Organizations management account credentials. You can use your
        long-term IAM user or root user credentials, or temporary credentials from assuming an IAM role. SCPs must be
        enabled for your organization root. You must have the required IAM and Organizations permissions. For more
        information, see Refining permissions using service last accessed data in the IAM User Guide. You can generate a
        service last accessed data report for entities by specifying only the entity's path. This data includes a list
        of services that are allowed by any service control policies (SCPs) that apply to the entity. You can generate a
        service last accessed data report for a policy by specifying an entity's path and an optional Organizations
        policy ID. This data includes a list of services that are allowed by the specified SCP. For each service in both
        report types, the data includes the most recent account activity that the policy allows to account princip

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ReportGenerationLimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.generate_organizations_access_report(body, request_options=request_options)
        )

    def get_access_key_info(
        self,
        body: ActionGetAccessKeyInfoRequest | ActionGetAccessKeyInfoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the account identifier for the specified access key ID. Access keys consist of two parts: an access
        key ID (for example, AKIAIOSFODNN7EXAMPLE) and a secret access key (for example,
        wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY). For more information about access keys, see Managing Access Keys for
        IAM Users in the IAM User Guide. When you pass an access key ID to this operation, it returns the ID of the
        Amazon Web Services account to which the keys belong. Access key IDs beginning with AKIA are long-term
        credentials for an IAM user or the Amazon Web Services account root user. Access key IDs beginning with ASIA are
        temporary credentials that are created using STS operations. If the account in the response belongs to you, you
        can sign in as the root user and review your root user access keys. Then, you can pull a credentials report to
        learn which IAM user owns the keys. To learn who requested the temporary credentials for an ASIA access key,
        view the STS events in your CloudTrail logs in the IAM User Guide. This operation does not indicate the state of
        the access key. The key might be active, inactive, or deleted. Active keys might not have permissions to perform
        an operation. Pro

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_access_key_info(body, request_options=request_options))

    def get_access_key_last_used(
        self,
        body: ActionGetAccessKeyLastUsedRequest | ActionGetAccessKeyLastUsedRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about when the specified access key was last used. The information includes the date
        and time of last use, along with the Amazon Web Services service and Region that were specified in the last
        request made with that key.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_access_key_last_used(body, request_options=request_options))

    def get_account_authorization_details(
        self,
        body: ActionGetAccountAuthorizationDetailsRequest | ActionGetAccountAuthorizationDetailsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about all IAM users, groups, roles, and policies in your Amazon Web Services account,
        including their relationships to one another. Use this operation to obtain a snapshot of the configuration of
        IAM permissions (users, groups, roles, and policies) in your account. Policies returned by this operation are
        URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON
        text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in
        the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding
        automatically. You can optionally filter the results using the Filter parameter. You can paginate the results
        using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_account_authorization_details(body, request_options=request_options))

    def get_account_properties(
        self,
        body: ActionGetAccountPropertiesRequest | ActionGetAccountPropertiesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the account-level properties for the caller's Amazon Web Services account. Account properties are
        configuration settings that control account-wide IAM features such as Role Manager. The service returns
        properties as key-value pairs in Namespace/PropertyName format. Each namespace groups related configuration
        settings. Use PutAccountProperties to modify these properties.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_account_properties(body, request_options=request_options))

    def get_account_summary(
        self,
        body: ActionGetAccountSummaryRequest | ActionGetAccountSummaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about IAM entity usage and IAM quotas in the Amazon Web Services account. For
        information about IAM quotas, see IAM and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_account_summary(body, request_options=request_options))

    def get_caller_identity(
        self,
        body: ActionGetCallerIdentityRequest | ActionGetCallerIdentityRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details about the IAM user or role whose credentials are used to call the operation. No permissions
        are required to perform this operation. If an administrator attaches a policy to your identity that explicitly
        denies access to the sts:GetCallerIdentity action, you can still perform this operation. Permissions are not
        required because the same information is returned when access is denied. To view an example response, see I Am
        Not Authorized to Perform: iam:DeleteVirtualMFADevice in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_caller_identity(body, request_options=request_options))

    def get_context_keys_for_custom_policy(
        self,
        body: ActionGetContextKeysForCustomPolicyRequest | ActionGetContextKeysForCustomPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of all of the context keys referenced in the input policies. The policies are supplied as a list
        of one or more strings. To get the context keys from policies associated with an IAM user, group, or role, use
        GetContextKeysForPrincipalPolicy. Context keys are variables maintained by Amazon Web Services and its services
        that provide details about the context of an API query request. Context keys can be evaluated by testing against
        a value specified in an IAM policy. Use GetContextKeysForCustomPolicy to understand what key names and values
        you must supply when you call SimulateCustomPolicy. Note that all parameters are shown in unencoded form here
        for clarity but must be URL encoded to be included as a part of a real HTML request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_context_keys_for_custom_policy(body, request_options=request_options))

    def get_context_keys_for_principal_policy(
        self,
        body: ActionGetContextKeysForPrincipalPolicyRequest | ActionGetContextKeysForPrincipalPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of all of the context keys referenced in all the IAM policies that are attached to the specified
        IAM entity. The entity can be an IAM user, group, or role. If you specify a user, then the request also includes
        all of the policies attached to groups that the user is a member of. You can optionally include a list of one or
        more additional policies, specified as strings. If you want to include only a list of policies by string, use
        GetContextKeysForCustomPolicy instead. Note: This operation discloses information about the permissions granted
        to other users. If you do not want users to see other user's permissions, then consider allowing them to use
        GetContextKeysForCustomPolicy instead. Context keys are variables maintained by Amazon Web Services and its
        services that provide details about the context of an API query request. Context keys can be evaluated by
        testing against a value in an IAM policy. Use GetContextKeysForPrincipalPolicy to understand what key names and
        values you must supply when you call SimulatePrincipalPolicy. This operation doesn't return context keys
        referenced by service control policies (SCPs). Only context keys referenced by the identity-based polic

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_context_keys_for_principal_policy(body, request_options=request_options)
        )

    def get_credential_report(
        self,
        body: ActionGetCredentialReportRequest | ActionGetCredentialReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a credential report for the Amazon Web Services account. For more information about the credential
        report, see Getting credential reports in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CredentialReportExpiredException; CredentialReportNotPresentException
                CredentialReportNotReadyException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_credential_report(body, request_options=request_options))

    def get_delegated_access_token(
        self,
        body: ActionGetDelegatedAccessTokenRequest | ActionGetDelegatedAccessTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exchanges a trade-in token for temporary Amazon Web Services credentials with the permissions associated with
        the assumed principal. This operation allows you to obtain credentials for a specific principal based on a
        trade-in token, enabling delegation of access to Amazon Web Services resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTradeInTokenException; PackedPolicyTooLargeException RegionDisabledException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_delegated_access_token(body, request_options=request_options))

    def get_federation_token(
        self,
        body: ActionGetFederationTokenRequest | ActionGetFederationTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary security credentials (consisting of an access key ID, a secret access key, and a
        security token) for a user. A typical use is in a proxy application that gets temporary security credentials on
        behalf of distributed applications inside a corporate network. You must call the GetFederationToken operation
        using the long-term security credentials of an IAM user. As a result, this call is appropriate in contexts where
        those credentials can be safeguarded, usually in a server-based application. For a comparison of
        GetFederationToken with the other API operations that produce temporary credentials, see Requesting Temporary
        Security Credentials and Compare STS credentials in the IAM User Guide. Although it is possible to call
        GetFederationToken using the security credentials of an Amazon Web Services account root user rather than an IAM
        user that you create for the purpose of a proxy application, we do not recommend it. For more information, see
        Safeguard your root user credentials and don't use them for everyday tasks in the IAM User Guide. You can create
        a mobile-based or browser-based app that can authenticate users using a web identity provider like Login with

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: MalformedPolicyDocumentException; PackedPolicyTooLargeException RegionDisabledException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.get_federation_token(body, request_options=request_options))

    def get_human_readable_summary(
        self,
        body: ActionGetHumanReadableSummaryRequest | ActionGetHumanReadableSummaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a human readable summary for a given entity. At this time, the only supported entity type is
        delegation-request This method uses a Large Language Model (LLM) to generate the summary. If a delegation
        request has no owner or owner account, GetHumanReadableSummary for that delegation request can be called by any
        account. If the owner account is assigned but there is no owner id, only identities within that owner account
        can call GetHumanReadableSummary for the delegation request to retrieve a summary of that request. Once the
        delegation request is fully owned, the owner of the request gets a default permission to get that delegation
        request. For more details, read default permissions granted to delegation requests. These rules are identical to
        GetDelegationRequest API behavior, such that a party who has permissions to call GetDelegationRequest for a
        given delegation request will always be able to retrieve the human readable summary for that request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_human_readable_summary(body, request_options=request_options))

    def get_organizations_access_report(
        self,
        body: ActionGetOrganizationsAccessReportRequest | ActionGetOrganizationsAccessReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the service last accessed data report for Organizations that was previously generated using the
        GenerateOrganizationsAccessReport operation. This operation retrieves the status of your report job and the
        report contents. Depending on the parameters that you passed when you generated the report, the data returned
        could include different information. For details, see GenerateOrganizationsAccessReport. To call this operation,
        you must be signed in to the management account in your organization. SCPs must be enabled for your organization
        root. You must have permissions to perform this operation. For more information, see Refining permissions using
        service last accessed data in the IAM User Guide. For each service that principals in an account (root user, IAM
        users, or IAM roles) could access using SCPs, the operation returns details about the most recent access
        attempt. If there was no attempt, the service is listed without details about the most recent attempt to access
        the service. If the operation fails, it returns the reason that it failed. By default, the list is sorted by
        service namespace.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_organizations_access_report(body, request_options=request_options))

    def get_outbound_web_identity_federation_info(
        self,
        body: ActionGetOutboundWebIdentityFederationInfoRequest | ActionGetOutboundWebIdentityFederationInfoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the configuration information for the outbound identity federation feature in your Amazon Web
        Services account. The response includes the unique issuer URL for your Amazon Web Services account and the
        current enabled/disabled status of the feature. Use this operation to obtain the issuer URL that you need to
        configure trust relationships with external services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureDisabledException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_outbound_web_identity_federation_info(body, request_options=request_options)
        )

    def get_role_template_version(
        self,
        body: ActionGetRoleTemplateVersionRequest | ActionGetRoleTemplateVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about a version of the specified role template. Role templates define a reusable
        configuration—including role name and path patterns, trust policy, inline and managed policies, permissions
        boundary, tags, and maximum session duration—that you use to create IAM roles with AcquireRole. If you do not
        specify a minor version, the service returns the template's default minor version.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_role_template_version(body, request_options=request_options))

    def get_service_linked_role_deletion_status(
        self,
        body: ActionGetServiceLinkedRoleDeletionStatusRequest | ActionGetServiceLinkedRoleDeletionStatusRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the status of your service-linked role deletion. After you use DeleteServiceLinkedRole to submit a
        service-linked role for deletion, you can use the DeletionTaskId parameter in GetServiceLinkedRoleDeletionStatus
        to check the status of the deletion. If the deletion fails, this operation returns the reason that it failed, if
        that information is returned by the service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_service_linked_role_deletion_status(body, request_options=request_options)
        )

    def get_session_token(
        self,
        body: ActionGetSessionTokenRequest | ActionGetSessionTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary credentials for an Amazon Web Services account or IAM user. The credentials
        consist of an access key ID, a secret access key, and a security token. Typically, you use GetSessionToken if
        you want to use MFA to protect programmatic calls to specific Amazon Web Services API operations like Amazon EC2
        StopInstances. MFA-enabled IAM users must call GetSessionToken and submit an MFA code that is associated with
        their MFA device. Using the temporary security credentials that the call returns, IAM users can then make
        programmatic calls to API operations that require MFA authentication. An incorrect MFA code causes the API to
        return an access denied error. For a comparison of GetSessionToken with the other API operations that produce
        temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User
        Guide. No permissions are required for users to perform this operation. The purpose of the sts:GetSessionToken
        operation is to authenticate the user using MFA. You cannot use policies to control authentication operations.
        For more information, see Permissions for GetSessionToken in the IAM User Guide. Session Duration The G

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: RegionDisabledException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_session_token(body, request_options=request_options))

    def get_subject(
        self, subject_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SubjectDetailResponse:
        """Gets a subject, which associates a certificate identity with authentication attempts. The subject stores
        auditing information such as the status of the last authentication attempt, the certificate data used in the
        attempt, and the last time the associated identity attempted authentication. Required permissions:
        rolesanywhere:GetSubject.

        Args:
            subject_id: The unique identifier of the subject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_subject(subject_id, request_options=request_options))

    def get_web_identity_token(
        self,
        body: ActionGetWebIdentityTokenRequest | ActionGetWebIdentityTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a signed JSON Web Token (JWT) that represents the calling Amazon Web Services identity. The returned
        JWT can be used to authenticate with external services that support OIDC discovery. The token is signed by
        Amazon Web Services STS and can be publicly verified using the verification keys published at the issuer's JWKS
        endpoint. The GetWebIdentityToken API is not available on the STS Global endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: JWTPayloadSizeExceededException OutboundWebIdentityFederationDisabledException;
                SessionDurationEscalationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_web_identity_token(body, request_options=request_options))

    def import_crl2(
        self, *, body: CrlsRequest | CrlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CrlDetailResponse:
        """Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles
        Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.import_crl2(body=body, request_options=request_options))

    def list_account_aliases(
        self,
        body: ActionListAccountAliasesRequest | ActionListAccountAliasesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the account alias associated with the Amazon Web Services account (Note: you can have only one). For
        information about using an Amazon Web Services account alias, see Creating, deleting, and listing an Amazon Web
        Services account alias in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_account_aliases(body, request_options=request_options))

    def list_attached_group_policies(
        self,
        body: ActionListAttachedGroupPoliciesRequest | ActionListAttachedGroupPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all managed policies that are attached to the specified IAM group. An IAM group can also have inline
        policies embedded with it. To list the inline policies for a group, use ListGroupPolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified group (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_attached_group_policies(body, request_options=request_options))

    def list_attached_role_policies(
        self,
        body: ActionListAttachedRolePoliciesRequest | ActionListAttachedRolePoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all managed policies that are attached to the specified IAM role. An IAM role can also have inline
        policies embedded with it. To list the inline policies for a role, use ListRolePolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified role (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_attached_role_policies(body, request_options=request_options))

    def list_attached_user_policies(
        self,
        body: ActionListAttachedUserPoliciesRequest | ActionListAttachedUserPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all managed policies that are attached to the specified IAM user. An IAM user can also have inline
        policies embedded with it. To list the inline policies for a user, use ListUserPolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified group (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_attached_user_policies(body, request_options=request_options))

    def list_crls2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCrlsResponse:
        """Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.
        Required permissions: rolesanywhere:ListCrls.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_crls2(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    def list_entities_for_policy(
        self,
        body: ActionListEntitiesForPolicyRequest | ActionListEntitiesForPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all IAM users, groups, and roles that the specified managed policy is attached to. You can use the
        optional EntityFilter parameter to limit the results to a particular type of entity (users, groups, or roles).
        For example, to list only the roles that are attached to the specified policy, set EntityFilter to Role. You can
        paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_entities_for_policy(body, request_options=request_options))

    def list_instance_profile_tags(
        self,
        body: ActionListInstanceProfileTagsRequest | ActionListInstanceProfileTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM instance profile. The returned list of tags is sorted
        by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_instance_profile_tags(body, request_options=request_options))

    def list_mfa_device_tags(
        self,
        body: ActionListMfaDeviceTagsRequest | ActionListMfaDeviceTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM virtual multi-factor authentication (MFA) device. The
        returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_mfa_device_tags(body, request_options=request_options))

    def list_open_id_connect_provider_tags(
        self,
        body: ActionListOpenIdConnectProviderTagsRequest | ActionListOpenIdConnectProviderTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified OpenID Connect (OIDC)-compatible identity provider. The
        returned list of tags is sorted by tag key. For more information, see About web identity federation. For more
        information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_open_id_connect_provider_tags(body, request_options=request_options))

    def list_organizations_features(
        self,
        body: ActionListOrganizationsFeaturesRequest | ActionListOrganizationsFeaturesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the centralized root access features enabled for your organization. For more information, see Centrally
        manage root access for member accounts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; OrganizationNotFoundException;
                OrganizationNotInAllFeaturesModeException; ServiceAccessNotEnabledException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_organizations_features(body, request_options=request_options))

    def list_policies_granting_service_access(
        self,
        body: ActionListPoliciesGrantingServiceAccessRequest | ActionListPoliciesGrantingServiceAccessRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of policies that the IAM identity (user, group, or role) can use to access each specified
        service. This operation does not use other policy types when determining whether a resource could access a
        service. These other policy types include resource-based policies, access control lists, Organizations policies,
        IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more
        about the evaluation of policy types, see Evaluating policies in the IAM User Guide. The list of policies
        returned by the operation depends on the ARN of the identity that you provide. User – The list of policies
        includes the managed and inline policies that are attached to the user directly. The list also includes any
        additional managed and inline policies that are attached to the group to which the user belongs. Group – The
        list of policies includes only the managed and inline policies that are attached to the group directly. Policies
        that are attached to the group’s user are not included. Role – The list of policies includes only the managed
        and inline policies that are attached to the role. For each managed policy, this operation returns the ARN and

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_policies_granting_service_access(body, request_options=request_options)
        )

    def list_policy_tags(
        self,
        body: ActionListPolicyTagsRequest | ActionListPolicyTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM customer managed policy. The returned list of tags is
        sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_policy_tags(body, request_options=request_options))

    def list_profiles(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProfilesResponse:
        """Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListProfiles.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_profiles(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    def list_role_tags(
        self,
        body: ActionListRoleTagsRequest | ActionListRoleTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified role. The returned list of tags is sorted by tag key. For
        more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_role_tags(body, request_options=request_options))

    def list_saml_provider_tags(
        self,
        body: ActionListSamlProviderTagsRequest | ActionListSamlProviderTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified Security Assertion Markup Language (SAML) identity
        provider. The returned list of tags is sorted by tag key. For more information, see About SAML 2.0-based
        federation. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_saml_provider_tags(body, request_options=request_options))

    def list_server_certificate_tags(
        self,
        body: ActionListServerCertificateTagsRequest | ActionListServerCertificateTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM server certificate. The returned list of tags is sorted
        by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide. For
        certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server
        certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information
        about IAM server certificates, Working with server certificates in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_server_certificate_tags(body, request_options=request_options))

    def list_subjects(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSubjectsResponse:
        """Lists the subjects in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListSubjects.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_subjects(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists the tags attached to the resource. Required permissions: rolesanywhere:ListTagsForResource.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options))

    def list_trust_anchors(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTrustAnchorsResponse:
        """Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListTrustAnchors.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_trust_anchors(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    def list_user_tags(
        self,
        body: ActionListUserTagsRequest | ActionListUserTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM user. The returned list of tags is sorted by tag key.
        For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_user_tags(body, request_options=request_options))

    def put_account_properties(
        self,
        body: ActionPutAccountPropertiesRequest | ActionPutAccountPropertiesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets account-level properties for the caller's Amazon Web Services account. Account properties are
        configuration settings that control account-wide IAM features such as Role Manager. Specify properties as
        key-value pairs in Namespace/PropertyName format. All properties in a single request must belong to the same
        namespace. Use GetAccountProperties to view the current properties.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_account_properties(body, request_options=request_options))

    def put_attribute_mapping(
        self,
        profile_id: str,
        *,
        body: ProfilesMappingsRequest | ProfilesMappingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutAttributeMappingResponse:
        """Put an entry in the attribute mapping rules that will be enforced by a given profile. A mapping specifies a
        certificate field and one or more specifiers that have contextual meanings.

        Args:
            profile_id: The unique identifier of the profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.put_attribute_mapping(profile_id, body=body, request_options=request_options)
        )

    def put_notification_settings(
        self,
        *,
        body: PutNotificationsSettingsRequest | PutNotificationsSettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutNotificationSettingsResponse:
        """Attaches a list of notification settings to a trust anchor. A notification setting includes information such
        as event name, threshold, status of the notification setting, and the channel to notify. Required permissions:
        rolesanywhere:PutNotificationSettings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.put_notification_settings(body=body, request_options=request_options))

    def put_role_permissions_boundary(
        self,
        body: ActionPutRolePermissionsBoundaryRequest | ActionPutRolePermissionsBoundaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates the policy that is specified as the IAM role's permissions boundary. You can use an Amazon
        Web Services managed policy or a customer managed policy to set the boundary for a role. Use the boundary to
        control the maximum permissions that the role can have. Setting a permissions boundary is an advanced feature
        that can affect the permissions for the role. You cannot set the boundary for a service-linked role. Policies
        used as permissions boundaries do not provide permissions. You must also attach a permissions policy to the
        role. To learn how the effective permissions for a role are evaluated, see IAM JSON policy evaluation logic in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException; UnmodifiableEntityException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_role_permissions_boundary(body, request_options=request_options))

    def put_user_permissions_boundary(
        self,
        body: ActionPutUserPermissionsBoundaryRequest | ActionPutUserPermissionsBoundaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates the policy that is specified as the IAM user's permissions boundary. You can use an Amazon
        Web Services managed policy or a customer managed policy to set the boundary for a user. Use the boundary to
        control the maximum permissions that the user can have. Setting a permissions boundary is an advanced feature
        that can affect the permissions for the user. Policies that are used as permissions boundaries do not provide
        permissions. You must also attach a permissions policy to the user. To learn how the effective permissions for a
        user are evaluated, see IAM JSON policy evaluation logic in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_user_permissions_boundary(body, request_options=request_options))

    def remove_client_id_from_open_id_connect_provider(
        self,
        body: (
            ActionRemoveClientIdFromOpenIdConnectProviderRequest
            | ActionRemoveClientIdFromOpenIdConnectProviderRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified client ID (also known as audience) from the list of client IDs registered for the
        specified IAM OpenID Connect (OIDC) provider resource object. This operation is idempotent; it does not fail or
        return an error if you try to remove a client ID that does not exist.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.remove_client_id_from_open_id_connect_provider(
                body, request_options=request_options
            ),
        )

    def reset_notification_settings(
        self,
        *,
        body: ResetNotificationsSettingsRequest | ResetNotificationsSettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResetNotificationSettingsResponse:
        """Resets the custom notification setting to IAM Roles Anywhere default setting. Required permissions:
        rolesanywhere:ResetNotificationSettings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.reset_notification_settings(body=body, request_options=request_options))

    def resync_mfa_device(
        self,
        body: ActionResyncMfaDeviceRequest | ActionResyncMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Synchronizes the specified MFA device with its IAM resource object on the Amazon Web Services servers. For
        more information about creating and working with virtual MFA devices, see Using a virtual MFA device in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidAuthenticationCodeException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.resync_mfa_device(body, request_options=request_options))

    def send_delegation_token(
        self,
        body: ActionSendDelegationTokenRequest | ActionSendDelegationTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sends the exchange token for an accepted delegation request. The exchange token is sent to the partner via an
        asynchronous notification channel, established by the partner. The delegation request must be in the ACCEPTED
        state when calling this API. After the SendDelegationToken API call is successful, the request transitions to a
        FINALIZED state and cannot be rolled back. However, a user may reject an accepted request before the
        SendDelegationToken API is called. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.send_delegation_token(body, request_options=request_options))

    def set_default_policy_version(
        self,
        body: ActionSetDefaultPolicyVersionRequest | ActionSetDefaultPolicyVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the specified version of the specified policy as the policy's default (operative) version. This
        operation affects all users, groups, and roles that the policy is attached to. To list the users, groups, and
        roles that the policy is attached to, use ListEntitiesForPolicy. For information about managed policies, see
        Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_default_policy_version(body, request_options=request_options))

    def set_security_token_service_preferences(
        self,
        body: ActionSetSecurityTokenServicePreferencesRequest | ActionSetSecurityTokenServicePreferencesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the specified version of the global endpoint token as the token version used for the Amazon Web Services
        account. By default, Security Token Service (STS) is available as a global service, and all STS requests go to a
        single endpoint at https://sts.amazonaws.com. Amazon Web Services recommends using Regional STS endpoints to
        reduce latency, build in redundancy, and increase session token availability. For information about Regional
        endpoints for STS, see Security Token Service endpoints and quotas in the Amazon Web Services General Reference.
        If you make an STS call to the global endpoint, the resulting session tokens might be valid in some Regions but
        not others. It depends on the version that is set in this operation. Version 1 tokens are valid only in Amazon
        Web Services Regions that are available by default. These tokens do not work in manually enabled Regions, such
        as Asia Pacific (Hong Kong). Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and
        might affect systems where you temporarily store tokens. For information, see Activating and deactivating STS in
        an Amazon Web Services Region in the IAM User Guide. To view the current session token

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_security_token_service_preferences(body, request_options=request_options)
        )

    def simulate_custom_policy(
        self,
        body: ActionSimulateCustomPolicyRequest | ActionSimulateCustomPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Simulate how a set of IAM policies and optionally a resource-based policy works with a list of API operations
        and Amazon Web Services resources to determine the policies' effective permissions. The policies are provided as
        strings. The simulation does not perform the API operations; it only checks the authorization to determine if
        the simulated policies allow or deny the operations. You can simulate resources that don't exist in your
        account. If you want to simulate existing policies that are attached to an IAM user, group, or role, use
        SimulatePrincipalPolicy instead. Context keys are variables that are maintained by Amazon Web Services and its
        services and which provide details about the context of an API query request. You can use the Condition element
        of an IAM policy to evaluate context keys. To get the list of context keys that the policies require for correct
        simulation, use GetContextKeysForCustomPolicy. If the output is long, you can use MaxItems and Marker parameters
        to paginate the results. The IAM policy simulator evaluates statements in identity-based policies, service
        control policies (SCPs) including their condition keys and resource scoping, and the inputs that you

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException PolicyEvaluationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.simulate_custom_policy(body, request_options=request_options))

    def simulate_principal_policy(
        self,
        body: ActionSimulatePrincipalPolicyRequest | ActionSimulatePrincipalPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Simulate how a set of IAM policies attached to an IAM entity works with a list of API operations and Amazon
        Web Services resources to determine the policies' effective permissions. The entity can be an IAM user, group,
        or role. If you specify a user, then the simulation also includes all of the policies that are attached to
        groups that the user belongs to. You can simulate resources that don't exist in your account. You can optionally
        include a list of one or more additional policies specified as strings to include in the simulation. If you want
        to simulate only policies specified as strings, use SimulateCustomPolicy instead. You can also optionally
        include one resource-based policy to be evaluated with each of the resources included in the simulation for IAM
        users only. The simulation does not perform the API operations; it only checks the authorization to determine if
        the simulated policies allow or deny the operations. For cross-account simulations, EvalDecisionDetails returns
        the decision for each policy type (identity-based policy, resource-based policy, and permissions boundary). This
        helps you identify which policy type is responsible for an allow or deny decision when polic

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException PolicyEvaluationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.simulate_principal_policy(body, request_options=request_options))

    def tag_resource(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Attaches tags to a resource. Required permissions: rolesanywhere:TagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException TooManyTagsException;
                ValidationException ``error`` is ``TooManyTagsException | AccessDeniedException |
                ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(body=body, request_options=request_options))

    def untag_resource(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes tags from the resource. Required permissions: rolesanywhere:UntagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(body=body, request_options=request_options))

    def update_assume_role_policy(
        self,
        body: ActionUpdateAssumeRolePolicyRequest | ActionUpdateAssumeRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the policy that grants an IAM entity permission to assume a role. This is typically referred to as
        the "role trust policy". For more information about roles, see Using roles to delegate permissions and federate
        identities.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException MalformedPolicyDocumentException; UnmodifiableEntityException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_assume_role_policy(body, request_options=request_options))

    def update_open_id_connect_provider_thumbprint(
        self,
        body: (
            ActionUpdateOpenIdConnectProviderThumbprintRequest | ActionUpdateOpenIdConnectProviderThumbprintRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the existing list of server certificate thumbprints associated with an OpenID Connect (OIDC)
        provider resource object with a new list of thumbprints. The list that you pass with this operation completely
        replaces the existing list of thumbprints. (The lists are not merged.) Typically, you need to update a
        thumbprint only when the identity provider certificate changes, which occurs rarely. However, if the provider's
        certificate does change, any attempt to assume an IAM role that specifies the OIDC provider as a principal fails
        until the certificate thumbprint is updated. Amazon Web Services secures communication with OIDC identity
        providers (IdPs) using our library of trusted root certificate authorities (CAs) to verify the JSON Web Key Set
        (JWKS) endpoint's TLS certificate. If your OIDC IdP relies on a certificate that is not signed by one of these
        trusted CAs, only then we secure communication using the thumbprints set in the IdP's configuration. Trust for
        the OIDC provider is derived from the provider certificate and is validated by the thumbprint. Therefore, it is
        best to limit access to the UpdateOpenIDConnectProviderThumbprint operation to highly privileged users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_open_id_connect_provider_thumbprint(body, request_options=request_options)
        )

    def update_role_description(
        self,
        body: ActionUpdateRoleDescriptionRequest | ActionUpdateRoleDescriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Use UpdateRole instead. Modifies only the description of a role. This operation performs the same function as
        the Description parameter in the UpdateRole operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException UnmodifiableEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_role_description(body, request_options=request_options))

    def upload_ssh_public_key(
        self,
        body: ActionUploadSshPublicKeyRequest | ActionUploadSshPublicKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Uploads an SSH public key and associates it with the specified IAM user. The SSH public key uploaded by this
        operation can be used only for authenticating the associated IAM user to an CodeCommit repository. For more
        information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH
        connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateSSHPublicKeyException; InvalidPublicKeyException; UnrecognizedPublicKeyEncodingException
                LimitExceededException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.upload_ssh_public_key(body, request_options=request_options))

    def upload_server_certificate(
        self,
        body: ActionUploadServerCertificateRequest | ActionUploadServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Uploads a server certificate entity for the Amazon Web Services account. The server certificate entity
        includes a public key certificate, a private key, and an optional certificate chain, which should all be
        PEM-encoded. We recommend that you use Certificate Manager to provision, manage, and deploy your server
        certificates. With ACM you can request a certificate, deploy it to Amazon Web Services resources, and let ACM
        handle certificate renewals for you. Certificates provided by ACM are free. For more information about using
        ACM, see the Certificate Manager User Guide. For more information about working with server certificates, see
        Working with server certificates in the IAM User Guide. This topic includes a list of Amazon Web Services
        services that can use the server certificates that you manage with IAM. For information about the number of
        server certificates you can upload, see IAM and STS quotas in the IAM User Guide. Because the body of the public
        key certificate, private key, and the certificate chain can be large, you should use POST rather than GET when
        calling UploadServerCertificate. For information about setting up signatures and authorization through the API,
        see Signi

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException; KeyPairMismatchException; MalformedCertificateException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.upload_server_certificate(body, request_options=request_options))

    def upload_signing_certificate(
        self,
        body: ActionUploadSigningCertificateRequest | ActionUploadSigningCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Uploads an X.509 signing certificate and associates it with the specified IAM user. Some Amazon Web Services
        services require you to use certificates to validate requests that are signed with a corresponding private key.
        When you upload the certificate, its default status is Active. For information about when you would use an X.509
        signing certificate, see Managing server certificates in IAM in the IAM User Guide. If the UserName is not
        specified, the IAM user name is determined implicitly based on the Amazon Web Services access key ID used to
        sign the request. This operation works for access keys under the Amazon Web Services account. Consequently, you
        can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web
        Services account has no associated users. Because the body of an X.509 certificate can be large, you should use
        POST rather than GET when calling UploadSigningCertificate. For information about setting up signatures and
        authorization through the API, see Signing Amazon Web Services API requests in the Amazon Web Services General
        Reference. For general information about using the Query API with IAM, see Making query requests in t

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; DuplicateCertificateException; EntityAlreadyExistsException;
                LimitExceededException InvalidCertificateException; MalformedCertificateException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.upload_signing_certificate(body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def acquire_role(
        self,
        body: ActionAcquireRoleRequest | ActionAcquireRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM role from the specified role template. The new role takes its configuration—including its
        name, path, trust policy, inline and managed policies, permissions boundary, tags, and maximum session
        duration—from the role template version that you specify. For more information about roles, see IAM roles in the
        IAM User Guide. If the template version defines parameters, use the ReplacementValues parameter to supply the
        values that the service substitutes into the role during creation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException;
                NameConflictException; RoleModifiedException InvalidInputException; MalformedPolicyDocumentException;
                RoleTemplateDisabledException NoSuchEntityException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.acquire_role(body, request_options=request_options))

    async def add_client_id_to_open_id_connect_provider(
        self,
        body: ActionAddClientIdToOpenIdConnectProviderRequest | ActionAddClientIdToOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a new client ID (also known as audience) to the list of client IDs already registered for the specified
        IAM OpenID Connect (OIDC) provider resource. This operation is idempotent; it does not fail or return an error
        if you add an existing client ID to the provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.add_client_id_to_open_id_connect_provider(
                body, request_options=request_options
            ),
        )

    async def assume_role(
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
        return unwrap(await self._with_raw_response.assume_role(body, request_options=request_options))

    async def assume_role_with_saml(
        self,
        body: ActionAssumeRoleWithSamlRequest | ActionAssumeRoleWithSamlRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary security credentials for users who have been authenticated via a SAML
        authentication response. This operation provides a mechanism for tying an enterprise identity store or directory
        to role-based Amazon Web Services access without user-specific credentials or configuration. For a comparison of
        AssumeRoleWithSAML with the other API operations that produce temporary credentials, see Requesting Temporary
        Security Credentials and Compare STS credentials in the IAM User Guide. The temporary security credentials
        returned by this operation consist of an access key ID, a secret access key, and a security token. Applications
        can use these temporary security credentials to sign calls to Amazon Web Services services. AssumeRoleWithSAML
        will not work on IAM Identity Center managed roles. These roles' names start with AWSReservedSSO_. Session
        Duration By default, the temporary security credentials created by AssumeRoleWithSAML last for one hour.
        However, you can use the optional DurationSeconds parameter to specify the duration of your session. Your role
        session lasts for the duration that you specify, or until the time specified in the SAML authentication
        response's

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTokenException; InvalidIdentityTokenException; MalformedPolicyDocumentException;
                PackedPolicyTooLargeException IDPRejectedClaimException; RegionDisabledException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.assume_role_with_saml(body, request_options=request_options))

    async def assume_role_with_web_identity(
        self,
        body: ActionAssumeRoleWithWebIdentityRequest | ActionAssumeRoleWithWebIdentityRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary security credentials for users who have been authenticated in a mobile or web
        application with a web identity provider. Example providers include the OAuth 2.0 providers Login with Amazon
        and Facebook, or any OpenID Connect-compatible identity provider such as Google or Amazon Cognito federated
        identities. For mobile applications, we recommend that you use Amazon Cognito. You can use Amazon Cognito with
        the Amazon Web Services SDK for iOS Developer Guide and the Amazon Web Services SDK for Android Developer Guide
        to uniquely identify a user. You can also supply the user with a consistent identity throughout the lifetime of
        an application. To learn more about Amazon Cognito, see Amazon Cognito identity pools in Amazon Cognito
        Developer Guide. Calling AssumeRoleWithWebIdentity does not require the use of Amazon Web Services security
        credentials. Therefore, you can distribute an application (for example, on mobile devices) that requests
        temporary security credentials without including long-term Amazon Web Services credentials in the application.
        You also don't need to deploy server-based proxy services that use long-term Amazon Web Services credentials.
        Inst

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTokenException; IDPCommunicationErrorException; InvalidIdentityTokenException;
                MalformedPolicyDocumentException; PackedPolicyTooLargeException IDPRejectedClaimException;
                RegionDisabledException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.assume_role_with_web_identity(body, request_options=request_options)
        )

    async def assume_root(
        self,
        body: ActionAssumeRootRequest | ActionAssumeRootRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of short term credentials you can use to perform privileged tasks on a member account in your
        organization. You must use credentials from an Organizations management account or a delegated administrator
        account for IAM to call AssumeRoot. You cannot use root user credentials to make this call. Before you can
        launch a privileged session, you must have centralized root access in your organization. For steps to enable
        this feature, see Centralize root access for member accounts in the IAM User Guide. The STS global endpoint is
        not supported for AssumeRoot. You must send this request to a Regional STS endpoint. For more information, see
        Endpoints. You can track AssumeRoot in CloudTrail logs to determine what actions were performed in a session.
        For more information, see Track privileged tasks in CloudTrail in the IAM User Guide. When granting access to
        privileged tasks you should only grant the necessary permissions required to perform that task. For more
        information, see Security best practices in IAM. In addition, you can use service control policies (SCPs) to
        manage and limit permissions in your organization. See General examples in the Organizations User Guide for mor

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTokenException RegionDisabledException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.assume_root(body, request_options=request_options))

    async def change_password(
        self,
        body: ActionChangePasswordRequest | ActionChangePasswordRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the password of the IAM user who is calling this operation. This operation can be performed using the
        CLI, the Amazon Web Services API, or the My Security Credentials page in the Amazon Web Services Management
        Console. The Amazon Web Services account root user password is not affected by this operation. Use
        UpdateLoginProfile to use the CLI, the Amazon Web Services API, or the Users page in the IAM console to change
        the password for any IAM user. For more information about modifying passwords, see Managing passwords in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityTemporarilyUnmodifiableException; LimitExceededException InvalidUserTypeException;
                PasswordPolicyViolationException NoSuchEntityException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.change_password(body, request_options=request_options))

    async def create_account_alias(
        self,
        body: ActionCreateAccountAliasRequest | ActionCreateAccountAliasRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an alias for your Amazon Web Services account. For information about using an Amazon Web Services
        account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web
        Services Sign-In User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_account_alias(body, request_options=request_options))

    async def create_profile(
        self,
        *,
        body: ProfilesRequest | ProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileDetailResponse:
        """Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to
        intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_profile(body=body, request_options=request_options))

    async def create_service_linked_role(
        self,
        body: ActionCreateServiceLinkedRoleRequest | ActionCreateServiceLinkedRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM role that is linked to a specific Amazon Web Services service. The service controls the
        attached policies and when the role can be deleted. This helps ensure that the service is not broken by an
        unexpectedly changed or deleted role, which could put your Amazon Web Services resources into an unknown state.
        Allowing the service to control the role helps improve service stability and proper cleanup when a service and
        its role are no longer needed. For more information, see Using service-linked roles in the IAM User Guide. To
        attach a policy to this service-linked role, you must make the request using the Amazon Web Services service
        that depends on this role.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_service_linked_role(body, request_options=request_options))

    async def create_trust_anchor(
        self,
        *,
        body: TrustanchorsRequest | TrustanchorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustAnchorDetailResponse:
        """Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You
        can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA
        certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued
        by the CA in exchange for temporary Amazon Web Services credentials. Required permissions:
        rolesanywhere:CreateTrustAnchor.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_trust_anchor(body=body, request_options=request_options))

    async def deactivate_mfa_device(
        self,
        body: ActionDeactivateMfaDeviceRequest | ActionDeactivateMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates the specified MFA device and removes it from association with the user name for which it was
        originally enabled. For more information about creating and working with virtual MFA devices, see Enabling a
        virtual multi-factor authentication (MFA) device in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityTemporarilyUnmodifiableException; LimitExceededException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.deactivate_mfa_device(body, request_options=request_options))

    async def decode_authorization_message(
        self,
        body: ActionDecodeAuthorizationMessageRequest | ActionDecodeAuthorizationMessageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Decodes additional information about the authorization status of a request from an encoded message returned
        in response to an Amazon Web Services request. For example, if a user is not authorized to perform an operation
        that he or she has requested, the request returns a Client.UnauthorizedOperation response (an HTTP 403
        response). Some Amazon Web Services operations additionally return an encoded message that can provide details
        about this authorization failure. Only certain Amazon Web Services operations return an encoded authorization
        message. The documentation for an individual operation indicates whether that operation returns an encoded
        message in addition to returning an HTTP code. The message is encoded because the details of the authorization
        status can contain privileged information that the user who requested the operation should not see. To decode an
        authorization status message, a user must be granted permissions through an IAM policy to request the
        DecodeAuthorizationMessage (sts:DecodeAuthorizationMessage) action. The decoded message includes the following
        type of information: Whether the request was denied due to an explicit deny or due to the absence of an explicit

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidAuthorizationMessageException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.decode_authorization_message(body, request_options=request_options))

    async def delete_account_alias(
        self,
        body: ActionDeleteAccountAliasRequest | ActionDeleteAccountAliasRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Amazon Web Services account alias. For information about using an Amazon Web Services
        account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web
        Services Sign-In User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_account_alias(body, request_options=request_options))

    async def delete_attribute_mapping(
        self,
        profile_id: str,
        certificate_field: str,
        *,
        specifiers: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteAttributeMappingResponse:
        """Delete an entry from the attribute mapping rules enforced by a given profile.

        Args:
            profile_id: The unique identifier of the profile.
            certificate_field: Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates.
            specifiers: A list of specifiers of a certificate field; for example, CN, OU, UID from a Subject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_attribute_mapping(
                profile_id, certificate_field, specifiers=specifiers, request_options=request_options
            ),
        )

    async def delete_role_permissions_boundary(
        self,
        body: ActionDeleteRolePermissionsBoundaryRequest | ActionDeleteRolePermissionsBoundaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the permissions boundary for the specified IAM role. You cannot set the boundary for a service-linked
        role. Deleting the permissions boundary for a role might increase its permissions. For example, it might allow
        anyone who assumes the role to perform all the actions granted in its permissions policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException UnmodifiableEntityException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_role_permissions_boundary(body, request_options=request_options)
        )

    async def delete_service_linked_role(
        self,
        body: ActionDeleteServiceLinkedRoleRequest | ActionDeleteServiceLinkedRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Submits a service-linked role deletion request and returns a DeletionTaskId, which you can use to check the
        status of the deletion. Before you call this operation, confirm that the role has no active sessions and that
        any resources used by the role in the linked service are deleted. If you call this operation more than once for
        the same service-linked role and an earlier deletion task is not complete, then the DeletionTaskId of the
        earlier request is returned. If you submit a deletion request for a service-linked role whose linked service is
        still accessing a resource, then the deletion task fails. If it fails, the GetServiceLinkedRoleDeletionStatus
        operation returns the reason for the failure, usually including the resources that must be deleted. To delete
        the service-linked role, you must first remove those resources from the linked service and then submit the
        deletion request again. Resources are specific to the service that is linked to the role. For more information
        about removing resources from a service, see the Amazon Web Services documentation for your service. For more
        information about service-linked roles, see Roles terms and concepts: Amazon Web Services service-linked

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_service_linked_role(body, request_options=request_options))

    async def delete_user_permissions_boundary(
        self,
        body: ActionDeleteUserPermissionsBoundaryRequest | ActionDeleteUserPermissionsBoundaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the permissions boundary for the specified IAM user. Deleting the permissions boundary for a user
        might increase its permissions by allowing the user to perform all the actions granted in its permissions
        policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_user_permissions_boundary(body, request_options=request_options)
        )

    async def disable_organizations_root_credentials_management(
        self,
        body: (
            ActionDisableOrganizationsRootCredentialsManagementRequest
            | ActionDisableOrganizationsRootCredentialsManagementRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the management of privileged root user credentials across member accounts in your organization. When
        you disable this feature, the management account and the delegated administrator for IAM can no longer manage
        root user credentials for member accounts in your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; OrganizationNotFoundException;
                OrganizationNotInAllFeaturesModeException; ServiceAccessNotEnabledException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_organizations_root_credentials_management(
                body, request_options=request_options
            ),
        )

    async def disable_organizations_root_sessions(
        self,
        body: ActionDisableOrganizationsRootSessionsRequest | ActionDisableOrganizationsRootSessionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables root user sessions for privileged tasks across member accounts in your organization. When you
        disable this feature, the management account and the delegated administrator for IAM can no longer perform
        privileged tasks on member accounts in your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; OrganizationNotFoundException;
                OrganizationNotInAllFeaturesModeException; ServiceAccessNotEnabledException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_organizations_root_sessions(body, request_options=request_options)
        )

    async def disable_outbound_web_identity_federation(
        self,
        body: ActionDisableOutboundWebIdentityFederationRequest | ActionDisableOutboundWebIdentityFederationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the outbound identity federation feature for your Amazon Web Services account. When disabled, IAM
        principals in the account cannot use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for
        authentication with external services. This operation does not affect tokens that were issued before the feature
        was disabled.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureDisabledException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_outbound_web_identity_federation(
                body, request_options=request_options
            ),
        )

    async def enable_organizations_root_credentials_management(
        self,
        body: (
            ActionEnableOrganizationsRootCredentialsManagementRequest
            | ActionEnableOrganizationsRootCredentialsManagementRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the management of privileged root user credentials across member accounts in your organization. When
        you enable root credentials management for centralized root access, the management account and the delegated
        administrator for IAM can manage root user credentials for member accounts in your organization. Before you
        enable centralized root access, you must have an account configured with the following settings: You must manage
        your Amazon Web Services accounts in Organizations. Enable trusted access for Identity and Access Management in
        Organizations. For details, see IAM and Organizations in the Organizations User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; CallerIsNotManagementAccountException;
                OrganizationNotFoundException; OrganizationNotInAllFeaturesModeException;
                ServiceAccessNotEnabledException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_organizations_root_credentials_management(
                body, request_options=request_options
            ),
        )

    async def enable_organizations_root_sessions(
        self,
        body: ActionEnableOrganizationsRootSessionsRequest | ActionEnableOrganizationsRootSessionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Allows the management account or delegated administrator to perform privileged tasks on member accounts in
        your organization. For more information, see Centrally manage root access for member accounts in the Identity
        and Access Management User Guide. Before you enable this feature, you must have an account configured with the
        following settings: You must manage your Amazon Web Services accounts in Organizations. Enable trusted access
        for Identity and Access Management in Organizations. For details, see IAM and Organizations in the Organizations
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; CallerIsNotManagementAccountException;
                OrganizationNotFoundException; OrganizationNotInAllFeaturesModeException;
                ServiceAccessNotEnabledException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_organizations_root_sessions(body, request_options=request_options)
        )

    async def enable_outbound_web_identity_federation(
        self,
        body: ActionEnableOutboundWebIdentityFederationRequest | ActionEnableOutboundWebIdentityFederationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the outbound identity federation feature for your Amazon Web Services account. When enabled, IAM
        principals in your account can use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for secure
        authentication with external services. This operation also generates a unique issuer URL for your Amazon Web
        Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureEnabledException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_outbound_web_identity_federation(body, request_options=request_options)
        )

    async def generate_credential_report(
        self,
        body: ActionGenerateCredentialReportRequest | ActionGenerateCredentialReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a credential report for the Amazon Web Services account. For more information about the credential
        report, see Getting credential reports in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.generate_credential_report(body, request_options=request_options))

    async def generate_organizations_access_report(
        self,
        body: ActionGenerateOrganizationsAccessReportRequest | ActionGenerateOrganizationsAccessReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a report for service last accessed data for Organizations. You can generate a report for any
        entities (organization root, organizational unit, or account) or policies in your organization. To call this
        operation, you must be signed in using your Organizations management account credentials. You can use your
        long-term IAM user or root user credentials, or temporary credentials from assuming an IAM role. SCPs must be
        enabled for your organization root. You must have the required IAM and Organizations permissions. For more
        information, see Refining permissions using service last accessed data in the IAM User Guide. You can generate a
        service last accessed data report for entities by specifying only the entity's path. This data includes a list
        of services that are allowed by any service control policies (SCPs) that apply to the entity. You can generate a
        service last accessed data report for a policy by specifying an entity's path and an optional Organizations
        policy ID. This data includes a list of services that are allowed by the specified SCP. For each service in both
        report types, the data includes the most recent account activity that the policy allows to account princip

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ReportGenerationLimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.generate_organizations_access_report(body, request_options=request_options)
        )

    async def get_access_key_info(
        self,
        body: ActionGetAccessKeyInfoRequest | ActionGetAccessKeyInfoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the account identifier for the specified access key ID. Access keys consist of two parts: an access
        key ID (for example, AKIAIOSFODNN7EXAMPLE) and a secret access key (for example,
        wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY). For more information about access keys, see Managing Access Keys for
        IAM Users in the IAM User Guide. When you pass an access key ID to this operation, it returns the ID of the
        Amazon Web Services account to which the keys belong. Access key IDs beginning with AKIA are long-term
        credentials for an IAM user or the Amazon Web Services account root user. Access key IDs beginning with ASIA are
        temporary credentials that are created using STS operations. If the account in the response belongs to you, you
        can sign in as the root user and review your root user access keys. Then, you can pull a credentials report to
        learn which IAM user owns the keys. To learn who requested the temporary credentials for an ASIA access key,
        view the STS events in your CloudTrail logs in the IAM User Guide. This operation does not indicate the state of
        the access key. The key might be active, inactive, or deleted. Active keys might not have permissions to perform
        an operation. Pro

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_access_key_info(body, request_options=request_options))

    async def get_access_key_last_used(
        self,
        body: ActionGetAccessKeyLastUsedRequest | ActionGetAccessKeyLastUsedRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about when the specified access key was last used. The information includes the date
        and time of last use, along with the Amazon Web Services service and Region that were specified in the last
        request made with that key.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_access_key_last_used(body, request_options=request_options))

    async def get_account_authorization_details(
        self,
        body: ActionGetAccountAuthorizationDetailsRequest | ActionGetAccountAuthorizationDetailsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about all IAM users, groups, roles, and policies in your Amazon Web Services account,
        including their relationships to one another. Use this operation to obtain a snapshot of the configuration of
        IAM permissions (users, groups, roles, and policies) in your account. Policies returned by this operation are
        URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON
        text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in
        the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding
        automatically. You can optionally filter the results using the Filter parameter. You can paginate the results
        using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_account_authorization_details(body, request_options=request_options)
        )

    async def get_account_properties(
        self,
        body: ActionGetAccountPropertiesRequest | ActionGetAccountPropertiesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the account-level properties for the caller's Amazon Web Services account. Account properties are
        configuration settings that control account-wide IAM features such as Role Manager. The service returns
        properties as key-value pairs in Namespace/PropertyName format. Each namespace groups related configuration
        settings. Use PutAccountProperties to modify these properties.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_account_properties(body, request_options=request_options))

    async def get_account_summary(
        self,
        body: ActionGetAccountSummaryRequest | ActionGetAccountSummaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about IAM entity usage and IAM quotas in the Amazon Web Services account. For
        information about IAM quotas, see IAM and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_account_summary(body, request_options=request_options))

    async def get_caller_identity(
        self,
        body: ActionGetCallerIdentityRequest | ActionGetCallerIdentityRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details about the IAM user or role whose credentials are used to call the operation. No permissions
        are required to perform this operation. If an administrator attaches a policy to your identity that explicitly
        denies access to the sts:GetCallerIdentity action, you can still perform this operation. Permissions are not
        required because the same information is returned when access is denied. To view an example response, see I Am
        Not Authorized to Perform: iam:DeleteVirtualMFADevice in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_caller_identity(body, request_options=request_options))

    async def get_context_keys_for_custom_policy(
        self,
        body: ActionGetContextKeysForCustomPolicyRequest | ActionGetContextKeysForCustomPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of all of the context keys referenced in the input policies. The policies are supplied as a list
        of one or more strings. To get the context keys from policies associated with an IAM user, group, or role, use
        GetContextKeysForPrincipalPolicy. Context keys are variables maintained by Amazon Web Services and its services
        that provide details about the context of an API query request. Context keys can be evaluated by testing against
        a value specified in an IAM policy. Use GetContextKeysForCustomPolicy to understand what key names and values
        you must supply when you call SimulateCustomPolicy. Note that all parameters are shown in unencoded form here
        for clarity but must be URL encoded to be included as a part of a real HTML request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_context_keys_for_custom_policy(body, request_options=request_options)
        )

    async def get_context_keys_for_principal_policy(
        self,
        body: ActionGetContextKeysForPrincipalPolicyRequest | ActionGetContextKeysForPrincipalPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of all of the context keys referenced in all the IAM policies that are attached to the specified
        IAM entity. The entity can be an IAM user, group, or role. If you specify a user, then the request also includes
        all of the policies attached to groups that the user is a member of. You can optionally include a list of one or
        more additional policies, specified as strings. If you want to include only a list of policies by string, use
        GetContextKeysForCustomPolicy instead. Note: This operation discloses information about the permissions granted
        to other users. If you do not want users to see other user's permissions, then consider allowing them to use
        GetContextKeysForCustomPolicy instead. Context keys are variables maintained by Amazon Web Services and its
        services that provide details about the context of an API query request. Context keys can be evaluated by
        testing against a value in an IAM policy. Use GetContextKeysForPrincipalPolicy to understand what key names and
        values you must supply when you call SimulatePrincipalPolicy. This operation doesn't return context keys
        referenced by service control policies (SCPs). Only context keys referenced by the identity-based polic

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_context_keys_for_principal_policy(body, request_options=request_options)
        )

    async def get_credential_report(
        self,
        body: ActionGetCredentialReportRequest | ActionGetCredentialReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a credential report for the Amazon Web Services account. For more information about the credential
        report, see Getting credential reports in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CredentialReportExpiredException; CredentialReportNotPresentException
                CredentialReportNotReadyException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_credential_report(body, request_options=request_options))

    async def get_delegated_access_token(
        self,
        body: ActionGetDelegatedAccessTokenRequest | ActionGetDelegatedAccessTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exchanges a trade-in token for temporary Amazon Web Services credentials with the permissions associated with
        the assumed principal. This operation allows you to obtain credentials for a specific principal based on a
        trade-in token, enabling delegation of access to Amazon Web Services resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredTradeInTokenException; PackedPolicyTooLargeException RegionDisabledException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_delegated_access_token(body, request_options=request_options))

    async def get_federation_token(
        self,
        body: ActionGetFederationTokenRequest | ActionGetFederationTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary security credentials (consisting of an access key ID, a secret access key, and a
        security token) for a user. A typical use is in a proxy application that gets temporary security credentials on
        behalf of distributed applications inside a corporate network. You must call the GetFederationToken operation
        using the long-term security credentials of an IAM user. As a result, this call is appropriate in contexts where
        those credentials can be safeguarded, usually in a server-based application. For a comparison of
        GetFederationToken with the other API operations that produce temporary credentials, see Requesting Temporary
        Security Credentials and Compare STS credentials in the IAM User Guide. Although it is possible to call
        GetFederationToken using the security credentials of an Amazon Web Services account root user rather than an IAM
        user that you create for the purpose of a proxy application, we do not recommend it. For more information, see
        Safeguard your root user credentials and don't use them for everyday tasks in the IAM User Guide. You can create
        a mobile-based or browser-based app that can authenticate users using a web identity provider like Login with

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: MalformedPolicyDocumentException; PackedPolicyTooLargeException RegionDisabledException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.get_federation_token(body, request_options=request_options))

    async def get_human_readable_summary(
        self,
        body: ActionGetHumanReadableSummaryRequest | ActionGetHumanReadableSummaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a human readable summary for a given entity. At this time, the only supported entity type is
        delegation-request This method uses a Large Language Model (LLM) to generate the summary. If a delegation
        request has no owner or owner account, GetHumanReadableSummary for that delegation request can be called by any
        account. If the owner account is assigned but there is no owner id, only identities within that owner account
        can call GetHumanReadableSummary for the delegation request to retrieve a summary of that request. Once the
        delegation request is fully owned, the owner of the request gets a default permission to get that delegation
        request. For more details, read default permissions granted to delegation requests. These rules are identical to
        GetDelegationRequest API behavior, such that a party who has permissions to call GetDelegationRequest for a
        given delegation request will always be able to retrieve the human readable summary for that request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_human_readable_summary(body, request_options=request_options))

    async def get_organizations_access_report(
        self,
        body: ActionGetOrganizationsAccessReportRequest | ActionGetOrganizationsAccessReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the service last accessed data report for Organizations that was previously generated using the
        GenerateOrganizationsAccessReport operation. This operation retrieves the status of your report job and the
        report contents. Depending on the parameters that you passed when you generated the report, the data returned
        could include different information. For details, see GenerateOrganizationsAccessReport. To call this operation,
        you must be signed in to the management account in your organization. SCPs must be enabled for your organization
        root. You must have permissions to perform this operation. For more information, see Refining permissions using
        service last accessed data in the IAM User Guide. For each service that principals in an account (root user, IAM
        users, or IAM roles) could access using SCPs, the operation returns details about the most recent access
        attempt. If there was no attempt, the service is listed without details about the most recent attempt to access
        the service. If the operation fails, it returns the reason that it failed. By default, the list is sorted by
        service namespace.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_organizations_access_report(body, request_options=request_options)
        )

    async def get_outbound_web_identity_federation_info(
        self,
        body: ActionGetOutboundWebIdentityFederationInfoRequest | ActionGetOutboundWebIdentityFederationInfoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the configuration information for the outbound identity federation feature in your Amazon Web
        Services account. The response includes the unique issuer URL for your Amazon Web Services account and the
        current enabled/disabled status of the feature. Use this operation to obtain the issuer URL that you need to
        configure trust relationships with external services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureDisabledException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_outbound_web_identity_federation_info(
                body, request_options=request_options
            ),
        )

    async def get_role_template_version(
        self,
        body: ActionGetRoleTemplateVersionRequest | ActionGetRoleTemplateVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about a version of the specified role template. Role templates define a reusable
        configuration—including role name and path patterns, trust policy, inline and managed policies, permissions
        boundary, tags, and maximum session duration—that you use to create IAM roles with AcquireRole. If you do not
        specify a minor version, the service returns the template's default minor version.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_role_template_version(body, request_options=request_options))

    async def get_service_linked_role_deletion_status(
        self,
        body: ActionGetServiceLinkedRoleDeletionStatusRequest | ActionGetServiceLinkedRoleDeletionStatusRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the status of your service-linked role deletion. After you use DeleteServiceLinkedRole to submit a
        service-linked role for deletion, you can use the DeletionTaskId parameter in GetServiceLinkedRoleDeletionStatus
        to check the status of the deletion. If the deletion fails, this operation returns the reason that it failed, if
        that information is returned by the service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_service_linked_role_deletion_status(body, request_options=request_options)
        )

    async def get_session_token(
        self,
        body: ActionGetSessionTokenRequest | ActionGetSessionTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a set of temporary credentials for an Amazon Web Services account or IAM user. The credentials
        consist of an access key ID, a secret access key, and a security token. Typically, you use GetSessionToken if
        you want to use MFA to protect programmatic calls to specific Amazon Web Services API operations like Amazon EC2
        StopInstances. MFA-enabled IAM users must call GetSessionToken and submit an MFA code that is associated with
        their MFA device. Using the temporary security credentials that the call returns, IAM users can then make
        programmatic calls to API operations that require MFA authentication. An incorrect MFA code causes the API to
        return an access denied error. For a comparison of GetSessionToken with the other API operations that produce
        temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User
        Guide. No permissions are required for users to perform this operation. The purpose of the sts:GetSessionToken
        operation is to authenticate the user using MFA. You cannot use policies to control authentication operations.
        For more information, see Permissions for GetSessionToken in the IAM User Guide. Session Duration The G

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: RegionDisabledException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_session_token(body, request_options=request_options))

    async def get_subject(
        self, subject_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SubjectDetailResponse:
        """Gets a subject, which associates a certificate identity with authentication attempts. The subject stores
        auditing information such as the status of the last authentication attempt, the certificate data used in the
        attempt, and the last time the associated identity attempted authentication. Required permissions:
        rolesanywhere:GetSubject.

        Args:
            subject_id: The unique identifier of the subject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_subject(subject_id, request_options=request_options))

    async def get_web_identity_token(
        self,
        body: ActionGetWebIdentityTokenRequest | ActionGetWebIdentityTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a signed JSON Web Token (JWT) that represents the calling Amazon Web Services identity. The returned
        JWT can be used to authenticate with external services that support OIDC discovery. The token is signed by
        Amazon Web Services STS and can be publicly verified using the verification keys published at the issuer's JWKS
        endpoint. The GetWebIdentityToken API is not available on the STS Global endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: JWTPayloadSizeExceededException OutboundWebIdentityFederationDisabledException;
                SessionDurationEscalationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_web_identity_token(body, request_options=request_options))

    async def import_crl2(
        self,
        *,
        body: CrlsRequest | CrlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CrlDetailResponse:
        """Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles
        Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.import_crl2(body=body, request_options=request_options))

    async def list_account_aliases(
        self,
        body: ActionListAccountAliasesRequest | ActionListAccountAliasesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the account alias associated with the Amazon Web Services account (Note: you can have only one). For
        information about using an Amazon Web Services account alias, see Creating, deleting, and listing an Amazon Web
        Services account alias in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_account_aliases(body, request_options=request_options))

    async def list_attached_group_policies(
        self,
        body: ActionListAttachedGroupPoliciesRequest | ActionListAttachedGroupPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all managed policies that are attached to the specified IAM group. An IAM group can also have inline
        policies embedded with it. To list the inline policies for a group, use ListGroupPolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified group (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_attached_group_policies(body, request_options=request_options))

    async def list_attached_role_policies(
        self,
        body: ActionListAttachedRolePoliciesRequest | ActionListAttachedRolePoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all managed policies that are attached to the specified IAM role. An IAM role can also have inline
        policies embedded with it. To list the inline policies for a role, use ListRolePolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified role (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_attached_role_policies(body, request_options=request_options))

    async def list_attached_user_policies(
        self,
        body: ActionListAttachedUserPoliciesRequest | ActionListAttachedUserPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all managed policies that are attached to the specified IAM user. An IAM user can also have inline
        policies embedded with it. To list the inline policies for a user, use ListUserPolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified group (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_attached_user_policies(body, request_options=request_options))

    async def list_crls2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCrlsResponse:
        """Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.
        Required permissions: rolesanywhere:ListCrls.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_crls2(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    async def list_entities_for_policy(
        self,
        body: ActionListEntitiesForPolicyRequest | ActionListEntitiesForPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all IAM users, groups, and roles that the specified managed policy is attached to. You can use the
        optional EntityFilter parameter to limit the results to a particular type of entity (users, groups, or roles).
        For example, to list only the roles that are attached to the specified policy, set EntityFilter to Role. You can
        paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_entities_for_policy(body, request_options=request_options))

    async def list_instance_profile_tags(
        self,
        body: ActionListInstanceProfileTagsRequest | ActionListInstanceProfileTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM instance profile. The returned list of tags is sorted
        by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_instance_profile_tags(body, request_options=request_options))

    async def list_mfa_device_tags(
        self,
        body: ActionListMfaDeviceTagsRequest | ActionListMfaDeviceTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM virtual multi-factor authentication (MFA) device. The
        returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_mfa_device_tags(body, request_options=request_options))

    async def list_open_id_connect_provider_tags(
        self,
        body: ActionListOpenIdConnectProviderTagsRequest | ActionListOpenIdConnectProviderTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified OpenID Connect (OIDC)-compatible identity provider. The
        returned list of tags is sorted by tag key. For more information, see About web identity federation. For more
        information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_open_id_connect_provider_tags(body, request_options=request_options)
        )

    async def list_organizations_features(
        self,
        body: ActionListOrganizationsFeaturesRequest | ActionListOrganizationsFeaturesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the centralized root access features enabled for your organization. For more information, see Centrally
        manage root access for member accounts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotManagementOrDelegatedAdministratorException; OrganizationNotFoundException;
                OrganizationNotInAllFeaturesModeException; ServiceAccessNotEnabledException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_organizations_features(body, request_options=request_options))

    async def list_policies_granting_service_access(
        self,
        body: ActionListPoliciesGrantingServiceAccessRequest | ActionListPoliciesGrantingServiceAccessRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of policies that the IAM identity (user, group, or role) can use to access each specified
        service. This operation does not use other policy types when determining whether a resource could access a
        service. These other policy types include resource-based policies, access control lists, Organizations policies,
        IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more
        about the evaluation of policy types, see Evaluating policies in the IAM User Guide. The list of policies
        returned by the operation depends on the ARN of the identity that you provide. User – The list of policies
        includes the managed and inline policies that are attached to the user directly. The list also includes any
        additional managed and inline policies that are attached to the group to which the user belongs. Group – The
        list of policies includes only the managed and inline policies that are attached to the group directly. Policies
        that are attached to the group’s user are not included. Role – The list of policies includes only the managed
        and inline policies that are attached to the role. For each managed policy, this operation returns the ARN and

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_policies_granting_service_access(body, request_options=request_options)
        )

    async def list_policy_tags(
        self,
        body: ActionListPolicyTagsRequest | ActionListPolicyTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM customer managed policy. The returned list of tags is
        sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_policy_tags(body, request_options=request_options))

    async def list_profiles(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProfilesResponse:
        """Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListProfiles.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_profiles(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    async def list_role_tags(
        self,
        body: ActionListRoleTagsRequest | ActionListRoleTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified role. The returned list of tags is sorted by tag key. For
        more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_role_tags(body, request_options=request_options))

    async def list_saml_provider_tags(
        self,
        body: ActionListSamlProviderTagsRequest | ActionListSamlProviderTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified Security Assertion Markup Language (SAML) identity
        provider. The returned list of tags is sorted by tag key. For more information, see About SAML 2.0-based
        federation. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_saml_provider_tags(body, request_options=request_options))

    async def list_server_certificate_tags(
        self,
        body: ActionListServerCertificateTagsRequest | ActionListServerCertificateTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM server certificate. The returned list of tags is sorted
        by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide. For
        certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server
        certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information
        about IAM server certificates, Working with server certificates in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_server_certificate_tags(body, request_options=request_options))

    async def list_subjects(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSubjectsResponse:
        """Lists the subjects in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListSubjects.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_subjects(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists the tags attached to the resource. Required permissions: rolesanywhere:ListTagsForResource.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options)
        )

    async def list_trust_anchors(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTrustAnchorsResponse:
        """Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListTrustAnchors.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_trust_anchors(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    async def list_user_tags(
        self,
        body: ActionListUserTagsRequest | ActionListUserTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to the specified IAM user. The returned list of tags is sorted by tag key.
        For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_user_tags(body, request_options=request_options))

    async def put_account_properties(
        self,
        body: ActionPutAccountPropertiesRequest | ActionPutAccountPropertiesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets account-level properties for the caller's Amazon Web Services account. Account properties are
        configuration settings that control account-wide IAM features such as Role Manager. Specify properties as
        key-value pairs in Namespace/PropertyName format. All properties in a single request must belong to the same
        namespace. Use GetAccountProperties to view the current properties.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_account_properties(body, request_options=request_options))

    async def put_attribute_mapping(
        self,
        profile_id: str,
        *,
        body: ProfilesMappingsRequest | ProfilesMappingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutAttributeMappingResponse:
        """Put an entry in the attribute mapping rules that will be enforced by a given profile. A mapping specifies a
        certificate field and one or more specifiers that have contextual meanings.

        Args:
            profile_id: The unique identifier of the profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_attribute_mapping(profile_id, body=body, request_options=request_options)
        )

    async def put_notification_settings(
        self,
        *,
        body: PutNotificationsSettingsRequest | PutNotificationsSettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutNotificationSettingsResponse:
        """Attaches a list of notification settings to a trust anchor. A notification setting includes information such
        as event name, threshold, status of the notification setting, and the channel to notify. Required permissions:
        rolesanywhere:PutNotificationSettings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_notification_settings(body=body, request_options=request_options)
        )

    async def put_role_permissions_boundary(
        self,
        body: ActionPutRolePermissionsBoundaryRequest | ActionPutRolePermissionsBoundaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates the policy that is specified as the IAM role's permissions boundary. You can use an Amazon
        Web Services managed policy or a customer managed policy to set the boundary for a role. Use the boundary to
        control the maximum permissions that the role can have. Setting a permissions boundary is an advanced feature
        that can affect the permissions for the role. You cannot set the boundary for a service-linked role. Policies
        used as permissions boundaries do not provide permissions. You must also attach a permissions policy to the
        role. To learn how the effective permissions for a role are evaluated, see IAM JSON policy evaluation logic in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException; UnmodifiableEntityException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_role_permissions_boundary(body, request_options=request_options)
        )

    async def put_user_permissions_boundary(
        self,
        body: ActionPutUserPermissionsBoundaryRequest | ActionPutUserPermissionsBoundaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates the policy that is specified as the IAM user's permissions boundary. You can use an Amazon
        Web Services managed policy or a customer managed policy to set the boundary for a user. Use the boundary to
        control the maximum permissions that the user can have. Setting a permissions boundary is an advanced feature
        that can affect the permissions for the user. Policies that are used as permissions boundaries do not provide
        permissions. You must also attach a permissions policy to the user. To learn how the effective permissions for a
        user are evaluated, see IAM JSON policy evaluation logic in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_user_permissions_boundary(body, request_options=request_options)
        )

    async def remove_client_id_from_open_id_connect_provider(
        self,
        body: (
            ActionRemoveClientIdFromOpenIdConnectProviderRequest
            | ActionRemoveClientIdFromOpenIdConnectProviderRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified client ID (also known as audience) from the list of client IDs registered for the
        specified IAM OpenID Connect (OIDC) provider resource object. This operation is idempotent; it does not fail or
        return an error if you try to remove a client ID that does not exist.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_client_id_from_open_id_connect_provider(
                body, request_options=request_options
            ),
        )

    async def reset_notification_settings(
        self,
        *,
        body: ResetNotificationsSettingsRequest | ResetNotificationsSettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResetNotificationSettingsResponse:
        """Resets the custom notification setting to IAM Roles Anywhere default setting. Required permissions:
        rolesanywhere:ResetNotificationSettings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.reset_notification_settings(body=body, request_options=request_options)
        )

    async def resync_mfa_device(
        self,
        body: ActionResyncMfaDeviceRequest | ActionResyncMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Synchronizes the specified MFA device with its IAM resource object on the Amazon Web Services servers. For
        more information about creating and working with virtual MFA devices, see Using a virtual MFA device in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidAuthenticationCodeException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.resync_mfa_device(body, request_options=request_options))

    async def send_delegation_token(
        self,
        body: ActionSendDelegationTokenRequest | ActionSendDelegationTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sends the exchange token for an accepted delegation request. The exchange token is sent to the partner via an
        asynchronous notification channel, established by the partner. The delegation request must be in the ACCEPTED
        state when calling this API. After the SendDelegationToken API call is successful, the request transitions to a
        FINALIZED state and cannot be rolled back. However, a user may reject an accepted request before the
        SendDelegationToken API is called. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.send_delegation_token(body, request_options=request_options))

    async def set_default_policy_version(
        self,
        body: ActionSetDefaultPolicyVersionRequest | ActionSetDefaultPolicyVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the specified version of the specified policy as the policy's default (operative) version. This
        operation affects all users, groups, and roles that the policy is attached to. To list the users, groups, and
        roles that the policy is attached to, use ListEntitiesForPolicy. For information about managed policies, see
        Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_default_policy_version(body, request_options=request_options))

    async def set_security_token_service_preferences(
        self,
        body: ActionSetSecurityTokenServicePreferencesRequest | ActionSetSecurityTokenServicePreferencesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the specified version of the global endpoint token as the token version used for the Amazon Web Services
        account. By default, Security Token Service (STS) is available as a global service, and all STS requests go to a
        single endpoint at https://sts.amazonaws.com. Amazon Web Services recommends using Regional STS endpoints to
        reduce latency, build in redundancy, and increase session token availability. For information about Regional
        endpoints for STS, see Security Token Service endpoints and quotas in the Amazon Web Services General Reference.
        If you make an STS call to the global endpoint, the resulting session tokens might be valid in some Regions but
        not others. It depends on the version that is set in this operation. Version 1 tokens are valid only in Amazon
        Web Services Regions that are available by default. These tokens do not work in manually enabled Regions, such
        as Asia Pacific (Hong Kong). Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and
        might affect systems where you temporarily store tokens. For information, see Activating and deactivating STS in
        an Amazon Web Services Region in the IAM User Guide. To view the current session token

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_security_token_service_preferences(body, request_options=request_options)
        )

    async def simulate_custom_policy(
        self,
        body: ActionSimulateCustomPolicyRequest | ActionSimulateCustomPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Simulate how a set of IAM policies and optionally a resource-based policy works with a list of API operations
        and Amazon Web Services resources to determine the policies' effective permissions. The policies are provided as
        strings. The simulation does not perform the API operations; it only checks the authorization to determine if
        the simulated policies allow or deny the operations. You can simulate resources that don't exist in your
        account. If you want to simulate existing policies that are attached to an IAM user, group, or role, use
        SimulatePrincipalPolicy instead. Context keys are variables that are maintained by Amazon Web Services and its
        services and which provide details about the context of an API query request. You can use the Condition element
        of an IAM policy to evaluate context keys. To get the list of context keys that the policies require for correct
        simulation, use GetContextKeysForCustomPolicy. If the output is long, you can use MaxItems and Marker parameters
        to paginate the results. The IAM policy simulator evaluates statements in identity-based policies, service
        control policies (SCPs) including their condition keys and resource scoping, and the inputs that you

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException PolicyEvaluationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.simulate_custom_policy(body, request_options=request_options))

    async def simulate_principal_policy(
        self,
        body: ActionSimulatePrincipalPolicyRequest | ActionSimulatePrincipalPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Simulate how a set of IAM policies attached to an IAM entity works with a list of API operations and Amazon
        Web Services resources to determine the policies' effective permissions. The entity can be an IAM user, group,
        or role. If you specify a user, then the simulation also includes all of the policies that are attached to
        groups that the user belongs to. You can simulate resources that don't exist in your account. You can optionally
        include a list of one or more additional policies specified as strings to include in the simulation. If you want
        to simulate only policies specified as strings, use SimulateCustomPolicy instead. You can also optionally
        include one resource-based policy to be evaluated with each of the resources included in the simulation for IAM
        users only. The simulation does not perform the API operations; it only checks the authorization to determine if
        the simulated policies allow or deny the operations. For cross-account simulations, EvalDecisionDetails returns
        the decision for each policy type (identity-based policy, resource-based policy, and permissions boundary). This
        helps you identify which policy type is responsible for an allow or deny decision when polic

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException PolicyEvaluationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.simulate_principal_policy(body, request_options=request_options))

    async def tag_resource(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Attaches tags to a resource. Required permissions: rolesanywhere:TagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException TooManyTagsException;
                ValidationException ``error`` is ``TooManyTagsException | AccessDeniedException |
                ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(body=body, request_options=request_options))

    async def untag_resource(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes tags from the resource. Required permissions: rolesanywhere:UntagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(body=body, request_options=request_options))

    async def update_assume_role_policy(
        self,
        body: ActionUpdateAssumeRolePolicyRequest | ActionUpdateAssumeRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the policy that grants an IAM entity permission to assume a role. This is typically referred to as
        the "role trust policy". For more information about roles, see Using roles to delegate permissions and federate
        identities.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException MalformedPolicyDocumentException; UnmodifiableEntityException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_assume_role_policy(body, request_options=request_options))

    async def update_open_id_connect_provider_thumbprint(
        self,
        body: (
            ActionUpdateOpenIdConnectProviderThumbprintRequest | ActionUpdateOpenIdConnectProviderThumbprintRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the existing list of server certificate thumbprints associated with an OpenID Connect (OIDC)
        provider resource object with a new list of thumbprints. The list that you pass with this operation completely
        replaces the existing list of thumbprints. (The lists are not merged.) Typically, you need to update a
        thumbprint only when the identity provider certificate changes, which occurs rarely. However, if the provider's
        certificate does change, any attempt to assume an IAM role that specifies the OIDC provider as a principal fails
        until the certificate thumbprint is updated. Amazon Web Services secures communication with OIDC identity
        providers (IdPs) using our library of trusted root certificate authorities (CAs) to verify the JSON Web Key Set
        (JWKS) endpoint's TLS certificate. If your OIDC IdP relies on a certificate that is not signed by one of these
        trusted CAs, only then we secure communication using the thumbprints set in the IdP's configuration. Trust for
        the OIDC provider is derived from the provider certificate and is validated by the thumbprint. Therefore, it is
        best to limit access to the UpdateOpenIDConnectProviderThumbprint operation to highly privileged users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_open_id_connect_provider_thumbprint(
                body, request_options=request_options
            ),
        )

    async def update_role_description(
        self,
        body: ActionUpdateRoleDescriptionRequest | ActionUpdateRoleDescriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Use UpdateRole instead. Modifies only the description of a role. This operation performs the same function as
        the Description parameter in the UpdateRole operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException UnmodifiableEntityException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_role_description(body, request_options=request_options))

    async def upload_ssh_public_key(
        self,
        body: ActionUploadSshPublicKeyRequest | ActionUploadSshPublicKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Uploads an SSH public key and associates it with the specified IAM user. The SSH public key uploaded by this
        operation can be used only for authenticating the associated IAM user to an CodeCommit repository. For more
        information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH
        connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateSSHPublicKeyException; InvalidPublicKeyException; UnrecognizedPublicKeyEncodingException
                LimitExceededException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.upload_ssh_public_key(body, request_options=request_options))

    async def upload_server_certificate(
        self,
        body: ActionUploadServerCertificateRequest | ActionUploadServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Uploads a server certificate entity for the Amazon Web Services account. The server certificate entity
        includes a public key certificate, a private key, and an optional certificate chain, which should all be
        PEM-encoded. We recommend that you use Certificate Manager to provision, manage, and deploy your server
        certificates. With ACM you can request a certificate, deploy it to Amazon Web Services resources, and let ACM
        handle certificate renewals for you. Certificates provided by ACM are free. For more information about using
        ACM, see the Certificate Manager User Guide. For more information about working with server certificates, see
        Working with server certificates in the IAM User Guide. This topic includes a list of Amazon Web Services
        services that can use the server certificates that you manage with IAM. For information about the number of
        server certificates you can upload, see IAM and STS quotas in the IAM User Guide. Because the body of the public
        key certificate, private key, and the certificate chain can be large, you should use POST rather than GET when
        calling UploadServerCertificate. For information about setting up signatures and authorization through the API,
        see Signi

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException; KeyPairMismatchException; MalformedCertificateException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.upload_server_certificate(body, request_options=request_options))

    async def upload_signing_certificate(
        self,
        body: ActionUploadSigningCertificateRequest | ActionUploadSigningCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Uploads an X.509 signing certificate and associates it with the specified IAM user. Some Amazon Web Services
        services require you to use certificates to validate requests that are signed with a corresponding private key.
        When you upload the certificate, its default status is Active. For information about when you would use an X.509
        signing certificate, see Managing server certificates in IAM in the IAM User Guide. If the UserName is not
        specified, the IAM user name is determined implicitly based on the Amazon Web Services access key ID used to
        sign the request. This operation works for access keys under the Amazon Web Services account. Consequently, you
        can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web
        Services account has no associated users. Because the body of an X.509 certificate can be large, you should use
        POST rather than GET when calling UploadSigningCertificate. For information about setting up signatures and
        authorization through the API, see Signing Amazon Web Services API requests in the Amazon Web Services General
        Reference. For general information about using the Query API with IAM, see Making query requests in t

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; DuplicateCertificateException; EntityAlreadyExistsException;
                LimitExceededException InvalidCertificateException; MalformedCertificateException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.upload_signing_certificate(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def acquire_role(
        self,
        body: ActionAcquireRoleRequest | ActionAcquireRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcquireRoleErrorBody]:
        """Creates an IAM role from the specified role template. The new role takes its configuration—including its
        name, path, trust policy, inline and managed policies, permissions boundary, tags, and maximum session
        duration—from the role template version that you specify. For more information about roles, see IAM roles in the
        IAM User Guide. If the template version defines parameters, use the ReplacementValues parameter to supply the
        values that the service substitutes into the role during creation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcquireRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAcquireRoleRequest | ActionAcquireRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=acquire_role_error_mapper,
            request_options=request_options,
        )

    def add_client_id_to_open_id_connect_provider(
        self,
        body: ActionAddClientIdToOpenIdConnectProviderRequest | ActionAddClientIdToOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddClientIdToOpenIdConnectProviderErrorBody]:
        """Adds a new client ID (also known as audience) to the list of client IDs already registered for the specified
        IAM OpenID Connect (OIDC) provider resource. This operation is idempotent; it does not fail or return an error
        if you add an existing client ID to the provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddClientIDToOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAddClientIdToOpenIdConnectProviderRequest
                        | ActionAddClientIdToOpenIdConnectProviderRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_client_id_to_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    def assume_role(
        self,
        body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRoleErrorBody]:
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
            error_mapper=assume_role_error_mapper,
            request_options=request_options,
        )

    def assume_role_with_saml(
        self,
        body: ActionAssumeRoleWithSamlRequest | ActionAssumeRoleWithSamlRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRoleWithSamlErrorBody]:
        """Returns a set of temporary security credentials for users who have been authenticated via a SAML
        authentication response. This operation provides a mechanism for tying an enterprise identity store or directory
        to role-based Amazon Web Services access without user-specific credentials or configuration. For a comparison of
        AssumeRoleWithSAML with the other API operations that produce temporary credentials, see Requesting Temporary
        Security Credentials and Compare STS credentials in the IAM User Guide. The temporary security credentials
        returned by this operation consist of an access key ID, a secret access key, and a security token. Applications
        can use these temporary security credentials to sign calls to Amazon Web Services services. AssumeRoleWithSAML
        will not work on IAM Identity Center managed roles. These roles' names start with AWSReservedSSO_. Session
        Duration By default, the temporary security credentials created by AssumeRoleWithSAML last for one hour.
        However, you can use the optional DurationSeconds parameter to specify the duration of your session. Your role
        session lasts for the duration that you specify, or until the time specified in the SAML authentication
        response's

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=AssumeRoleWithSAML"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAssumeRoleWithSamlRequest | ActionAssumeRoleWithSamlRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=assume_role_with_saml_error_mapper,
            request_options=request_options,
        )

    def assume_role_with_web_identity(
        self,
        body: ActionAssumeRoleWithWebIdentityRequest | ActionAssumeRoleWithWebIdentityRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRoleWithWebIdentityErrorBody]:
        """Returns a set of temporary security credentials for users who have been authenticated in a mobile or web
        application with a web identity provider. Example providers include the OAuth 2.0 providers Login with Amazon
        and Facebook, or any OpenID Connect-compatible identity provider such as Google or Amazon Cognito federated
        identities. For mobile applications, we recommend that you use Amazon Cognito. You can use Amazon Cognito with
        the Amazon Web Services SDK for iOS Developer Guide and the Amazon Web Services SDK for Android Developer Guide
        to uniquely identify a user. You can also supply the user with a consistent identity throughout the lifetime of
        an application. To learn more about Amazon Cognito, see Amazon Cognito identity pools in Amazon Cognito
        Developer Guide. Calling AssumeRoleWithWebIdentity does not require the use of Amazon Web Services security
        credentials. Therefore, you can distribute an application (for example, on mobile devices) that requests
        temporary security credentials without including long-term Amazon Web Services credentials in the application.
        You also don't need to deploy server-based proxy services that use long-term Amazon Web Services credentials.
        Inst

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=AssumeRoleWithWebIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssumeRoleWithWebIdentityRequest | ActionAssumeRoleWithWebIdentityRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=assume_role_with_web_identity_error_mapper,
            request_options=request_options,
        )

    def assume_root(
        self,
        body: ActionAssumeRootRequest | ActionAssumeRootRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRootErrorBody]:
        """Returns a set of short term credentials you can use to perform privileged tasks on a member account in your
        organization. You must use credentials from an Organizations management account or a delegated administrator
        account for IAM to call AssumeRoot. You cannot use root user credentials to make this call. Before you can
        launch a privileged session, you must have centralized root access in your organization. For steps to enable
        this feature, see Centralize root access for member accounts in the IAM User Guide. The STS global endpoint is
        not supported for AssumeRoot. You must send this request to a Regional STS endpoint. For more information, see
        Endpoints. You can track AssumeRoot in CloudTrail logs to determine what actions were performed in a session.
        For more information, see Track privileged tasks in CloudTrail in the IAM User Guide. When granting access to
        privileged tasks you should only grant the necessary permissions required to perform that task. For more
        information, see Security best practices in IAM. In addition, you can use service control policies (SCPs) to
        manage and limit permissions in your organization. See General examples in the Organizations User Guide for mor

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=AssumeRoot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAssumeRootRequest | ActionAssumeRootRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=assume_root_error_mapper,
            request_options=request_options,
        )

    def change_password(
        self,
        body: ActionChangePasswordRequest | ActionChangePasswordRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ChangePasswordErrorBody]:
        """Changes the password of the IAM user who is calling this operation. This operation can be performed using the
        CLI, the Amazon Web Services API, or the My Security Credentials page in the Amazon Web Services Management
        Console. The Amazon Web Services account root user password is not affected by this operation. Use
        UpdateLoginProfile to use the CLI, the Amazon Web Services API, or the Users page in the IAM console to change
        the password for any IAM user. For more information about modifying passwords, see Managing passwords in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ChangePassword"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionChangePasswordRequest | ActionChangePasswordRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=change_password_error_mapper,
            request_options=request_options,
        )

    def create_account_alias(
        self,
        body: ActionCreateAccountAliasRequest | ActionCreateAccountAliasRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAccountAliasErrorBody]:
        """Creates an alias for your Amazon Web Services account. For information about using an Amazon Web Services
        account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web
        Services Sign-In User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateAccountAlias"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateAccountAliasRequest | ActionCreateAccountAliasRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_account_alias_error_mapper,
            request_options=request_options,
        )

    def create_profile(
        self,
        *,
        body: ProfilesRequest | ProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDetailResponse, CreateProfileErrorBody]:
        """Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to
        intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilesRequest | ProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileDetailResponse],
            error_mapper=create_profile_error_mapper,
            request_options=request_options,
        )

    def create_service_linked_role(
        self,
        body: ActionCreateServiceLinkedRoleRequest | ActionCreateServiceLinkedRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServiceLinkedRoleErrorBody]:
        """Creates an IAM role that is linked to a specific Amazon Web Services service. The service controls the
        attached policies and when the role can be deleted. This helps ensure that the service is not broken by an
        unexpectedly changed or deleted role, which could put your Amazon Web Services resources into an unknown state.
        Allowing the service to control the role helps improve service stability and proper cleanup when a service and
        its role are no longer needed. For more information, see Using service-linked roles in the IAM User Guide. To
        attach a policy to this service-linked role, you must make the request using the Amazon Web Services service
        that depends on this role.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateServiceLinkedRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateServiceLinkedRoleRequest | ActionCreateServiceLinkedRoleRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_service_linked_role_error_mapper,
            request_options=request_options,
        )

    def create_trust_anchor(
        self,
        *,
        body: TrustanchorsRequest | TrustanchorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustAnchorDetailResponse, CreateTrustAnchorErrorBody]:
        """Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You
        can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA
        certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued
        by the CA in exchange for temporary Amazon Web Services credentials. Required permissions:
        rolesanywhere:CreateTrustAnchor.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/trustanchors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrustanchorsRequest | TrustanchorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TrustAnchorDetailResponse],
            error_mapper=create_trust_anchor_error_mapper,
            request_options=request_options,
        )

    def deactivate_mfa_device(
        self,
        body: ActionDeactivateMfaDeviceRequest | ActionDeactivateMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateMfaDeviceErrorBody]:
        """Deactivates the specified MFA device and removes it from association with the user name for which it was
        originally enabled. For more information about creating and working with virtual MFA devices, see Enabling a
        virtual multi-factor authentication (MFA) device in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeactivateMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeactivateMfaDeviceRequest | ActionDeactivateMfaDeviceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deactivate_mfa_device_error_mapper,
            request_options=request_options,
        )

    def decode_authorization_message(
        self,
        body: ActionDecodeAuthorizationMessageRequest | ActionDecodeAuthorizationMessageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecodeAuthorizationMessageErrorBody]:
        """Decodes additional information about the authorization status of a request from an encoded message returned
        in response to an Amazon Web Services request. For example, if a user is not authorized to perform an operation
        that he or she has requested, the request returns a Client.UnauthorizedOperation response (an HTTP 403
        response). Some Amazon Web Services operations additionally return an encoded message that can provide details
        about this authorization failure. Only certain Amazon Web Services operations return an encoded authorization
        message. The documentation for an individual operation indicates whether that operation returns an encoded
        message in addition to returning an HTTP code. The message is encoded because the details of the authorization
        status can contain privileged information that the user who requested the operation should not see. To decode an
        authorization status message, a user must be granted permissions through an IAM policy to request the
        DecodeAuthorizationMessage (sts:DecodeAuthorizationMessage) action. The decoded message includes the following
        type of information: Whether the request was denied due to an explicit deny or due to the absence of an explicit

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=DecodeAuthorizationMessage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDecodeAuthorizationMessageRequest | ActionDecodeAuthorizationMessageRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=decode_authorization_message_error_mapper,
            request_options=request_options,
        )

    def delete_account_alias(
        self,
        body: ActionDeleteAccountAliasRequest | ActionDeleteAccountAliasRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccountAliasErrorBody]:
        """Deletes the specified Amazon Web Services account alias. For information about using an Amazon Web Services
        account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web
        Services Sign-In User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAccountAlias"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteAccountAliasRequest | ActionDeleteAccountAliasRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_account_alias_error_mapper,
            request_options=request_options,
        )

    def delete_attribute_mapping(
        self,
        profile_id: str,
        certificate_field: str,
        *,
        specifiers: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAttributeMappingResponse, DeleteAttributeMappingErrorBody]:
        """Delete an entry from the attribute mapping rules enforced by a given profile.

        Args:
            profile_id: The unique identifier of the profile.
            certificate_field: Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates.
            specifiers: A list of specifiers of a certificate field; for example, CN, OU, UID from a Subject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/profiles/{profileId}/mappings"
            ),
            path_params=[param[str]("profileId", profile_id)],
            query_params=[
                param[str]("certificateField", certificate_field),
                param[list[str] | None]("specifiers", specifiers),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAttributeMappingResponse],
            error_mapper=delete_attribute_mapping_error_mapper,
            request_options=request_options,
        )

    def delete_role_permissions_boundary(
        self,
        body: ActionDeleteRolePermissionsBoundaryRequest | ActionDeleteRolePermissionsBoundaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRolePermissionsBoundaryErrorBody]:
        """Deletes the permissions boundary for the specified IAM role. You cannot set the boundary for a service-linked
        role. Deleting the permissions boundary for a role might increase its permissions. For example, it might allow
        anyone who assumes the role to perform all the actions granted in its permissions policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRolePermissionsBoundary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteRolePermissionsBoundaryRequest | ActionDeleteRolePermissionsBoundaryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_role_permissions_boundary_error_mapper,
            request_options=request_options,
        )

    def delete_service_linked_role(
        self,
        body: ActionDeleteServiceLinkedRoleRequest | ActionDeleteServiceLinkedRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServiceLinkedRoleErrorBody]:
        """Submits a service-linked role deletion request and returns a DeletionTaskId, which you can use to check the
        status of the deletion. Before you call this operation, confirm that the role has no active sessions and that
        any resources used by the role in the linked service are deleted. If you call this operation more than once for
        the same service-linked role and an earlier deletion task is not complete, then the DeletionTaskId of the
        earlier request is returned. If you submit a deletion request for a service-linked role whose linked service is
        still accessing a resource, then the deletion task fails. If it fails, the GetServiceLinkedRoleDeletionStatus
        operation returns the reason for the failure, usually including the resources that must be deleted. To delete
        the service-linked role, you must first remove those resources from the linked service and then submit the
        deletion request again. Resources are specific to the service that is linked to the role. For more information
        about removing resources from a service, see the Amazon Web Services documentation for your service. For more
        information about service-linked roles, see Roles terms and concepts: Amazon Web Services service-linked

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteServiceLinkedRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteServiceLinkedRoleRequest | ActionDeleteServiceLinkedRoleRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_service_linked_role_error_mapper,
            request_options=request_options,
        )

    def delete_user_permissions_boundary(
        self,
        body: ActionDeleteUserPermissionsBoundaryRequest | ActionDeleteUserPermissionsBoundaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPermissionsBoundaryErrorBody]:
        """Deletes the permissions boundary for the specified IAM user. Deleting the permissions boundary for a user
        might increase its permissions by allowing the user to perform all the actions granted in its permissions
        policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUserPermissionsBoundary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteUserPermissionsBoundaryRequest | ActionDeleteUserPermissionsBoundaryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_permissions_boundary_error_mapper,
            request_options=request_options,
        )

    def disable_organizations_root_credentials_management(
        self,
        body: (
            ActionDisableOrganizationsRootCredentialsManagementRequest
            | ActionDisableOrganizationsRootCredentialsManagementRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableOrganizationsRootCredentialsManagementErrorBody]:
        """Disables the management of privileged root user credentials across member accounts in your organization. When
        you disable this feature, the management account and the delegated administrator for IAM can no longer manage
        root user credentials for member accounts in your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableOrganizationsRootCredentialsManagement"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableOrganizationsRootCredentialsManagementRequest
                        | ActionDisableOrganizationsRootCredentialsManagementRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_organizations_root_credentials_management_error_mapper,
            request_options=request_options,
        )

    def disable_organizations_root_sessions(
        self,
        body: ActionDisableOrganizationsRootSessionsRequest | ActionDisableOrganizationsRootSessionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableOrganizationsRootSessionsErrorBody]:
        """Disables root user sessions for privileged tasks across member accounts in your organization. When you
        disable this feature, the management account and the delegated administrator for IAM can no longer perform
        privileged tasks on member accounts in your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableOrganizationsRootSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDisableOrganizationsRootSessionsRequest | ActionDisableOrganizationsRootSessionsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_organizations_root_sessions_error_mapper,
            request_options=request_options,
        )

    def disable_outbound_web_identity_federation(
        self,
        body: ActionDisableOutboundWebIdentityFederationRequest | ActionDisableOutboundWebIdentityFederationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableOutboundWebIdentityFederationErrorBody]:
        """Disables the outbound identity federation feature for your Amazon Web Services account. When disabled, IAM
        principals in the account cannot use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for
        authentication with external services. This operation does not affect tokens that were issued before the feature
        was disabled.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableOutboundWebIdentityFederation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableOutboundWebIdentityFederationRequest
                        | ActionDisableOutboundWebIdentityFederationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_outbound_web_identity_federation_error_mapper,
            request_options=request_options,
        )

    def enable_organizations_root_credentials_management(
        self,
        body: (
            ActionEnableOrganizationsRootCredentialsManagementRequest
            | ActionEnableOrganizationsRootCredentialsManagementRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableOrganizationsRootCredentialsManagementErrorBody]:
        """Enables the management of privileged root user credentials across member accounts in your organization. When
        you enable root credentials management for centralized root access, the management account and the delegated
        administrator for IAM can manage root user credentials for member accounts in your organization. Before you
        enable centralized root access, you must have an account configured with the following settings: You must manage
        your Amazon Web Services accounts in Organizations. Enable trusted access for Identity and Access Management in
        Organizations. For details, see IAM and Organizations in the Organizations User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableOrganizationsRootCredentialsManagement"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableOrganizationsRootCredentialsManagementRequest
                        | ActionEnableOrganizationsRootCredentialsManagementRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_organizations_root_credentials_management_error_mapper,
            request_options=request_options,
        )

    def enable_organizations_root_sessions(
        self,
        body: ActionEnableOrganizationsRootSessionsRequest | ActionEnableOrganizationsRootSessionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableOrganizationsRootSessionsErrorBody]:
        """Allows the management account or delegated administrator to perform privileged tasks on member accounts in
        your organization. For more information, see Centrally manage root access for member accounts in the Identity
        and Access Management User Guide. Before you enable this feature, you must have an account configured with the
        following settings: You must manage your Amazon Web Services accounts in Organizations. Enable trusted access
        for Identity and Access Management in Organizations. For details, see IAM and Organizations in the Organizations
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableOrganizationsRootSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableOrganizationsRootSessionsRequest | ActionEnableOrganizationsRootSessionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_organizations_root_sessions_error_mapper,
            request_options=request_options,
        )

    def enable_outbound_web_identity_federation(
        self,
        body: ActionEnableOutboundWebIdentityFederationRequest | ActionEnableOutboundWebIdentityFederationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableOutboundWebIdentityFederationErrorBody]:
        """Enables the outbound identity federation feature for your Amazon Web Services account. When enabled, IAM
        principals in your account can use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for secure
        authentication with external services. This operation also generates a unique issuer URL for your Amazon Web
        Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableOutboundWebIdentityFederation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableOutboundWebIdentityFederationRequest
                        | ActionEnableOutboundWebIdentityFederationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_outbound_web_identity_federation_error_mapper,
            request_options=request_options,
        )

    def generate_credential_report(
        self,
        body: ActionGenerateCredentialReportRequest | ActionGenerateCredentialReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateCredentialReportErrorBody]:
        """Generates a credential report for the Amazon Web Services account. For more information about the credential
        report, see Getting credential reports in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GenerateCredentialReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGenerateCredentialReportRequest | ActionGenerateCredentialReportRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_credential_report_error_mapper,
            request_options=request_options,
        )

    def generate_organizations_access_report(
        self,
        body: ActionGenerateOrganizationsAccessReportRequest | ActionGenerateOrganizationsAccessReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateOrganizationsAccessReportErrorBody]:
        """Generates a report for service last accessed data for Organizations. You can generate a report for any
        entities (organization root, organizational unit, or account) or policies in your organization. To call this
        operation, you must be signed in using your Organizations management account credentials. You can use your
        long-term IAM user or root user credentials, or temporary credentials from assuming an IAM role. SCPs must be
        enabled for your organization root. You must have the required IAM and Organizations permissions. For more
        information, see Refining permissions using service last accessed data in the IAM User Guide. You can generate a
        service last accessed data report for entities by specifying only the entity's path. This data includes a list
        of services that are allowed by any service control policies (SCPs) that apply to the entity. You can generate a
        service last accessed data report for a policy by specifying an entity's path and an optional Organizations
        policy ID. This data includes a list of services that are allowed by the specified SCP. For each service in both
        report types, the data includes the most recent account activity that the policy allows to account princip

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GenerateOrganizationsAccessReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionGenerateOrganizationsAccessReportRequest | ActionGenerateOrganizationsAccessReportRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_organizations_access_report_error_mapper,
            request_options=request_options,
        )

    def get_access_key_info(
        self,
        body: ActionGetAccessKeyInfoRequest | ActionGetAccessKeyInfoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the account identifier for the specified access key ID. Access keys consist of two parts: an access
        key ID (for example, AKIAIOSFODNN7EXAMPLE) and a secret access key (for example,
        wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY). For more information about access keys, see Managing Access Keys for
        IAM Users in the IAM User Guide. When you pass an access key ID to this operation, it returns the ID of the
        Amazon Web Services account to which the keys belong. Access key IDs beginning with AKIA are long-term
        credentials for an IAM user or the Amazon Web Services account root user. Access key IDs beginning with ASIA are
        temporary credentials that are created using STS operations. If the account in the response belongs to you, you
        can sign in as the root user and review your root user access keys. Then, you can pull a credentials report to
        learn which IAM user owns the keys. To learn who requested the temporary credentials for an ASIA access key,
        view the STS events in your CloudTrail logs in the IAM User Guide. This operation does not indicate the state of
        the access key. The key might be active, inactive, or deleted. Active keys might not have permissions to perform
        an operation. Pro

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetAccessKeyInfo"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetAccessKeyInfoRequest | ActionGetAccessKeyInfoRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_access_key_last_used(
        self,
        body: ActionGetAccessKeyLastUsedRequest | ActionGetAccessKeyLastUsedRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves information about when the specified access key was last used. The information includes the date
        and time of last use, along with the Amazon Web Services service and Region that were specified in the last
        request made with that key.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccessKeyLastUsed"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAccessKeyLastUsedRequest | ActionGetAccessKeyLastUsedRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_account_authorization_details(
        self,
        body: ActionGetAccountAuthorizationDetailsRequest | ActionGetAccountAuthorizationDetailsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountAuthorizationDetailsErrorBody]:
        """Retrieves information about all IAM users, groups, roles, and policies in your Amazon Web Services account,
        including their relationships to one another. Use this operation to obtain a snapshot of the configuration of
        IAM permissions (users, groups, roles, and policies) in your account. Policies returned by this operation are
        URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON
        text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in
        the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding
        automatically. You can optionally filter the results using the Filter parameter. You can paginate the results
        using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccountAuthorizationDetails"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAccountAuthorizationDetailsRequest | ActionGetAccountAuthorizationDetailsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_account_authorization_details_error_mapper,
            request_options=request_options,
        )

    def get_account_properties(
        self,
        body: ActionGetAccountPropertiesRequest | ActionGetAccountPropertiesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountPropertiesErrorBody]:
        """Retrieves the account-level properties for the caller's Amazon Web Services account. Account properties are
        configuration settings that control account-wide IAM features such as Role Manager. The service returns
        properties as key-value pairs in Namespace/PropertyName format. Each namespace groups related configuration
        settings. Use PutAccountProperties to modify these properties.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccountProperties"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAccountPropertiesRequest | ActionGetAccountPropertiesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_account_properties_error_mapper,
            request_options=request_options,
        )

    def get_account_summary(
        self,
        body: ActionGetAccountSummaryRequest | ActionGetAccountSummaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountSummaryErrorBody]:
        """Retrieves information about IAM entity usage and IAM quotas in the Amazon Web Services account. For
        information about IAM quotas, see IAM and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccountSummary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetAccountSummaryRequest | ActionGetAccountSummaryRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_account_summary_error_mapper,
            request_options=request_options,
        )

    def get_caller_identity(
        self,
        body: ActionGetCallerIdentityRequest | ActionGetCallerIdentityRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns details about the IAM user or role whose credentials are used to call the operation. No permissions
        are required to perform this operation. If an administrator attaches a policy to your identity that explicitly
        denies access to the sts:GetCallerIdentity action, you can still perform this operation. Permissions are not
        required because the same information is returned when access is denied. To view an example response, see I Am
        Not Authorized to Perform: iam:DeleteVirtualMFADevice in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetCallerIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetCallerIdentityRequest | ActionGetCallerIdentityRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_context_keys_for_custom_policy(
        self,
        body: ActionGetContextKeysForCustomPolicyRequest | ActionGetContextKeysForCustomPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContextKeysForCustomPolicyErrorBody]:
        """Gets a list of all of the context keys referenced in the input policies. The policies are supplied as a list
        of one or more strings. To get the context keys from policies associated with an IAM user, group, or role, use
        GetContextKeysForPrincipalPolicy. Context keys are variables maintained by Amazon Web Services and its services
        that provide details about the context of an API query request. Context keys can be evaluated by testing against
        a value specified in an IAM policy. Use GetContextKeysForCustomPolicy to understand what key names and values
        you must supply when you call SimulateCustomPolicy. Note that all parameters are shown in unencoded form here
        for clarity but must be URL encoded to be included as a part of a real HTML request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetContextKeysForCustomPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetContextKeysForCustomPolicyRequest | ActionGetContextKeysForCustomPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_context_keys_for_custom_policy_error_mapper,
            request_options=request_options,
        )

    def get_context_keys_for_principal_policy(
        self,
        body: ActionGetContextKeysForPrincipalPolicyRequest | ActionGetContextKeysForPrincipalPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContextKeysForPrincipalPolicyErrorBody]:
        """Gets a list of all of the context keys referenced in all the IAM policies that are attached to the specified
        IAM entity. The entity can be an IAM user, group, or role. If you specify a user, then the request also includes
        all of the policies attached to groups that the user is a member of. You can optionally include a list of one or
        more additional policies, specified as strings. If you want to include only a list of policies by string, use
        GetContextKeysForCustomPolicy instead. Note: This operation discloses information about the permissions granted
        to other users. If you do not want users to see other user's permissions, then consider allowing them to use
        GetContextKeysForCustomPolicy instead. Context keys are variables maintained by Amazon Web Services and its
        services that provide details about the context of an API query request. Context keys can be evaluated by
        testing against a value in an IAM policy. Use GetContextKeysForPrincipalPolicy to understand what key names and
        values you must supply when you call SimulatePrincipalPolicy. This operation doesn't return context keys
        referenced by service control policies (SCPs). Only context keys referenced by the identity-based polic

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetContextKeysForPrincipalPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionGetContextKeysForPrincipalPolicyRequest | ActionGetContextKeysForPrincipalPolicyRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_context_keys_for_principal_policy_error_mapper,
            request_options=request_options,
        )

    def get_credential_report(
        self,
        body: ActionGetCredentialReportRequest | ActionGetCredentialReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCredentialReportErrorBody]:
        """Retrieves a credential report for the Amazon Web Services account. For more information about the credential
        report, see Getting credential reports in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetCredentialReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetCredentialReportRequest | ActionGetCredentialReportRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_credential_report_error_mapper,
            request_options=request_options,
        )

    def get_delegated_access_token(
        self,
        body: ActionGetDelegatedAccessTokenRequest | ActionGetDelegatedAccessTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDelegatedAccessTokenErrorBody]:
        """Exchanges a trade-in token for temporary Amazon Web Services credentials with the permissions associated with
        the assumed principal. This operation allows you to obtain credentials for a specific principal based on a
        trade-in token, enabling delegation of access to Amazon Web Services resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetDelegatedAccessToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetDelegatedAccessTokenRequest | ActionGetDelegatedAccessTokenRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_delegated_access_token_error_mapper,
            request_options=request_options,
        )

    def get_federation_token(
        self,
        body: ActionGetFederationTokenRequest | ActionGetFederationTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetFederationTokenErrorBody]:
        """Returns a set of temporary security credentials (consisting of an access key ID, a secret access key, and a
        security token) for a user. A typical use is in a proxy application that gets temporary security credentials on
        behalf of distributed applications inside a corporate network. You must call the GetFederationToken operation
        using the long-term security credentials of an IAM user. As a result, this call is appropriate in contexts where
        those credentials can be safeguarded, usually in a server-based application. For a comparison of
        GetFederationToken with the other API operations that produce temporary credentials, see Requesting Temporary
        Security Credentials and Compare STS credentials in the IAM User Guide. Although it is possible to call
        GetFederationToken using the security credentials of an Amazon Web Services account root user rather than an IAM
        user that you create for the purpose of a proxy application, we do not recommend it. For more information, see
        Safeguard your root user credentials and don't use them for everyday tasks in the IAM User Guide. You can create
        a mobile-based or browser-based app that can authenticate users using a web identity provider like Login with

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetFederationToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetFederationTokenRequest | ActionGetFederationTokenRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_federation_token_error_mapper,
            request_options=request_options,
        )

    def get_human_readable_summary(
        self,
        body: ActionGetHumanReadableSummaryRequest | ActionGetHumanReadableSummaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetHumanReadableSummaryErrorBody]:
        """Retrieves a human readable summary for a given entity. At this time, the only supported entity type is
        delegation-request This method uses a Large Language Model (LLM) to generate the summary. If a delegation
        request has no owner or owner account, GetHumanReadableSummary for that delegation request can be called by any
        account. If the owner account is assigned but there is no owner id, only identities within that owner account
        can call GetHumanReadableSummary for the delegation request to retrieve a summary of that request. Once the
        delegation request is fully owned, the owner of the request gets a default permission to get that delegation
        request. For more details, read default permissions granted to delegation requests. These rules are identical to
        GetDelegationRequest API behavior, such that a party who has permissions to call GetDelegationRequest for a
        given delegation request will always be able to retrieve the human readable summary for that request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetHumanReadableSummary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetHumanReadableSummaryRequest | ActionGetHumanReadableSummaryRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_human_readable_summary_error_mapper,
            request_options=request_options,
        )

    def get_organizations_access_report(
        self,
        body: ActionGetOrganizationsAccessReportRequest | ActionGetOrganizationsAccessReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOrganizationsAccessReportErrorBody]:
        """Retrieves the service last accessed data report for Organizations that was previously generated using the
        GenerateOrganizationsAccessReport operation. This operation retrieves the status of your report job and the
        report contents. Depending on the parameters that you passed when you generated the report, the data returned
        could include different information. For details, see GenerateOrganizationsAccessReport. To call this operation,
        you must be signed in to the management account in your organization. SCPs must be enabled for your organization
        root. You must have permissions to perform this operation. For more information, see Refining permissions using
        service last accessed data in the IAM User Guide. For each service that principals in an account (root user, IAM
        users, or IAM roles) could access using SCPs, the operation returns details about the most recent access
        attempt. If there was no attempt, the service is listed without details about the most recent attempt to access
        the service. If the operation fails, it returns the reason that it failed. By default, the list is sorted by
        service namespace.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetOrganizationsAccessReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetOrganizationsAccessReportRequest | ActionGetOrganizationsAccessReportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_organizations_access_report_error_mapper,
            request_options=request_options,
        )

    def get_outbound_web_identity_federation_info(
        self,
        body: ActionGetOutboundWebIdentityFederationInfoRequest | ActionGetOutboundWebIdentityFederationInfoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOutboundWebIdentityFederationInfoErrorBody]:
        """Retrieves the configuration information for the outbound identity federation feature in your Amazon Web
        Services account. The response includes the unique issuer URL for your Amazon Web Services account and the
        current enabled/disabled status of the feature. Use this operation to obtain the issuer URL that you need to
        configure trust relationships with external services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetOutboundWebIdentityFederationInfo"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetOutboundWebIdentityFederationInfoRequest
                        | ActionGetOutboundWebIdentityFederationInfoRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_outbound_web_identity_federation_info_error_mapper,
            request_options=request_options,
        )

    def get_role_template_version(
        self,
        body: ActionGetRoleTemplateVersionRequest | ActionGetRoleTemplateVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRoleTemplateVersionErrorBody]:
        """Retrieves information about a version of the specified role template. Role templates define a reusable
        configuration—including role name and path patterns, trust policy, inline and managed policies, permissions
        boundary, tags, and maximum session duration—that you use to create IAM roles with AcquireRole. If you do not
        specify a minor version, the service returns the template's default minor version.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetRoleTemplateVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetRoleTemplateVersionRequest | ActionGetRoleTemplateVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_role_template_version_error_mapper,
            request_options=request_options,
        )

    def get_service_linked_role_deletion_status(
        self,
        body: ActionGetServiceLinkedRoleDeletionStatusRequest | ActionGetServiceLinkedRoleDeletionStatusRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServiceLinkedRoleDeletionStatusErrorBody]:
        """Retrieves the status of your service-linked role deletion. After you use DeleteServiceLinkedRole to submit a
        service-linked role for deletion, you can use the DeletionTaskId parameter in GetServiceLinkedRoleDeletionStatus
        to check the status of the deletion. If the deletion fails, this operation returns the reason that it failed, if
        that information is returned by the service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetServiceLinkedRoleDeletionStatus"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetServiceLinkedRoleDeletionStatusRequest
                        | ActionGetServiceLinkedRoleDeletionStatusRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_service_linked_role_deletion_status_error_mapper,
            request_options=request_options,
        )

    def get_session_token(
        self,
        body: ActionGetSessionTokenRequest | ActionGetSessionTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSessionTokenErrorBody]:
        """Returns a set of temporary credentials for an Amazon Web Services account or IAM user. The credentials
        consist of an access key ID, a secret access key, and a security token. Typically, you use GetSessionToken if
        you want to use MFA to protect programmatic calls to specific Amazon Web Services API operations like Amazon EC2
        StopInstances. MFA-enabled IAM users must call GetSessionToken and submit an MFA code that is associated with
        their MFA device. Using the temporary security credentials that the call returns, IAM users can then make
        programmatic calls to API operations that require MFA authentication. An incorrect MFA code causes the API to
        return an access denied error. For a comparison of GetSessionToken with the other API operations that produce
        temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User
        Guide. No permissions are required for users to perform this operation. The purpose of the sts:GetSessionToken
        operation is to authenticate the user using MFA. You cannot use policies to control authentication operations.
        For more information, see Permissions for GetSessionToken in the IAM User Guide. Session Duration The G

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetSessionToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetSessionTokenRequest | ActionGetSessionTokenRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_session_token_error_mapper,
            request_options=request_options,
        )

    def get_subject(
        self, subject_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SubjectDetailResponse, GetSubjectErrorBody]:
        """Gets a subject, which associates a certificate identity with authentication attempts. The subject stores
        auditing information such as the status of the last authentication attempt, the certificate data used in the
        attempt, and the last time the associated identity attempted authentication. Required permissions:
        rolesanywhere:GetSubject.

        Args:
            subject_id: The unique identifier of the subject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/subject/{subjectId}"),
            path_params=[param[str]("subjectId", subject_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SubjectDetailResponse],
            error_mapper=get_subject_error_mapper,
            request_options=request_options,
        )

    def get_web_identity_token(
        self,
        body: ActionGetWebIdentityTokenRequest | ActionGetWebIdentityTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetWebIdentityTokenErrorBody]:
        """Returns a signed JSON Web Token (JWT) that represents the calling Amazon Web Services identity. The returned
        JWT can be used to authenticate with external services that support OIDC discovery. The token is signed by
        Amazon Web Services STS and can be publicly verified using the verification keys published at the issuer's JWKS
        endpoint. The GetWebIdentityToken API is not available on the STS Global endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetWebIdentityToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetWebIdentityTokenRequest | ActionGetWebIdentityTokenRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_web_identity_token_error_mapper,
            request_options=request_options,
        )

    def import_crl2(
        self, *, body: CrlsRequest | CrlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, ImportCrl2ErrorBody]:
        """Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles
        Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CrlsRequest | CrlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CrlDetailResponse],
            error_mapper=import_crl2_error_mapper,
            request_options=request_options,
        )

    def list_account_aliases(
        self,
        body: ActionListAccountAliasesRequest | ActionListAccountAliasesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAliasesErrorBody]:
        """Lists the account alias associated with the Amazon Web Services account (Note: you can have only one). For
        information about using an Amazon Web Services account alias, see Creating, deleting, and listing an Amazon Web
        Services account alias in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAccountAliases"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListAccountAliasesRequest | ActionListAccountAliasesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_account_aliases_error_mapper,
            request_options=request_options,
        )

    def list_attached_group_policies(
        self,
        body: ActionListAttachedGroupPoliciesRequest | ActionListAttachedGroupPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAttachedGroupPoliciesErrorBody]:
        """Lists all managed policies that are attached to the specified IAM group. An IAM group can also have inline
        policies embedded with it. To list the inline policies for a group, use ListGroupPolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified group (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAttachedGroupPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListAttachedGroupPoliciesRequest | ActionListAttachedGroupPoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_attached_group_policies_error_mapper,
            request_options=request_options,
        )

    def list_attached_role_policies(
        self,
        body: ActionListAttachedRolePoliciesRequest | ActionListAttachedRolePoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAttachedRolePoliciesErrorBody]:
        """Lists all managed policies that are attached to the specified IAM role. An IAM role can also have inline
        policies embedded with it. To list the inline policies for a role, use ListRolePolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified role (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAttachedRolePolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListAttachedRolePoliciesRequest | ActionListAttachedRolePoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_attached_role_policies_error_mapper,
            request_options=request_options,
        )

    def list_attached_user_policies(
        self,
        body: ActionListAttachedUserPoliciesRequest | ActionListAttachedUserPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAttachedUserPoliciesErrorBody]:
        """Lists all managed policies that are attached to the specified IAM user. An IAM user can also have inline
        policies embedded with it. To list the inline policies for a user, use ListUserPolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified group (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAttachedUserPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListAttachedUserPoliciesRequest | ActionListAttachedUserPoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_attached_user_policies_error_mapper,
            request_options=request_options,
        )

    def list_crls2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCrlsResponse, ListCrls2ErrorBody]:
        """Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.
        Required permissions: rolesanywhere:ListCrls.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crls"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCrlsResponse],
            error_mapper=list_crls2_error_mapper,
            request_options=request_options,
        )

    def list_entities_for_policy(
        self,
        body: ActionListEntitiesForPolicyRequest | ActionListEntitiesForPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEntitiesForPolicyErrorBody]:
        """Lists all IAM users, groups, and roles that the specified managed policy is attached to. You can use the
        optional EntityFilter parameter to limit the results to a particular type of entity (users, groups, or roles).
        For example, to list only the roles that are attached to the specified policy, set EntityFilter to Role. You can
        paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListEntitiesForPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListEntitiesForPolicyRequest | ActionListEntitiesForPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_entities_for_policy_error_mapper,
            request_options=request_options,
        )

    def list_instance_profile_tags(
        self,
        body: ActionListInstanceProfileTagsRequest | ActionListInstanceProfileTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceProfileTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM instance profile. The returned list of tags is sorted
        by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListInstanceProfileTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListInstanceProfileTagsRequest | ActionListInstanceProfileTagsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instance_profile_tags_error_mapper,
            request_options=request_options,
        )

    def list_mfa_device_tags(
        self,
        body: ActionListMfaDeviceTagsRequest | ActionListMfaDeviceTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMfaDeviceTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM virtual multi-factor authentication (MFA) device. The
        returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListMFADeviceTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListMfaDeviceTagsRequest | ActionListMfaDeviceTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_mfa_device_tags_error_mapper,
            request_options=request_options,
        )

    def list_open_id_connect_provider_tags(
        self,
        body: ActionListOpenIdConnectProviderTagsRequest | ActionListOpenIdConnectProviderTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOpenIdConnectProviderTagsErrorBody]:
        """Lists the tags that are attached to the specified OpenID Connect (OIDC)-compatible identity provider. The
        returned list of tags is sorted by tag key. For more information, see About web identity federation. For more
        information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListOpenIDConnectProviderTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListOpenIdConnectProviderTagsRequest | ActionListOpenIdConnectProviderTagsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_open_id_connect_provider_tags_error_mapper,
            request_options=request_options,
        )

    def list_organizations_features(
        self,
        body: ActionListOrganizationsFeaturesRequest | ActionListOrganizationsFeaturesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOrganizationsFeaturesErrorBody]:
        """Lists the centralized root access features enabled for your organization. For more information, see Centrally
        manage root access for member accounts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListOrganizationsFeatures"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListOrganizationsFeaturesRequest | ActionListOrganizationsFeaturesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_organizations_features_error_mapper,
            request_options=request_options,
        )

    def list_policies_granting_service_access(
        self,
        body: ActionListPoliciesGrantingServiceAccessRequest | ActionListPoliciesGrantingServiceAccessRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPoliciesGrantingServiceAccessErrorBody]:
        """Retrieves a list of policies that the IAM identity (user, group, or role) can use to access each specified
        service. This operation does not use other policy types when determining whether a resource could access a
        service. These other policy types include resource-based policies, access control lists, Organizations policies,
        IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more
        about the evaluation of policy types, see Evaluating policies in the IAM User Guide. The list of policies
        returned by the operation depends on the ARN of the identity that you provide. User – The list of policies
        includes the managed and inline policies that are attached to the user directly. The list also includes any
        additional managed and inline policies that are attached to the group to which the user belongs. Group – The
        list of policies includes only the managed and inline policies that are attached to the group directly. Policies
        that are attached to the group’s user are not included. Role – The list of policies includes only the managed
        and inline policies that are attached to the role. For each managed policy, this operation returns the ARN and

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListPoliciesGrantingServiceAccess"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionListPoliciesGrantingServiceAccessRequest | ActionListPoliciesGrantingServiceAccessRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_policies_granting_service_access_error_mapper,
            request_options=request_options,
        )

    def list_policy_tags(
        self,
        body: ActionListPolicyTagsRequest | ActionListPolicyTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPolicyTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM customer managed policy. The returned list of tags is
        sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListPolicyTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListPolicyTagsRequest | ActionListPolicyTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_policy_tags_error_mapper,
            request_options=request_options,
        )

    def list_profiles(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfilesResponse, ListProfilesErrorBody]:
        """Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListProfiles.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profiles"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProfilesResponse],
            error_mapper=list_profiles_error_mapper,
            request_options=request_options,
        )

    def list_role_tags(
        self,
        body: ActionListRoleTagsRequest | ActionListRoleTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRoleTagsErrorBody]:
        """Lists the tags that are attached to the specified role. The returned list of tags is sorted by tag key. For
        more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListRoleTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListRoleTagsRequest | ActionListRoleTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_role_tags_error_mapper,
            request_options=request_options,
        )

    def list_saml_provider_tags(
        self,
        body: ActionListSamlProviderTagsRequest | ActionListSamlProviderTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSamlProviderTagsErrorBody]:
        """Lists the tags that are attached to the specified Security Assertion Markup Language (SAML) identity
        provider. The returned list of tags is sorted by tag key. For more information, see About SAML 2.0-based
        federation. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSAMLProviderTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListSamlProviderTagsRequest | ActionListSamlProviderTagsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_saml_provider_tags_error_mapper,
            request_options=request_options,
        )

    def list_server_certificate_tags(
        self,
        body: ActionListServerCertificateTagsRequest | ActionListServerCertificateTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListServerCertificateTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM server certificate. The returned list of tags is sorted
        by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide. For
        certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server
        certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information
        about IAM server certificates, Working with server certificates in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListServerCertificateTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListServerCertificateTagsRequest | ActionListServerCertificateTagsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_server_certificate_tags_error_mapper,
            request_options=request_options,
        )

    def list_subjects(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubjectsResponse, ListSubjectsErrorBody]:
        """Lists the subjects in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListSubjects.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/subjects"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSubjectsResponse],
            error_mapper=list_subjects_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists the tags attached to the resource. Required permissions: rolesanywhere:ListTagsForResource.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/ListTagsForResource"),
            query_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_trust_anchors(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrustAnchorsResponse, ListTrustAnchorsErrorBody]:
        """Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListTrustAnchors.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/trustanchors"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTrustAnchorsResponse],
            error_mapper=list_trust_anchors_error_mapper,
            request_options=request_options,
        )

    def list_user_tags(
        self,
        body: ActionListUserTagsRequest | ActionListUserTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM user. The returned list of tags is sorted by tag key.
        For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListUserTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListUserTagsRequest | ActionListUserTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_user_tags_error_mapper,
            request_options=request_options,
        )

    def put_account_properties(
        self,
        body: ActionPutAccountPropertiesRequest | ActionPutAccountPropertiesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAccountPropertiesErrorBody]:
        """Sets account-level properties for the caller's Amazon Web Services account. Account properties are
        configuration settings that control account-wide IAM features such as Role Manager. Specify properties as
        key-value pairs in Namespace/PropertyName format. All properties in a single request must belong to the same
        namespace. Use GetAccountProperties to view the current properties.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutAccountProperties"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutAccountPropertiesRequest | ActionPutAccountPropertiesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_account_properties_error_mapper,
            request_options=request_options,
        )

    def put_attribute_mapping(
        self,
        profile_id: str,
        *,
        body: ProfilesMappingsRequest | ProfilesMappingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAttributeMappingResponse, PutAttributeMappingErrorBody]:
        """Put an entry in the attribute mapping rules that will be enforced by a given profile. A mapping specifies a
        certificate field and one or more specifiers that have contextual meanings.

        Args:
            profile_id: The unique identifier of the profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/profiles/{profileId}/mappings"
            ),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilesMappingsRequest | ProfilesMappingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutAttributeMappingResponse],
            error_mapper=put_attribute_mapping_error_mapper,
            request_options=request_options,
        )

    def put_notification_settings(
        self,
        *,
        body: PutNotificationsSettingsRequest | PutNotificationsSettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutNotificationSettingsResponse, PutNotificationSettingsErrorBody]:
        """Attaches a list of notification settings to a trust anchor. A notification setting includes information such
        as event name, threshold, status of the notification setting, and the channel to notify. Required permissions:
        rolesanywhere:PutNotificationSettings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/put-notifications-settings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutNotificationsSettingsRequest | PutNotificationsSettingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutNotificationSettingsResponse],
            error_mapper=put_notification_settings_error_mapper,
            request_options=request_options,
        )

    def put_role_permissions_boundary(
        self,
        body: ActionPutRolePermissionsBoundaryRequest | ActionPutRolePermissionsBoundaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRolePermissionsBoundaryErrorBody]:
        """Adds or updates the policy that is specified as the IAM role's permissions boundary. You can use an Amazon
        Web Services managed policy or a customer managed policy to set the boundary for a role. Use the boundary to
        control the maximum permissions that the role can have. Setting a permissions boundary is an advanced feature
        that can affect the permissions for the role. You cannot set the boundary for a service-linked role. Policies
        used as permissions boundaries do not provide permissions. You must also attach a permissions policy to the
        role. To learn how the effective permissions for a role are evaluated, see IAM JSON policy evaluation logic in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutRolePermissionsBoundary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutRolePermissionsBoundaryRequest | ActionPutRolePermissionsBoundaryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_role_permissions_boundary_error_mapper,
            request_options=request_options,
        )

    def put_user_permissions_boundary(
        self,
        body: ActionPutUserPermissionsBoundaryRequest | ActionPutUserPermissionsBoundaryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutUserPermissionsBoundaryErrorBody]:
        """Adds or updates the policy that is specified as the IAM user's permissions boundary. You can use an Amazon
        Web Services managed policy or a customer managed policy to set the boundary for a user. Use the boundary to
        control the maximum permissions that the user can have. Setting a permissions boundary is an advanced feature
        that can affect the permissions for the user. Policies that are used as permissions boundaries do not provide
        permissions. You must also attach a permissions policy to the user. To learn how the effective permissions for a
        user are evaluated, see IAM JSON policy evaluation logic in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutUserPermissionsBoundary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutUserPermissionsBoundaryRequest | ActionPutUserPermissionsBoundaryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_user_permissions_boundary_error_mapper,
            request_options=request_options,
        )

    def remove_client_id_from_open_id_connect_provider(
        self,
        body: (
            ActionRemoveClientIdFromOpenIdConnectProviderRequest
            | ActionRemoveClientIdFromOpenIdConnectProviderRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveClientIdFromOpenIdConnectProviderErrorBody]:
        """Removes the specified client ID (also known as audience) from the list of client IDs registered for the
        specified IAM OpenID Connect (OIDC) provider resource object. This operation is idempotent; it does not fail or
        return an error if you try to remove a client ID that does not exist.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveClientIDFromOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRemoveClientIdFromOpenIdConnectProviderRequest
                        | ActionRemoveClientIdFromOpenIdConnectProviderRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_client_id_from_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    def reset_notification_settings(
        self,
        *,
        body: ResetNotificationsSettingsRequest | ResetNotificationsSettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetNotificationSettingsResponse, ResetNotificationSettingsErrorBody]:
        """Resets the custom notification setting to IAM Roles Anywhere default setting. Required permissions:
        rolesanywhere:ResetNotificationSettings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/reset-notifications-settings"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetNotificationsSettingsRequest | ResetNotificationsSettingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ResetNotificationSettingsResponse],
            error_mapper=reset_notification_settings_error_mapper,
            request_options=request_options,
        )

    def resync_mfa_device(
        self,
        body: ActionResyncMfaDeviceRequest | ActionResyncMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResyncMfaDeviceErrorBody]:
        """Synchronizes the specified MFA device with its IAM resource object on the Amazon Web Services servers. For
        more information about creating and working with virtual MFA devices, see Using a virtual MFA device in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResyncMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionResyncMfaDeviceRequest | ActionResyncMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=resync_mfa_device_error_mapper,
            request_options=request_options,
        )

    def send_delegation_token(
        self,
        body: ActionSendDelegationTokenRequest | ActionSendDelegationTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SendDelegationTokenErrorBody]:
        """Sends the exchange token for an accepted delegation request. The exchange token is sent to the partner via an
        asynchronous notification channel, established by the partner. The delegation request must be in the ACCEPTED
        state when calling this API. After the SendDelegationToken API call is successful, the request transitions to a
        FINALIZED state and cannot be rolled back. However, a user may reject an accepted request before the
        SendDelegationToken API is called. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SendDelegationToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSendDelegationTokenRequest | ActionSendDelegationTokenRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=send_delegation_token_error_mapper,
            request_options=request_options,
        )

    def set_default_policy_version(
        self,
        body: ActionSetDefaultPolicyVersionRequest | ActionSetDefaultPolicyVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetDefaultPolicyVersionErrorBody]:
        """Sets the specified version of the specified policy as the policy's default (operative) version. This
        operation affects all users, groups, and roles that the policy is attached to. To list the users, groups, and
        roles that the policy is attached to, use ListEntitiesForPolicy. For information about managed policies, see
        Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetDefaultPolicyVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSetDefaultPolicyVersionRequest | ActionSetDefaultPolicyVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_default_policy_version_error_mapper,
            request_options=request_options,
        )

    def set_security_token_service_preferences(
        self,
        body: ActionSetSecurityTokenServicePreferencesRequest | ActionSetSecurityTokenServicePreferencesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetSecurityTokenServicePreferencesErrorBody]:
        """Sets the specified version of the global endpoint token as the token version used for the Amazon Web Services
        account. By default, Security Token Service (STS) is available as a global service, and all STS requests go to a
        single endpoint at https://sts.amazonaws.com. Amazon Web Services recommends using Regional STS endpoints to
        reduce latency, build in redundancy, and increase session token availability. For information about Regional
        endpoints for STS, see Security Token Service endpoints and quotas in the Amazon Web Services General Reference.
        If you make an STS call to the global endpoint, the resulting session tokens might be valid in some Regions but
        not others. It depends on the version that is set in this operation. Version 1 tokens are valid only in Amazon
        Web Services Regions that are available by default. These tokens do not work in manually enabled Regions, such
        as Asia Pacific (Hong Kong). Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and
        might affect systems where you temporarily store tokens. For information, see Activating and deactivating STS in
        an Amazon Web Services Region in the IAM User Guide. To view the current session token

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetSecurityTokenServicePreferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionSetSecurityTokenServicePreferencesRequest
                        | ActionSetSecurityTokenServicePreferencesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_security_token_service_preferences_error_mapper,
            request_options=request_options,
        )

    def simulate_custom_policy(
        self,
        body: ActionSimulateCustomPolicyRequest | ActionSimulateCustomPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SimulateCustomPolicyErrorBody]:
        """Simulate how a set of IAM policies and optionally a resource-based policy works with a list of API operations
        and Amazon Web Services resources to determine the policies' effective permissions. The policies are provided as
        strings. The simulation does not perform the API operations; it only checks the authorization to determine if
        the simulated policies allow or deny the operations. You can simulate resources that don't exist in your
        account. If you want to simulate existing policies that are attached to an IAM user, group, or role, use
        SimulatePrincipalPolicy instead. Context keys are variables that are maintained by Amazon Web Services and its
        services and which provide details about the context of an API query request. You can use the Condition element
        of an IAM policy to evaluate context keys. To get the list of context keys that the policies require for correct
        simulation, use GetContextKeysForCustomPolicy. If the output is long, you can use MaxItems and Marker parameters
        to paginate the results. The IAM policy simulator evaluates statements in identity-based policies, service
        control policies (SCPs) including their condition keys and resource scoping, and the inputs that you

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SimulateCustomPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSimulateCustomPolicyRequest | ActionSimulateCustomPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=simulate_custom_policy_error_mapper,
            request_options=request_options,
        )

    def simulate_principal_policy(
        self,
        body: ActionSimulatePrincipalPolicyRequest | ActionSimulatePrincipalPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SimulatePrincipalPolicyErrorBody]:
        """Simulate how a set of IAM policies attached to an IAM entity works with a list of API operations and Amazon
        Web Services resources to determine the policies' effective permissions. The entity can be an IAM user, group,
        or role. If you specify a user, then the simulation also includes all of the policies that are attached to
        groups that the user belongs to. You can simulate resources that don't exist in your account. You can optionally
        include a list of one or more additional policies specified as strings to include in the simulation. If you want
        to simulate only policies specified as strings, use SimulateCustomPolicy instead. You can also optionally
        include one resource-based policy to be evaluated with each of the resources included in the simulation for IAM
        users only. The simulation does not perform the API operations; it only checks the authorization to determine if
        the simulated policies allow or deny the operations. For cross-account simulations, EvalDecisionDetails returns
        the decision for each policy type (identity-based policy, resource-based policy, and permissions boundary). This
        helps you identify which policy type is responsible for an allow or deny decision when polic

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SimulatePrincipalPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSimulatePrincipalPolicyRequest | ActionSimulatePrincipalPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=simulate_principal_policy_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Attaches tags to a resource. Required permissions: rolesanywhere:TagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/TagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequest | TagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes tags from the resource. Required permissions: rolesanywhere:UntagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/UntagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequest | UntagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_assume_role_policy(
        self,
        body: ActionUpdateAssumeRolePolicyRequest | ActionUpdateAssumeRolePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAssumeRolePolicyErrorBody]:
        """Updates the policy that grants an IAM entity permission to assume a role. This is typically referred to as
        the "role trust policy". For more information about roles, see Using roles to delegate permissions and federate
        identities.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAssumeRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateAssumeRolePolicyRequest | ActionUpdateAssumeRolePolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_assume_role_policy_error_mapper,
            request_options=request_options,
        )

    def update_open_id_connect_provider_thumbprint(
        self,
        body: (
            ActionUpdateOpenIdConnectProviderThumbprintRequest | ActionUpdateOpenIdConnectProviderThumbprintRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateOpenIdConnectProviderThumbprintErrorBody]:
        """Replaces the existing list of server certificate thumbprints associated with an OpenID Connect (OIDC)
        provider resource object with a new list of thumbprints. The list that you pass with this operation completely
        replaces the existing list of thumbprints. (The lists are not merged.) Typically, you need to update a
        thumbprint only when the identity provider certificate changes, which occurs rarely. However, if the provider's
        certificate does change, any attempt to assume an IAM role that specifies the OIDC provider as a principal fails
        until the certificate thumbprint is updated. Amazon Web Services secures communication with OIDC identity
        providers (IdPs) using our library of trusted root certificate authorities (CAs) to verify the JSON Web Key Set
        (JWKS) endpoint's TLS certificate. If your OIDC IdP relies on a certificate that is not signed by one of these
        trusted CAs, only then we secure communication using the thumbprints set in the IdP's configuration. Trust for
        the OIDC provider is derived from the provider certificate and is validated by the thumbprint. Therefore, it is
        best to limit access to the UpdateOpenIDConnectProviderThumbprint operation to highly privileged users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateOpenIDConnectProviderThumbprint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionUpdateOpenIdConnectProviderThumbprintRequest
                        | ActionUpdateOpenIdConnectProviderThumbprintRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_open_id_connect_provider_thumbprint_error_mapper,
            request_options=request_options,
        )

    def update_role_description(
        self,
        body: ActionUpdateRoleDescriptionRequest | ActionUpdateRoleDescriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRoleDescriptionErrorBody]:
        """Use UpdateRole instead. Modifies only the description of a role. This operation performs the same function as
        the Description parameter in the UpdateRole operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateRoleDescription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateRoleDescriptionRequest | ActionUpdateRoleDescriptionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_role_description_error_mapper,
            request_options=request_options,
        )

    def upload_ssh_public_key(
        self,
        body: ActionUploadSshPublicKeyRequest | ActionUploadSshPublicKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UploadSshPublicKeyErrorBody]:
        """Uploads an SSH public key and associates it with the specified IAM user. The SSH public key uploaded by this
        operation can be used only for authenticating the associated IAM user to an CodeCommit repository. For more
        information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH
        connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UploadSSHPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUploadSshPublicKeyRequest | ActionUploadSshPublicKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=upload_ssh_public_key_error_mapper,
            request_options=request_options,
        )

    def upload_server_certificate(
        self,
        body: ActionUploadServerCertificateRequest | ActionUploadServerCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UploadServerCertificateErrorBody]:
        """Uploads a server certificate entity for the Amazon Web Services account. The server certificate entity
        includes a public key certificate, a private key, and an optional certificate chain, which should all be
        PEM-encoded. We recommend that you use Certificate Manager to provision, manage, and deploy your server
        certificates. With ACM you can request a certificate, deploy it to Amazon Web Services resources, and let ACM
        handle certificate renewals for you. Certificates provided by ACM are free. For more information about using
        ACM, see the Certificate Manager User Guide. For more information about working with server certificates, see
        Working with server certificates in the IAM User Guide. This topic includes a list of Amazon Web Services
        services that can use the server certificates that you manage with IAM. For information about the number of
        server certificates you can upload, see IAM and STS quotas in the IAM User Guide. Because the body of the public
        key certificate, private key, and the certificate chain can be large, you should use POST rather than GET when
        calling UploadServerCertificate. For information about setting up signatures and authorization through the API,
        see Signi

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UploadServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUploadServerCertificateRequest | ActionUploadServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=upload_server_certificate_error_mapper,
            request_options=request_options,
        )

    def upload_signing_certificate(
        self,
        body: ActionUploadSigningCertificateRequest | ActionUploadSigningCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UploadSigningCertificateErrorBody]:
        """Uploads an X.509 signing certificate and associates it with the specified IAM user. Some Amazon Web Services
        services require you to use certificates to validate requests that are signed with a corresponding private key.
        When you upload the certificate, its default status is Active. For information about when you would use an X.509
        signing certificate, see Managing server certificates in IAM in the IAM User Guide. If the UserName is not
        specified, the IAM user name is determined implicitly based on the Amazon Web Services access key ID used to
        sign the request. This operation works for access keys under the Amazon Web Services account. Consequently, you
        can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web
        Services account has no associated users. Because the body of an X.509 certificate can be large, you should use
        POST rather than GET when calling UploadSigningCertificate. For information about setting up signatures and
        authorization through the API, see Signing Amazon Web Services API requests in the Amazon Web Services General
        Reference. For general information about using the Query API with IAM, see Making query requests in t

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UploadSigningCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUploadSigningCertificateRequest | ActionUploadSigningCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=upload_signing_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def acquire_role(
        self,
        body: ActionAcquireRoleRequest | ActionAcquireRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcquireRoleErrorBody]:
        """Creates an IAM role from the specified role template. The new role takes its configuration—including its
        name, path, trust policy, inline and managed policies, permissions boundary, tags, and maximum session
        duration—from the role template version that you specify. For more information about roles, see IAM roles in the
        IAM User Guide. If the template version defines parameters, use the ReplacementValues parameter to supply the
        values that the service substitutes into the role during creation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcquireRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAcquireRoleRequest | ActionAcquireRoleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=acquire_role_error_mapper,
            request_options=request_options,
        )

    async def add_client_id_to_open_id_connect_provider(
        self,
        body: ActionAddClientIdToOpenIdConnectProviderRequest | ActionAddClientIdToOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddClientIdToOpenIdConnectProviderErrorBody]:
        """Adds a new client ID (also known as audience) to the list of client IDs already registered for the specified
        IAM OpenID Connect (OIDC) provider resource. This operation is idempotent; it does not fail or return an error
        if you add an existing client ID to the provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddClientIDToOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAddClientIdToOpenIdConnectProviderRequest
                        | ActionAddClientIdToOpenIdConnectProviderRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_client_id_to_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    async def assume_role(
        self,
        body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRoleErrorBody]:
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
            error_mapper=assume_role_error_mapper,
            request_options=request_options,
        )

    async def assume_role_with_saml(
        self,
        body: ActionAssumeRoleWithSamlRequest | ActionAssumeRoleWithSamlRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRoleWithSamlErrorBody]:
        """Returns a set of temporary security credentials for users who have been authenticated via a SAML
        authentication response. This operation provides a mechanism for tying an enterprise identity store or directory
        to role-based Amazon Web Services access without user-specific credentials or configuration. For a comparison of
        AssumeRoleWithSAML with the other API operations that produce temporary credentials, see Requesting Temporary
        Security Credentials and Compare STS credentials in the IAM User Guide. The temporary security credentials
        returned by this operation consist of an access key ID, a secret access key, and a security token. Applications
        can use these temporary security credentials to sign calls to Amazon Web Services services. AssumeRoleWithSAML
        will not work on IAM Identity Center managed roles. These roles' names start with AWSReservedSSO_. Session
        Duration By default, the temporary security credentials created by AssumeRoleWithSAML last for one hour.
        However, you can use the optional DurationSeconds parameter to specify the duration of your session. Your role
        session lasts for the duration that you specify, or until the time specified in the SAML authentication
        response's

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=AssumeRoleWithSAML"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAssumeRoleWithSamlRequest | ActionAssumeRoleWithSamlRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=assume_role_with_saml_error_mapper,
            request_options=request_options,
        )

    async def assume_role_with_web_identity(
        self,
        body: ActionAssumeRoleWithWebIdentityRequest | ActionAssumeRoleWithWebIdentityRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRoleWithWebIdentityErrorBody]:
        """Returns a set of temporary security credentials for users who have been authenticated in a mobile or web
        application with a web identity provider. Example providers include the OAuth 2.0 providers Login with Amazon
        and Facebook, or any OpenID Connect-compatible identity provider such as Google or Amazon Cognito federated
        identities. For mobile applications, we recommend that you use Amazon Cognito. You can use Amazon Cognito with
        the Amazon Web Services SDK for iOS Developer Guide and the Amazon Web Services SDK for Android Developer Guide
        to uniquely identify a user. You can also supply the user with a consistent identity throughout the lifetime of
        an application. To learn more about Amazon Cognito, see Amazon Cognito identity pools in Amazon Cognito
        Developer Guide. Calling AssumeRoleWithWebIdentity does not require the use of Amazon Web Services security
        credentials. Therefore, you can distribute an application (for example, on mobile devices) that requests
        temporary security credentials without including long-term Amazon Web Services credentials in the application.
        You also don't need to deploy server-based proxy services that use long-term Amazon Web Services credentials.
        Inst

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=AssumeRoleWithWebIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssumeRoleWithWebIdentityRequest | ActionAssumeRoleWithWebIdentityRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=assume_role_with_web_identity_error_mapper,
            request_options=request_options,
        )

    async def assume_root(
        self,
        body: ActionAssumeRootRequest | ActionAssumeRootRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssumeRootErrorBody]:
        """Returns a set of short term credentials you can use to perform privileged tasks on a member account in your
        organization. You must use credentials from an Organizations management account or a delegated administrator
        account for IAM to call AssumeRoot. You cannot use root user credentials to make this call. Before you can
        launch a privileged session, you must have centralized root access in your organization. For steps to enable
        this feature, see Centralize root access for member accounts in the IAM User Guide. The STS global endpoint is
        not supported for AssumeRoot. You must send this request to a Regional STS endpoint. For more information, see
        Endpoints. You can track AssumeRoot in CloudTrail logs to determine what actions were performed in a session.
        For more information, see Track privileged tasks in CloudTrail in the IAM User Guide. When granting access to
        privileged tasks you should only grant the necessary permissions required to perform that task. For more
        information, see Security best practices in IAM. In addition, you can use service control policies (SCPs) to
        manage and limit permissions in your organization. See General examples in the Organizations User Guide for mor

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=AssumeRoot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAssumeRootRequest | ActionAssumeRootRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=assume_root_error_mapper,
            request_options=request_options,
        )

    async def change_password(
        self,
        body: ActionChangePasswordRequest | ActionChangePasswordRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ChangePasswordErrorBody]:
        """Changes the password of the IAM user who is calling this operation. This operation can be performed using the
        CLI, the Amazon Web Services API, or the My Security Credentials page in the Amazon Web Services Management
        Console. The Amazon Web Services account root user password is not affected by this operation. Use
        UpdateLoginProfile to use the CLI, the Amazon Web Services API, or the Users page in the IAM console to change
        the password for any IAM user. For more information about modifying passwords, see Managing passwords in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ChangePassword"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionChangePasswordRequest | ActionChangePasswordRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=change_password_error_mapper,
            request_options=request_options,
        )

    async def create_account_alias(
        self,
        body: ActionCreateAccountAliasRequest | ActionCreateAccountAliasRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAccountAliasErrorBody]:
        """Creates an alias for your Amazon Web Services account. For information about using an Amazon Web Services
        account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web
        Services Sign-In User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateAccountAlias"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateAccountAliasRequest | ActionCreateAccountAliasRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_account_alias_error_mapper,
            request_options=request_options,
        )

    async def create_profile(
        self,
        *,
        body: ProfilesRequest | ProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDetailResponse, CreateProfileErrorBody]:
        """Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to
        intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilesRequest | ProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileDetailResponse],
            error_mapper=create_profile_error_mapper,
            request_options=request_options,
        )

    async def create_service_linked_role(
        self,
        body: ActionCreateServiceLinkedRoleRequest | ActionCreateServiceLinkedRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServiceLinkedRoleErrorBody]:
        """Creates an IAM role that is linked to a specific Amazon Web Services service. The service controls the
        attached policies and when the role can be deleted. This helps ensure that the service is not broken by an
        unexpectedly changed or deleted role, which could put your Amazon Web Services resources into an unknown state.
        Allowing the service to control the role helps improve service stability and proper cleanup when a service and
        its role are no longer needed. For more information, see Using service-linked roles in the IAM User Guide. To
        attach a policy to this service-linked role, you must make the request using the Amazon Web Services service
        that depends on this role.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateServiceLinkedRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateServiceLinkedRoleRequest | ActionCreateServiceLinkedRoleRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_service_linked_role_error_mapper,
            request_options=request_options,
        )

    async def create_trust_anchor(
        self,
        *,
        body: TrustanchorsRequest | TrustanchorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustAnchorDetailResponse, CreateTrustAnchorErrorBody]:
        """Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You
        can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA
        certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued
        by the CA in exchange for temporary Amazon Web Services credentials. Required permissions:
        rolesanywhere:CreateTrustAnchor.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/trustanchors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrustanchorsRequest | TrustanchorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TrustAnchorDetailResponse],
            error_mapper=create_trust_anchor_error_mapper,
            request_options=request_options,
        )

    async def deactivate_mfa_device(
        self,
        body: ActionDeactivateMfaDeviceRequest | ActionDeactivateMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateMfaDeviceErrorBody]:
        """Deactivates the specified MFA device and removes it from association with the user name for which it was
        originally enabled. For more information about creating and working with virtual MFA devices, see Enabling a
        virtual multi-factor authentication (MFA) device in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeactivateMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeactivateMfaDeviceRequest | ActionDeactivateMfaDeviceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deactivate_mfa_device_error_mapper,
            request_options=request_options,
        )

    async def decode_authorization_message(
        self,
        body: ActionDecodeAuthorizationMessageRequest | ActionDecodeAuthorizationMessageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecodeAuthorizationMessageErrorBody]:
        """Decodes additional information about the authorization status of a request from an encoded message returned
        in response to an Amazon Web Services request. For example, if a user is not authorized to perform an operation
        that he or she has requested, the request returns a Client.UnauthorizedOperation response (an HTTP 403
        response). Some Amazon Web Services operations additionally return an encoded message that can provide details
        about this authorization failure. Only certain Amazon Web Services operations return an encoded authorization
        message. The documentation for an individual operation indicates whether that operation returns an encoded
        message in addition to returning an HTTP code. The message is encoded because the details of the authorization
        status can contain privileged information that the user who requested the operation should not see. To decode an
        authorization status message, a user must be granted permissions through an IAM policy to request the
        DecodeAuthorizationMessage (sts:DecodeAuthorizationMessage) action. The decoded message includes the following
        type of information: Whether the request was denied due to an explicit deny or due to the absence of an explicit

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=DecodeAuthorizationMessage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDecodeAuthorizationMessageRequest | ActionDecodeAuthorizationMessageRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=decode_authorization_message_error_mapper,
            request_options=request_options,
        )

    async def delete_account_alias(
        self,
        body: ActionDeleteAccountAliasRequest | ActionDeleteAccountAliasRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccountAliasErrorBody]:
        """Deletes the specified Amazon Web Services account alias. For information about using an Amazon Web Services
        account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web
        Services Sign-In User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAccountAlias"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteAccountAliasRequest | ActionDeleteAccountAliasRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_account_alias_error_mapper,
            request_options=request_options,
        )

    async def delete_attribute_mapping(
        self,
        profile_id: str,
        certificate_field: str,
        *,
        specifiers: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAttributeMappingResponse, DeleteAttributeMappingErrorBody]:
        """Delete an entry from the attribute mapping rules enforced by a given profile.

        Args:
            profile_id: The unique identifier of the profile.
            certificate_field: Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates.
            specifiers: A list of specifiers of a certificate field; for example, CN, OU, UID from a Subject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/profiles/{profileId}/mappings"
            ),
            path_params=[param[str]("profileId", profile_id)],
            query_params=[
                param[str]("certificateField", certificate_field),
                param[list[str] | None]("specifiers", specifiers),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAttributeMappingResponse],
            error_mapper=delete_attribute_mapping_error_mapper,
            request_options=request_options,
        )

    async def delete_role_permissions_boundary(
        self,
        body: ActionDeleteRolePermissionsBoundaryRequest | ActionDeleteRolePermissionsBoundaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRolePermissionsBoundaryErrorBody]:
        """Deletes the permissions boundary for the specified IAM role. You cannot set the boundary for a service-linked
        role. Deleting the permissions boundary for a role might increase its permissions. For example, it might allow
        anyone who assumes the role to perform all the actions granted in its permissions policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRolePermissionsBoundary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteRolePermissionsBoundaryRequest | ActionDeleteRolePermissionsBoundaryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_role_permissions_boundary_error_mapper,
            request_options=request_options,
        )

    async def delete_service_linked_role(
        self,
        body: ActionDeleteServiceLinkedRoleRequest | ActionDeleteServiceLinkedRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServiceLinkedRoleErrorBody]:
        """Submits a service-linked role deletion request and returns a DeletionTaskId, which you can use to check the
        status of the deletion. Before you call this operation, confirm that the role has no active sessions and that
        any resources used by the role in the linked service are deleted. If you call this operation more than once for
        the same service-linked role and an earlier deletion task is not complete, then the DeletionTaskId of the
        earlier request is returned. If you submit a deletion request for a service-linked role whose linked service is
        still accessing a resource, then the deletion task fails. If it fails, the GetServiceLinkedRoleDeletionStatus
        operation returns the reason for the failure, usually including the resources that must be deleted. To delete
        the service-linked role, you must first remove those resources from the linked service and then submit the
        deletion request again. Resources are specific to the service that is linked to the role. For more information
        about removing resources from a service, see the Amazon Web Services documentation for your service. For more
        information about service-linked roles, see Roles terms and concepts: Amazon Web Services service-linked

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteServiceLinkedRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteServiceLinkedRoleRequest | ActionDeleteServiceLinkedRoleRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_service_linked_role_error_mapper,
            request_options=request_options,
        )

    async def delete_user_permissions_boundary(
        self,
        body: ActionDeleteUserPermissionsBoundaryRequest | ActionDeleteUserPermissionsBoundaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPermissionsBoundaryErrorBody]:
        """Deletes the permissions boundary for the specified IAM user. Deleting the permissions boundary for a user
        might increase its permissions by allowing the user to perform all the actions granted in its permissions
        policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUserPermissionsBoundary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteUserPermissionsBoundaryRequest | ActionDeleteUserPermissionsBoundaryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_permissions_boundary_error_mapper,
            request_options=request_options,
        )

    async def disable_organizations_root_credentials_management(
        self,
        body: (
            ActionDisableOrganizationsRootCredentialsManagementRequest
            | ActionDisableOrganizationsRootCredentialsManagementRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableOrganizationsRootCredentialsManagementErrorBody]:
        """Disables the management of privileged root user credentials across member accounts in your organization. When
        you disable this feature, the management account and the delegated administrator for IAM can no longer manage
        root user credentials for member accounts in your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableOrganizationsRootCredentialsManagement"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableOrganizationsRootCredentialsManagementRequest
                        | ActionDisableOrganizationsRootCredentialsManagementRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_organizations_root_credentials_management_error_mapper,
            request_options=request_options,
        )

    async def disable_organizations_root_sessions(
        self,
        body: ActionDisableOrganizationsRootSessionsRequest | ActionDisableOrganizationsRootSessionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableOrganizationsRootSessionsErrorBody]:
        """Disables root user sessions for privileged tasks across member accounts in your organization. When you
        disable this feature, the management account and the delegated administrator for IAM can no longer perform
        privileged tasks on member accounts in your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableOrganizationsRootSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDisableOrganizationsRootSessionsRequest | ActionDisableOrganizationsRootSessionsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_organizations_root_sessions_error_mapper,
            request_options=request_options,
        )

    async def disable_outbound_web_identity_federation(
        self,
        body: ActionDisableOutboundWebIdentityFederationRequest | ActionDisableOutboundWebIdentityFederationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableOutboundWebIdentityFederationErrorBody]:
        """Disables the outbound identity federation feature for your Amazon Web Services account. When disabled, IAM
        principals in the account cannot use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for
        authentication with external services. This operation does not affect tokens that were issued before the feature
        was disabled.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableOutboundWebIdentityFederation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableOutboundWebIdentityFederationRequest
                        | ActionDisableOutboundWebIdentityFederationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_outbound_web_identity_federation_error_mapper,
            request_options=request_options,
        )

    async def enable_organizations_root_credentials_management(
        self,
        body: (
            ActionEnableOrganizationsRootCredentialsManagementRequest
            | ActionEnableOrganizationsRootCredentialsManagementRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableOrganizationsRootCredentialsManagementErrorBody]:
        """Enables the management of privileged root user credentials across member accounts in your organization. When
        you enable root credentials management for centralized root access, the management account and the delegated
        administrator for IAM can manage root user credentials for member accounts in your organization. Before you
        enable centralized root access, you must have an account configured with the following settings: You must manage
        your Amazon Web Services accounts in Organizations. Enable trusted access for Identity and Access Management in
        Organizations. For details, see IAM and Organizations in the Organizations User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableOrganizationsRootCredentialsManagement"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableOrganizationsRootCredentialsManagementRequest
                        | ActionEnableOrganizationsRootCredentialsManagementRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_organizations_root_credentials_management_error_mapper,
            request_options=request_options,
        )

    async def enable_organizations_root_sessions(
        self,
        body: ActionEnableOrganizationsRootSessionsRequest | ActionEnableOrganizationsRootSessionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableOrganizationsRootSessionsErrorBody]:
        """Allows the management account or delegated administrator to perform privileged tasks on member accounts in
        your organization. For more information, see Centrally manage root access for member accounts in the Identity
        and Access Management User Guide. Before you enable this feature, you must have an account configured with the
        following settings: You must manage your Amazon Web Services accounts in Organizations. Enable trusted access
        for Identity and Access Management in Organizations. For details, see IAM and Organizations in the Organizations
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableOrganizationsRootSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableOrganizationsRootSessionsRequest | ActionEnableOrganizationsRootSessionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_organizations_root_sessions_error_mapper,
            request_options=request_options,
        )

    async def enable_outbound_web_identity_federation(
        self,
        body: ActionEnableOutboundWebIdentityFederationRequest | ActionEnableOutboundWebIdentityFederationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableOutboundWebIdentityFederationErrorBody]:
        """Enables the outbound identity federation feature for your Amazon Web Services account. When enabled, IAM
        principals in your account can use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for secure
        authentication with external services. This operation also generates a unique issuer URL for your Amazon Web
        Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableOutboundWebIdentityFederation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableOutboundWebIdentityFederationRequest
                        | ActionEnableOutboundWebIdentityFederationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_outbound_web_identity_federation_error_mapper,
            request_options=request_options,
        )

    async def generate_credential_report(
        self,
        body: ActionGenerateCredentialReportRequest | ActionGenerateCredentialReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateCredentialReportErrorBody]:
        """Generates a credential report for the Amazon Web Services account. For more information about the credential
        report, see Getting credential reports in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GenerateCredentialReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGenerateCredentialReportRequest | ActionGenerateCredentialReportRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_credential_report_error_mapper,
            request_options=request_options,
        )

    async def generate_organizations_access_report(
        self,
        body: ActionGenerateOrganizationsAccessReportRequest | ActionGenerateOrganizationsAccessReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateOrganizationsAccessReportErrorBody]:
        """Generates a report for service last accessed data for Organizations. You can generate a report for any
        entities (organization root, organizational unit, or account) or policies in your organization. To call this
        operation, you must be signed in using your Organizations management account credentials. You can use your
        long-term IAM user or root user credentials, or temporary credentials from assuming an IAM role. SCPs must be
        enabled for your organization root. You must have the required IAM and Organizations permissions. For more
        information, see Refining permissions using service last accessed data in the IAM User Guide. You can generate a
        service last accessed data report for entities by specifying only the entity's path. This data includes a list
        of services that are allowed by any service control policies (SCPs) that apply to the entity. You can generate a
        service last accessed data report for a policy by specifying an entity's path and an optional Organizations
        policy ID. This data includes a list of services that are allowed by the specified SCP. For each service in both
        report types, the data includes the most recent account activity that the policy allows to account princip

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GenerateOrganizationsAccessReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionGenerateOrganizationsAccessReportRequest | ActionGenerateOrganizationsAccessReportRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_organizations_access_report_error_mapper,
            request_options=request_options,
        )

    async def get_access_key_info(
        self,
        body: ActionGetAccessKeyInfoRequest | ActionGetAccessKeyInfoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the account identifier for the specified access key ID. Access keys consist of two parts: an access
        key ID (for example, AKIAIOSFODNN7EXAMPLE) and a secret access key (for example,
        wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY). For more information about access keys, see Managing Access Keys for
        IAM Users in the IAM User Guide. When you pass an access key ID to this operation, it returns the ID of the
        Amazon Web Services account to which the keys belong. Access key IDs beginning with AKIA are long-term
        credentials for an IAM user or the Amazon Web Services account root user. Access key IDs beginning with ASIA are
        temporary credentials that are created using STS operations. If the account in the response belongs to you, you
        can sign in as the root user and review your root user access keys. Then, you can pull a credentials report to
        learn which IAM user owns the keys. To learn who requested the temporary credentials for an ASIA access key,
        view the STS events in your CloudTrail logs in the IAM User Guide. This operation does not indicate the state of
        the access key. The key might be active, inactive, or deleted. Active keys might not have permissions to perform
        an operation. Pro

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetAccessKeyInfo"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetAccessKeyInfoRequest | ActionGetAccessKeyInfoRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_access_key_last_used(
        self,
        body: ActionGetAccessKeyLastUsedRequest | ActionGetAccessKeyLastUsedRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves information about when the specified access key was last used. The information includes the date
        and time of last use, along with the Amazon Web Services service and Region that were specified in the last
        request made with that key.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccessKeyLastUsed"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAccessKeyLastUsedRequest | ActionGetAccessKeyLastUsedRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_account_authorization_details(
        self,
        body: ActionGetAccountAuthorizationDetailsRequest | ActionGetAccountAuthorizationDetailsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountAuthorizationDetailsErrorBody]:
        """Retrieves information about all IAM users, groups, roles, and policies in your Amazon Web Services account,
        including their relationships to one another. Use this operation to obtain a snapshot of the configuration of
        IAM permissions (users, groups, roles, and policies) in your account. Policies returned by this operation are
        URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON
        text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in
        the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding
        automatically. You can optionally filter the results using the Filter parameter. You can paginate the results
        using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccountAuthorizationDetails"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAccountAuthorizationDetailsRequest | ActionGetAccountAuthorizationDetailsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_authorization_details_error_mapper,
            request_options=request_options,
        )

    async def get_account_properties(
        self,
        body: ActionGetAccountPropertiesRequest | ActionGetAccountPropertiesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountPropertiesErrorBody]:
        """Retrieves the account-level properties for the caller's Amazon Web Services account. Account properties are
        configuration settings that control account-wide IAM features such as Role Manager. The service returns
        properties as key-value pairs in Namespace/PropertyName format. Each namespace groups related configuration
        settings. Use PutAccountProperties to modify these properties.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccountProperties"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAccountPropertiesRequest | ActionGetAccountPropertiesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_properties_error_mapper,
            request_options=request_options,
        )

    async def get_account_summary(
        self,
        body: ActionGetAccountSummaryRequest | ActionGetAccountSummaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountSummaryErrorBody]:
        """Retrieves information about IAM entity usage and IAM quotas in the Amazon Web Services account. For
        information about IAM quotas, see IAM and STS quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccountSummary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetAccountSummaryRequest | ActionGetAccountSummaryRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_summary_error_mapper,
            request_options=request_options,
        )

    async def get_caller_identity(
        self,
        body: ActionGetCallerIdentityRequest | ActionGetCallerIdentityRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns details about the IAM user or role whose credentials are used to call the operation. No permissions
        are required to perform this operation. If an administrator attaches a policy to your identity that explicitly
        denies access to the sts:GetCallerIdentity action, you can still perform this operation. Permissions are not
        required because the same information is returned when access is denied. To view an example response, see I Am
        Not Authorized to Perform: iam:DeleteVirtualMFADevice in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetCallerIdentity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetCallerIdentityRequest | ActionGetCallerIdentityRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_context_keys_for_custom_policy(
        self,
        body: ActionGetContextKeysForCustomPolicyRequest | ActionGetContextKeysForCustomPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContextKeysForCustomPolicyErrorBody]:
        """Gets a list of all of the context keys referenced in the input policies. The policies are supplied as a list
        of one or more strings. To get the context keys from policies associated with an IAM user, group, or role, use
        GetContextKeysForPrincipalPolicy. Context keys are variables maintained by Amazon Web Services and its services
        that provide details about the context of an API query request. Context keys can be evaluated by testing against
        a value specified in an IAM policy. Use GetContextKeysForCustomPolicy to understand what key names and values
        you must supply when you call SimulateCustomPolicy. Note that all parameters are shown in unencoded form here
        for clarity but must be URL encoded to be included as a part of a real HTML request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetContextKeysForCustomPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetContextKeysForCustomPolicyRequest | ActionGetContextKeysForCustomPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_context_keys_for_custom_policy_error_mapper,
            request_options=request_options,
        )

    async def get_context_keys_for_principal_policy(
        self,
        body: ActionGetContextKeysForPrincipalPolicyRequest | ActionGetContextKeysForPrincipalPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContextKeysForPrincipalPolicyErrorBody]:
        """Gets a list of all of the context keys referenced in all the IAM policies that are attached to the specified
        IAM entity. The entity can be an IAM user, group, or role. If you specify a user, then the request also includes
        all of the policies attached to groups that the user is a member of. You can optionally include a list of one or
        more additional policies, specified as strings. If you want to include only a list of policies by string, use
        GetContextKeysForCustomPolicy instead. Note: This operation discloses information about the permissions granted
        to other users. If you do not want users to see other user's permissions, then consider allowing them to use
        GetContextKeysForCustomPolicy instead. Context keys are variables maintained by Amazon Web Services and its
        services that provide details about the context of an API query request. Context keys can be evaluated by
        testing against a value in an IAM policy. Use GetContextKeysForPrincipalPolicy to understand what key names and
        values you must supply when you call SimulatePrincipalPolicy. This operation doesn't return context keys
        referenced by service control policies (SCPs). Only context keys referenced by the identity-based polic

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetContextKeysForPrincipalPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionGetContextKeysForPrincipalPolicyRequest | ActionGetContextKeysForPrincipalPolicyRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_context_keys_for_principal_policy_error_mapper,
            request_options=request_options,
        )

    async def get_credential_report(
        self,
        body: ActionGetCredentialReportRequest | ActionGetCredentialReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCredentialReportErrorBody]:
        """Retrieves a credential report for the Amazon Web Services account. For more information about the credential
        report, see Getting credential reports in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetCredentialReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetCredentialReportRequest | ActionGetCredentialReportRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_credential_report_error_mapper,
            request_options=request_options,
        )

    async def get_delegated_access_token(
        self,
        body: ActionGetDelegatedAccessTokenRequest | ActionGetDelegatedAccessTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDelegatedAccessTokenErrorBody]:
        """Exchanges a trade-in token for temporary Amazon Web Services credentials with the permissions associated with
        the assumed principal. This operation allows you to obtain credentials for a specific principal based on a
        trade-in token, enabling delegation of access to Amazon Web Services resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetDelegatedAccessToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetDelegatedAccessTokenRequest | ActionGetDelegatedAccessTokenRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_delegated_access_token_error_mapper,
            request_options=request_options,
        )

    async def get_federation_token(
        self,
        body: ActionGetFederationTokenRequest | ActionGetFederationTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetFederationTokenErrorBody]:
        """Returns a set of temporary security credentials (consisting of an access key ID, a secret access key, and a
        security token) for a user. A typical use is in a proxy application that gets temporary security credentials on
        behalf of distributed applications inside a corporate network. You must call the GetFederationToken operation
        using the long-term security credentials of an IAM user. As a result, this call is appropriate in contexts where
        those credentials can be safeguarded, usually in a server-based application. For a comparison of
        GetFederationToken with the other API operations that produce temporary credentials, see Requesting Temporary
        Security Credentials and Compare STS credentials in the IAM User Guide. Although it is possible to call
        GetFederationToken using the security credentials of an Amazon Web Services account root user rather than an IAM
        user that you create for the purpose of a proxy application, we do not recommend it. For more information, see
        Safeguard your root user credentials and don't use them for everyday tasks in the IAM User Guide. You can create
        a mobile-based or browser-based app that can authenticate users using a web identity provider like Login with

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetFederationToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetFederationTokenRequest | ActionGetFederationTokenRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_federation_token_error_mapper,
            request_options=request_options,
        )

    async def get_human_readable_summary(
        self,
        body: ActionGetHumanReadableSummaryRequest | ActionGetHumanReadableSummaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetHumanReadableSummaryErrorBody]:
        """Retrieves a human readable summary for a given entity. At this time, the only supported entity type is
        delegation-request This method uses a Large Language Model (LLM) to generate the summary. If a delegation
        request has no owner or owner account, GetHumanReadableSummary for that delegation request can be called by any
        account. If the owner account is assigned but there is no owner id, only identities within that owner account
        can call GetHumanReadableSummary for the delegation request to retrieve a summary of that request. Once the
        delegation request is fully owned, the owner of the request gets a default permission to get that delegation
        request. For more details, read default permissions granted to delegation requests. These rules are identical to
        GetDelegationRequest API behavior, such that a party who has permissions to call GetDelegationRequest for a
        given delegation request will always be able to retrieve the human readable summary for that request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetHumanReadableSummary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetHumanReadableSummaryRequest | ActionGetHumanReadableSummaryRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_human_readable_summary_error_mapper,
            request_options=request_options,
        )

    async def get_organizations_access_report(
        self,
        body: ActionGetOrganizationsAccessReportRequest | ActionGetOrganizationsAccessReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOrganizationsAccessReportErrorBody]:
        """Retrieves the service last accessed data report for Organizations that was previously generated using the
        GenerateOrganizationsAccessReport operation. This operation retrieves the status of your report job and the
        report contents. Depending on the parameters that you passed when you generated the report, the data returned
        could include different information. For details, see GenerateOrganizationsAccessReport. To call this operation,
        you must be signed in to the management account in your organization. SCPs must be enabled for your organization
        root. You must have permissions to perform this operation. For more information, see Refining permissions using
        service last accessed data in the IAM User Guide. For each service that principals in an account (root user, IAM
        users, or IAM roles) could access using SCPs, the operation returns details about the most recent access
        attempt. If there was no attempt, the service is listed without details about the most recent attempt to access
        the service. If the operation fails, it returns the reason that it failed. By default, the list is sorted by
        service namespace.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetOrganizationsAccessReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetOrganizationsAccessReportRequest | ActionGetOrganizationsAccessReportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_organizations_access_report_error_mapper,
            request_options=request_options,
        )

    async def get_outbound_web_identity_federation_info(
        self,
        body: ActionGetOutboundWebIdentityFederationInfoRequest | ActionGetOutboundWebIdentityFederationInfoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOutboundWebIdentityFederationInfoErrorBody]:
        """Retrieves the configuration information for the outbound identity federation feature in your Amazon Web
        Services account. The response includes the unique issuer URL for your Amazon Web Services account and the
        current enabled/disabled status of the feature. Use this operation to obtain the issuer URL that you need to
        configure trust relationships with external services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetOutboundWebIdentityFederationInfo"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetOutboundWebIdentityFederationInfoRequest
                        | ActionGetOutboundWebIdentityFederationInfoRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_outbound_web_identity_federation_info_error_mapper,
            request_options=request_options,
        )

    async def get_role_template_version(
        self,
        body: ActionGetRoleTemplateVersionRequest | ActionGetRoleTemplateVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRoleTemplateVersionErrorBody]:
        """Retrieves information about a version of the specified role template. Role templates define a reusable
        configuration—including role name and path patterns, trust policy, inline and managed policies, permissions
        boundary, tags, and maximum session duration—that you use to create IAM roles with AcquireRole. If you do not
        specify a minor version, the service returns the template's default minor version.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetRoleTemplateVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetRoleTemplateVersionRequest | ActionGetRoleTemplateVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_role_template_version_error_mapper,
            request_options=request_options,
        )

    async def get_service_linked_role_deletion_status(
        self,
        body: ActionGetServiceLinkedRoleDeletionStatusRequest | ActionGetServiceLinkedRoleDeletionStatusRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServiceLinkedRoleDeletionStatusErrorBody]:
        """Retrieves the status of your service-linked role deletion. After you use DeleteServiceLinkedRole to submit a
        service-linked role for deletion, you can use the DeletionTaskId parameter in GetServiceLinkedRoleDeletionStatus
        to check the status of the deletion. If the deletion fails, this operation returns the reason that it failed, if
        that information is returned by the service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetServiceLinkedRoleDeletionStatus"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetServiceLinkedRoleDeletionStatusRequest
                        | ActionGetServiceLinkedRoleDeletionStatusRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_service_linked_role_deletion_status_error_mapper,
            request_options=request_options,
        )

    async def get_session_token(
        self,
        body: ActionGetSessionTokenRequest | ActionGetSessionTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSessionTokenErrorBody]:
        """Returns a set of temporary credentials for an Amazon Web Services account or IAM user. The credentials
        consist of an access key ID, a secret access key, and a security token. Typically, you use GetSessionToken if
        you want to use MFA to protect programmatic calls to specific Amazon Web Services API operations like Amazon EC2
        StopInstances. MFA-enabled IAM users must call GetSessionToken and submit an MFA code that is associated with
        their MFA device. Using the temporary security credentials that the call returns, IAM users can then make
        programmatic calls to API operations that require MFA authentication. An incorrect MFA code causes the API to
        return an access denied error. For a comparison of GetSessionToken with the other API operations that produce
        temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User
        Guide. No permissions are required for users to perform this operation. The purpose of the sts:GetSessionToken
        operation is to authenticate the user using MFA. You cannot use policies to control authentication operations.
        For more information, see Permissions for GetSessionToken in the IAM User Guide. Session Duration The G

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetSessionToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetSessionTokenRequest | ActionGetSessionTokenRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_session_token_error_mapper,
            request_options=request_options,
        )

    async def get_subject(
        self, subject_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SubjectDetailResponse, GetSubjectErrorBody]:
        """Gets a subject, which associates a certificate identity with authentication attempts. The subject stores
        auditing information such as the status of the last authentication attempt, the certificate data used in the
        attempt, and the last time the associated identity attempted authentication. Required permissions:
        rolesanywhere:GetSubject.

        Args:
            subject_id: The unique identifier of the subject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/subject/{subjectId}"),
            path_params=[param[str]("subjectId", subject_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SubjectDetailResponse],
            error_mapper=get_subject_error_mapper,
            request_options=request_options,
        )

    async def get_web_identity_token(
        self,
        body: ActionGetWebIdentityTokenRequest | ActionGetWebIdentityTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetWebIdentityTokenErrorBody]:
        """Returns a signed JSON Web Token (JWT) that represents the calling Amazon Web Services identity. The returned
        JWT can be used to authenticate with external services that support OIDC discovery. The token is signed by
        Amazon Web Services STS and can be publicly verified using the verification keys published at the issuer's JWKS
        endpoint. The GetWebIdentityToken API is not available on the STS Global endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/?Action=GetWebIdentityToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetWebIdentityTokenRequest | ActionGetWebIdentityTokenRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_web_identity_token_error_mapper,
            request_options=request_options,
        )

    async def import_crl2(
        self,
        *,
        body: CrlsRequest | CrlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CrlDetailResponse, ImportCrl2ErrorBody]:
        """Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles
        Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CrlsRequest | CrlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CrlDetailResponse],
            error_mapper=import_crl2_error_mapper,
            request_options=request_options,
        )

    async def list_account_aliases(
        self,
        body: ActionListAccountAliasesRequest | ActionListAccountAliasesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAliasesErrorBody]:
        """Lists the account alias associated with the Amazon Web Services account (Note: you can have only one). For
        information about using an Amazon Web Services account alias, see Creating, deleting, and listing an Amazon Web
        Services account alias in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAccountAliases"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListAccountAliasesRequest | ActionListAccountAliasesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_account_aliases_error_mapper,
            request_options=request_options,
        )

    async def list_attached_group_policies(
        self,
        body: ActionListAttachedGroupPoliciesRequest | ActionListAttachedGroupPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAttachedGroupPoliciesErrorBody]:
        """Lists all managed policies that are attached to the specified IAM group. An IAM group can also have inline
        policies embedded with it. To list the inline policies for a group, use ListGroupPolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified group (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAttachedGroupPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListAttachedGroupPoliciesRequest | ActionListAttachedGroupPoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_attached_group_policies_error_mapper,
            request_options=request_options,
        )

    async def list_attached_role_policies(
        self,
        body: ActionListAttachedRolePoliciesRequest | ActionListAttachedRolePoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAttachedRolePoliciesErrorBody]:
        """Lists all managed policies that are attached to the specified IAM role. An IAM role can also have inline
        policies embedded with it. To list the inline policies for a role, use ListRolePolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified role (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAttachedRolePolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListAttachedRolePoliciesRequest | ActionListAttachedRolePoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_attached_role_policies_error_mapper,
            request_options=request_options,
        )

    async def list_attached_user_policies(
        self,
        body: ActionListAttachedUserPoliciesRequest | ActionListAttachedUserPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAttachedUserPoliciesErrorBody]:
        """Lists all managed policies that are attached to the specified IAM user. An IAM user can also have inline
        policies embedded with it. To list the inline policies for a user, use ListUserPolicies. For information about
        policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the
        MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those
        matching the specified path prefix. If there are no policies attached to the specified group (or none that match
        the specified path prefix), the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAttachedUserPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListAttachedUserPoliciesRequest | ActionListAttachedUserPoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_attached_user_policies_error_mapper,
            request_options=request_options,
        )

    async def list_crls2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCrlsResponse, ListCrls2ErrorBody]:
        """Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.
        Required permissions: rolesanywhere:ListCrls.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crls"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCrlsResponse],
            error_mapper=list_crls2_error_mapper,
            request_options=request_options,
        )

    async def list_entities_for_policy(
        self,
        body: ActionListEntitiesForPolicyRequest | ActionListEntitiesForPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEntitiesForPolicyErrorBody]:
        """Lists all IAM users, groups, and roles that the specified managed policy is attached to. You can use the
        optional EntityFilter parameter to limit the results to a particular type of entity (users, groups, or roles).
        For example, to list only the roles that are attached to the specified policy, set EntityFilter to Role. You can
        paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListEntitiesForPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListEntitiesForPolicyRequest | ActionListEntitiesForPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_entities_for_policy_error_mapper,
            request_options=request_options,
        )

    async def list_instance_profile_tags(
        self,
        body: ActionListInstanceProfileTagsRequest | ActionListInstanceProfileTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceProfileTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM instance profile. The returned list of tags is sorted
        by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListInstanceProfileTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListInstanceProfileTagsRequest | ActionListInstanceProfileTagsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instance_profile_tags_error_mapper,
            request_options=request_options,
        )

    async def list_mfa_device_tags(
        self,
        body: ActionListMfaDeviceTagsRequest | ActionListMfaDeviceTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMfaDeviceTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM virtual multi-factor authentication (MFA) device. The
        returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListMFADeviceTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListMfaDeviceTagsRequest | ActionListMfaDeviceTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_mfa_device_tags_error_mapper,
            request_options=request_options,
        )

    async def list_open_id_connect_provider_tags(
        self,
        body: ActionListOpenIdConnectProviderTagsRequest | ActionListOpenIdConnectProviderTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOpenIdConnectProviderTagsErrorBody]:
        """Lists the tags that are attached to the specified OpenID Connect (OIDC)-compatible identity provider. The
        returned list of tags is sorted by tag key. For more information, see About web identity federation. For more
        information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListOpenIDConnectProviderTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListOpenIdConnectProviderTagsRequest | ActionListOpenIdConnectProviderTagsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_open_id_connect_provider_tags_error_mapper,
            request_options=request_options,
        )

    async def list_organizations_features(
        self,
        body: ActionListOrganizationsFeaturesRequest | ActionListOrganizationsFeaturesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOrganizationsFeaturesErrorBody]:
        """Lists the centralized root access features enabled for your organization. For more information, see Centrally
        manage root access for member accounts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListOrganizationsFeatures"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListOrganizationsFeaturesRequest | ActionListOrganizationsFeaturesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_organizations_features_error_mapper,
            request_options=request_options,
        )

    async def list_policies_granting_service_access(
        self,
        body: ActionListPoliciesGrantingServiceAccessRequest | ActionListPoliciesGrantingServiceAccessRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPoliciesGrantingServiceAccessErrorBody]:
        """Retrieves a list of policies that the IAM identity (user, group, or role) can use to access each specified
        service. This operation does not use other policy types when determining whether a resource could access a
        service. These other policy types include resource-based policies, access control lists, Organizations policies,
        IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more
        about the evaluation of policy types, see Evaluating policies in the IAM User Guide. The list of policies
        returned by the operation depends on the ARN of the identity that you provide. User – The list of policies
        includes the managed and inline policies that are attached to the user directly. The list also includes any
        additional managed and inline policies that are attached to the group to which the user belongs. Group – The
        list of policies includes only the managed and inline policies that are attached to the group directly. Policies
        that are attached to the group’s user are not included. Role – The list of policies includes only the managed
        and inline policies that are attached to the role. For each managed policy, this operation returns the ARN and

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListPoliciesGrantingServiceAccess"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionListPoliciesGrantingServiceAccessRequest | ActionListPoliciesGrantingServiceAccessRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_policies_granting_service_access_error_mapper,
            request_options=request_options,
        )

    async def list_policy_tags(
        self,
        body: ActionListPolicyTagsRequest | ActionListPolicyTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPolicyTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM customer managed policy. The returned list of tags is
        sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListPolicyTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListPolicyTagsRequest | ActionListPolicyTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_policy_tags_error_mapper,
            request_options=request_options,
        )

    async def list_profiles(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfilesResponse, ListProfilesErrorBody]:
        """Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListProfiles.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profiles"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProfilesResponse],
            error_mapper=list_profiles_error_mapper,
            request_options=request_options,
        )

    async def list_role_tags(
        self,
        body: ActionListRoleTagsRequest | ActionListRoleTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRoleTagsErrorBody]:
        """Lists the tags that are attached to the specified role. The returned list of tags is sorted by tag key. For
        more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListRoleTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListRoleTagsRequest | ActionListRoleTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_role_tags_error_mapper,
            request_options=request_options,
        )

    async def list_saml_provider_tags(
        self,
        body: ActionListSamlProviderTagsRequest | ActionListSamlProviderTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSamlProviderTagsErrorBody]:
        """Lists the tags that are attached to the specified Security Assertion Markup Language (SAML) identity
        provider. The returned list of tags is sorted by tag key. For more information, see About SAML 2.0-based
        federation. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSAMLProviderTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListSamlProviderTagsRequest | ActionListSamlProviderTagsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_saml_provider_tags_error_mapper,
            request_options=request_options,
        )

    async def list_server_certificate_tags(
        self,
        body: ActionListServerCertificateTagsRequest | ActionListServerCertificateTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListServerCertificateTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM server certificate. The returned list of tags is sorted
        by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide. For
        certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server
        certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information
        about IAM server certificates, Working with server certificates in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListServerCertificateTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListServerCertificateTagsRequest | ActionListServerCertificateTagsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_server_certificate_tags_error_mapper,
            request_options=request_options,
        )

    async def list_subjects(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubjectsResponse, ListSubjectsErrorBody]:
        """Lists the subjects in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListSubjects.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/subjects"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSubjectsResponse],
            error_mapper=list_subjects_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists the tags attached to the resource. Required permissions: rolesanywhere:ListTagsForResource.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/ListTagsForResource"),
            query_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_trust_anchors(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrustAnchorsResponse, ListTrustAnchorsErrorBody]:
        """Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListTrustAnchors.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/trustanchors"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTrustAnchorsResponse],
            error_mapper=list_trust_anchors_error_mapper,
            request_options=request_options,
        )

    async def list_user_tags(
        self,
        body: ActionListUserTagsRequest | ActionListUserTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserTagsErrorBody]:
        """Lists the tags that are attached to the specified IAM user. The returned list of tags is sorted by tag key.
        For more information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListUserTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListUserTagsRequest | ActionListUserTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_user_tags_error_mapper,
            request_options=request_options,
        )

    async def put_account_properties(
        self,
        body: ActionPutAccountPropertiesRequest | ActionPutAccountPropertiesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAccountPropertiesErrorBody]:
        """Sets account-level properties for the caller's Amazon Web Services account. Account properties are
        configuration settings that control account-wide IAM features such as Role Manager. Specify properties as
        key-value pairs in Namespace/PropertyName format. All properties in a single request must belong to the same
        namespace. Use GetAccountProperties to view the current properties.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutAccountProperties"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutAccountPropertiesRequest | ActionPutAccountPropertiesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_account_properties_error_mapper,
            request_options=request_options,
        )

    async def put_attribute_mapping(
        self,
        profile_id: str,
        *,
        body: ProfilesMappingsRequest | ProfilesMappingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAttributeMappingResponse, PutAttributeMappingErrorBody]:
        """Put an entry in the attribute mapping rules that will be enforced by a given profile. A mapping specifies a
        certificate field and one or more specifiers that have contextual meanings.

        Args:
            profile_id: The unique identifier of the profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/profiles/{profileId}/mappings"
            ),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilesMappingsRequest | ProfilesMappingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutAttributeMappingResponse],
            error_mapper=put_attribute_mapping_error_mapper,
            request_options=request_options,
        )

    async def put_notification_settings(
        self,
        *,
        body: PutNotificationsSettingsRequest | PutNotificationsSettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutNotificationSettingsResponse, PutNotificationSettingsErrorBody]:
        """Attaches a list of notification settings to a trust anchor. A notification setting includes information such
        as event name, threshold, status of the notification setting, and the channel to notify. Required permissions:
        rolesanywhere:PutNotificationSettings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/put-notifications-settings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutNotificationsSettingsRequest | PutNotificationsSettingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutNotificationSettingsResponse],
            error_mapper=put_notification_settings_error_mapper,
            request_options=request_options,
        )

    async def put_role_permissions_boundary(
        self,
        body: ActionPutRolePermissionsBoundaryRequest | ActionPutRolePermissionsBoundaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRolePermissionsBoundaryErrorBody]:
        """Adds or updates the policy that is specified as the IAM role's permissions boundary. You can use an Amazon
        Web Services managed policy or a customer managed policy to set the boundary for a role. Use the boundary to
        control the maximum permissions that the role can have. Setting a permissions boundary is an advanced feature
        that can affect the permissions for the role. You cannot set the boundary for a service-linked role. Policies
        used as permissions boundaries do not provide permissions. You must also attach a permissions policy to the
        role. To learn how the effective permissions for a role are evaluated, see IAM JSON policy evaluation logic in
        the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutRolePermissionsBoundary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutRolePermissionsBoundaryRequest | ActionPutRolePermissionsBoundaryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_role_permissions_boundary_error_mapper,
            request_options=request_options,
        )

    async def put_user_permissions_boundary(
        self,
        body: ActionPutUserPermissionsBoundaryRequest | ActionPutUserPermissionsBoundaryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutUserPermissionsBoundaryErrorBody]:
        """Adds or updates the policy that is specified as the IAM user's permissions boundary. You can use an Amazon
        Web Services managed policy or a customer managed policy to set the boundary for a user. Use the boundary to
        control the maximum permissions that the user can have. Setting a permissions boundary is an advanced feature
        that can affect the permissions for the user. Policies that are used as permissions boundaries do not provide
        permissions. You must also attach a permissions policy to the user. To learn how the effective permissions for a
        user are evaluated, see IAM JSON policy evaluation logic in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutUserPermissionsBoundary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutUserPermissionsBoundaryRequest | ActionPutUserPermissionsBoundaryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_user_permissions_boundary_error_mapper,
            request_options=request_options,
        )

    async def remove_client_id_from_open_id_connect_provider(
        self,
        body: (
            ActionRemoveClientIdFromOpenIdConnectProviderRequest
            | ActionRemoveClientIdFromOpenIdConnectProviderRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveClientIdFromOpenIdConnectProviderErrorBody]:
        """Removes the specified client ID (also known as audience) from the list of client IDs registered for the
        specified IAM OpenID Connect (OIDC) provider resource object. This operation is idempotent; it does not fail or
        return an error if you try to remove a client ID that does not exist.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveClientIDFromOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRemoveClientIdFromOpenIdConnectProviderRequest
                        | ActionRemoveClientIdFromOpenIdConnectProviderRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_client_id_from_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    async def reset_notification_settings(
        self,
        *,
        body: ResetNotificationsSettingsRequest | ResetNotificationsSettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetNotificationSettingsResponse, ResetNotificationSettingsErrorBody]:
        """Resets the custom notification setting to IAM Roles Anywhere default setting. Required permissions:
        rolesanywhere:ResetNotificationSettings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/reset-notifications-settings"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResetNotificationsSettingsRequest | ResetNotificationsSettingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ResetNotificationSettingsResponse],
            error_mapper=reset_notification_settings_error_mapper,
            request_options=request_options,
        )

    async def resync_mfa_device(
        self,
        body: ActionResyncMfaDeviceRequest | ActionResyncMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResyncMfaDeviceErrorBody]:
        """Synchronizes the specified MFA device with its IAM resource object on the Amazon Web Services servers. For
        more information about creating and working with virtual MFA devices, see Using a virtual MFA device in the IAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResyncMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionResyncMfaDeviceRequest | ActionResyncMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=resync_mfa_device_error_mapper,
            request_options=request_options,
        )

    async def send_delegation_token(
        self,
        body: ActionSendDelegationTokenRequest | ActionSendDelegationTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SendDelegationTokenErrorBody]:
        """Sends the exchange token for an accepted delegation request. The exchange token is sent to the partner via an
        asynchronous notification channel, established by the partner. The delegation request must be in the ACCEPTED
        state when calling this API. After the SendDelegationToken API call is successful, the request transitions to a
        FINALIZED state and cannot be rolled back. However, a user may reject an accepted request before the
        SendDelegationToken API is called. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SendDelegationToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSendDelegationTokenRequest | ActionSendDelegationTokenRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=send_delegation_token_error_mapper,
            request_options=request_options,
        )

    async def set_default_policy_version(
        self,
        body: ActionSetDefaultPolicyVersionRequest | ActionSetDefaultPolicyVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetDefaultPolicyVersionErrorBody]:
        """Sets the specified version of the specified policy as the policy's default (operative) version. This
        operation affects all users, groups, and roles that the policy is attached to. To list the users, groups, and
        roles that the policy is attached to, use ListEntitiesForPolicy. For information about managed policies, see
        Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetDefaultPolicyVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSetDefaultPolicyVersionRequest | ActionSetDefaultPolicyVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_default_policy_version_error_mapper,
            request_options=request_options,
        )

    async def set_security_token_service_preferences(
        self,
        body: ActionSetSecurityTokenServicePreferencesRequest | ActionSetSecurityTokenServicePreferencesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetSecurityTokenServicePreferencesErrorBody]:
        """Sets the specified version of the global endpoint token as the token version used for the Amazon Web Services
        account. By default, Security Token Service (STS) is available as a global service, and all STS requests go to a
        single endpoint at https://sts.amazonaws.com. Amazon Web Services recommends using Regional STS endpoints to
        reduce latency, build in redundancy, and increase session token availability. For information about Regional
        endpoints for STS, see Security Token Service endpoints and quotas in the Amazon Web Services General Reference.
        If you make an STS call to the global endpoint, the resulting session tokens might be valid in some Regions but
        not others. It depends on the version that is set in this operation. Version 1 tokens are valid only in Amazon
        Web Services Regions that are available by default. These tokens do not work in manually enabled Regions, such
        as Asia Pacific (Hong Kong). Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and
        might affect systems where you temporarily store tokens. For information, see Activating and deactivating STS in
        an Amazon Web Services Region in the IAM User Guide. To view the current session token

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetSecurityTokenServicePreferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionSetSecurityTokenServicePreferencesRequest
                        | ActionSetSecurityTokenServicePreferencesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_security_token_service_preferences_error_mapper,
            request_options=request_options,
        )

    async def simulate_custom_policy(
        self,
        body: ActionSimulateCustomPolicyRequest | ActionSimulateCustomPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SimulateCustomPolicyErrorBody]:
        """Simulate how a set of IAM policies and optionally a resource-based policy works with a list of API operations
        and Amazon Web Services resources to determine the policies' effective permissions. The policies are provided as
        strings. The simulation does not perform the API operations; it only checks the authorization to determine if
        the simulated policies allow or deny the operations. You can simulate resources that don't exist in your
        account. If you want to simulate existing policies that are attached to an IAM user, group, or role, use
        SimulatePrincipalPolicy instead. Context keys are variables that are maintained by Amazon Web Services and its
        services and which provide details about the context of an API query request. You can use the Condition element
        of an IAM policy to evaluate context keys. To get the list of context keys that the policies require for correct
        simulation, use GetContextKeysForCustomPolicy. If the output is long, you can use MaxItems and Marker parameters
        to paginate the results. The IAM policy simulator evaluates statements in identity-based policies, service
        control policies (SCPs) including their condition keys and resource scoping, and the inputs that you

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SimulateCustomPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSimulateCustomPolicyRequest | ActionSimulateCustomPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=simulate_custom_policy_error_mapper,
            request_options=request_options,
        )

    async def simulate_principal_policy(
        self,
        body: ActionSimulatePrincipalPolicyRequest | ActionSimulatePrincipalPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SimulatePrincipalPolicyErrorBody]:
        """Simulate how a set of IAM policies attached to an IAM entity works with a list of API operations and Amazon
        Web Services resources to determine the policies' effective permissions. The entity can be an IAM user, group,
        or role. If you specify a user, then the simulation also includes all of the policies that are attached to
        groups that the user belongs to. You can simulate resources that don't exist in your account. You can optionally
        include a list of one or more additional policies specified as strings to include in the simulation. If you want
        to simulate only policies specified as strings, use SimulateCustomPolicy instead. You can also optionally
        include one resource-based policy to be evaluated with each of the resources included in the simulation for IAM
        users only. The simulation does not perform the API operations; it only checks the authorization to determine if
        the simulated policies allow or deny the operations. For cross-account simulations, EvalDecisionDetails returns
        the decision for each policy type (identity-based policy, resource-based policy, and permissions boundary). This
        helps you identify which policy type is responsible for an allow or deny decision when polic

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SimulatePrincipalPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSimulatePrincipalPolicyRequest | ActionSimulatePrincipalPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=simulate_principal_policy_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Attaches tags to a resource. Required permissions: rolesanywhere:TagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/TagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequest | TagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes tags from the resource. Required permissions: rolesanywhere:UntagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/UntagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequest | UntagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_assume_role_policy(
        self,
        body: ActionUpdateAssumeRolePolicyRequest | ActionUpdateAssumeRolePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAssumeRolePolicyErrorBody]:
        """Updates the policy that grants an IAM entity permission to assume a role. This is typically referred to as
        the "role trust policy". For more information about roles, see Using roles to delegate permissions and federate
        identities.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAssumeRolePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateAssumeRolePolicyRequest | ActionUpdateAssumeRolePolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_assume_role_policy_error_mapper,
            request_options=request_options,
        )

    async def update_open_id_connect_provider_thumbprint(
        self,
        body: (
            ActionUpdateOpenIdConnectProviderThumbprintRequest | ActionUpdateOpenIdConnectProviderThumbprintRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateOpenIdConnectProviderThumbprintErrorBody]:
        """Replaces the existing list of server certificate thumbprints associated with an OpenID Connect (OIDC)
        provider resource object with a new list of thumbprints. The list that you pass with this operation completely
        replaces the existing list of thumbprints. (The lists are not merged.) Typically, you need to update a
        thumbprint only when the identity provider certificate changes, which occurs rarely. However, if the provider's
        certificate does change, any attempt to assume an IAM role that specifies the OIDC provider as a principal fails
        until the certificate thumbprint is updated. Amazon Web Services secures communication with OIDC identity
        providers (IdPs) using our library of trusted root certificate authorities (CAs) to verify the JSON Web Key Set
        (JWKS) endpoint's TLS certificate. If your OIDC IdP relies on a certificate that is not signed by one of these
        trusted CAs, only then we secure communication using the thumbprints set in the IdP's configuration. Trust for
        the OIDC provider is derived from the provider certificate and is validated by the thumbprint. Therefore, it is
        best to limit access to the UpdateOpenIDConnectProviderThumbprint operation to highly privileged users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateOpenIDConnectProviderThumbprint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionUpdateOpenIdConnectProviderThumbprintRequest
                        | ActionUpdateOpenIdConnectProviderThumbprintRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_open_id_connect_provider_thumbprint_error_mapper,
            request_options=request_options,
        )

    async def update_role_description(
        self,
        body: ActionUpdateRoleDescriptionRequest | ActionUpdateRoleDescriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRoleDescriptionErrorBody]:
        """Use UpdateRole instead. Modifies only the description of a role. This operation performs the same function as
        the Description parameter in the UpdateRole operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateRoleDescription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateRoleDescriptionRequest | ActionUpdateRoleDescriptionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_role_description_error_mapper,
            request_options=request_options,
        )

    async def upload_ssh_public_key(
        self,
        body: ActionUploadSshPublicKeyRequest | ActionUploadSshPublicKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UploadSshPublicKeyErrorBody]:
        """Uploads an SSH public key and associates it with the specified IAM user. The SSH public key uploaded by this
        operation can be used only for authenticating the associated IAM user to an CodeCommit repository. For more
        information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH
        connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UploadSSHPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUploadSshPublicKeyRequest | ActionUploadSshPublicKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=upload_ssh_public_key_error_mapper,
            request_options=request_options,
        )

    async def upload_server_certificate(
        self,
        body: ActionUploadServerCertificateRequest | ActionUploadServerCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UploadServerCertificateErrorBody]:
        """Uploads a server certificate entity for the Amazon Web Services account. The server certificate entity
        includes a public key certificate, a private key, and an optional certificate chain, which should all be
        PEM-encoded. We recommend that you use Certificate Manager to provision, manage, and deploy your server
        certificates. With ACM you can request a certificate, deploy it to Amazon Web Services resources, and let ACM
        handle certificate renewals for you. Certificates provided by ACM are free. For more information about using
        ACM, see the Certificate Manager User Guide. For more information about working with server certificates, see
        Working with server certificates in the IAM User Guide. This topic includes a list of Amazon Web Services
        services that can use the server certificates that you manage with IAM. For information about the number of
        server certificates you can upload, see IAM and STS quotas in the IAM User Guide. Because the body of the public
        key certificate, private key, and the certificate chain can be large, you should use POST rather than GET when
        calling UploadServerCertificate. For information about setting up signatures and authorization through the API,
        see Signi

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UploadServerCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUploadServerCertificateRequest | ActionUploadServerCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=upload_server_certificate_error_mapper,
            request_options=request_options,
        )

    async def upload_signing_certificate(
        self,
        body: ActionUploadSigningCertificateRequest | ActionUploadSigningCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UploadSigningCertificateErrorBody]:
        """Uploads an X.509 signing certificate and associates it with the specified IAM user. Some Amazon Web Services
        services require you to use certificates to validate requests that are signed with a corresponding private key.
        When you upload the certificate, its default status is Active. For information about when you would use an X.509
        signing certificate, see Managing server certificates in IAM in the IAM User Guide. If the UserName is not
        specified, the IAM user name is determined implicitly based on the Amazon Web Services access key ID used to
        sign the request. This operation works for access keys under the Amazon Web Services account. Consequently, you
        can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web
        Services account has no associated users. Because the body of an X.509 certificate can be large, you should use
        POST rather than GET when calling UploadSigningCertificate. For information about setting up signatures and
        authorization through the API, see Signing Amazon Web Services API requests in the Amazon Web Services General
        Reference. For general information about using the Query API with IAM, see Making query requests in t

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UploadSigningCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUploadSigningCertificateRequest | ActionUploadSigningCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=upload_signing_certificate_error_mapper,
            request_options=request_options,
        )
