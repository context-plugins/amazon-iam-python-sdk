# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonIamClient](amazon_iam/client.py)

## AccessKeys

> Source: [AccessKeys](amazon_iam/apis/access_keys.py)

<details>
<summary><code>def create_access_key(body: ActionCreateAccessKeyRequest | ActionCreateAccessKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAccessKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon Web Services secret access key and corresponding Amazon Web Services access key ID for the specified user. The default status for new keys is Active. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials. This is true even if the Amazon Web Services account has no associated users. For information about quotas on the number of keys you can create, see IAM and STS quotas in the IAM User Guide. To ensure the security of your Amazon Web Services account, the secret access key is accessible only during key and user creation. You must save the key (for example, in a text file) if you want to be able to access it again. If a secret key is lost, you can delete the access keys for the associated user and then create new keys.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_keys.with_raw_response.create_access_key(ActionCreateAccessKeyRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessKeyErrorBody
```

**Async**

```python
result = await async_client.access_keys.with_raw_response.create_access_key(ActionCreateAccessKeyRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateAccessKeyRequest](amazon_iam/models/action_create_access_key_request.py) \| [ActionCreateAccessKeyRequestDict](amazon_iam/models/action_create_access_key_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateAccessKeyErrorBody](amazon_iam/errors/create_access_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAccessKeyErrorBody](amazon_iam/errors/create_access_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_access_key(body: ActionDeleteAccessKeyRequest | ActionDeleteAccessKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccessKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the access key pair associated with the specified IAM user. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_keys.with_raw_response.delete_access_key(
    ActionDeleteAccessKeyRequest(access_key_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessKeyErrorBody
```

**Async**

```python
result = await async_client.access_keys.with_raw_response.delete_access_key(
    ActionDeleteAccessKeyRequest(access_key_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteAccessKeyRequest](amazon_iam/models/action_delete_access_key_request.py) \| [ActionDeleteAccessKeyRequestDict](amazon_iam/models/action_delete_access_key_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteAccessKeyErrorBody](amazon_iam/errors/delete_access_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccessKeyErrorBody](amazon_iam/errors/delete_access_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_access_keys(body: ActionListAccessKeysRequest | ActionListAccessKeysRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAccessKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the access key IDs associated with the specified IAM user. If there is none, the operation returns an empty list. Although each user is limited to a small number of keys, you can still paginate the results using the MaxItems and Marker parameters. If the UserName is not specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not required. This operation works for access keys under the Amazon Web Services account. If the Amazon Web Services account has no associated users, the root user returns it's own access key IDs by running this command. To ensure the security of your Amazon Web Services account, the secret access key is accessible only during key and user creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_keys.with_raw_response.list_access_keys(ActionListAccessKeysRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessKeysErrorBody
```

**Async**

```python
result = await async_client.access_keys.with_raw_response.list_access_keys(ActionListAccessKeysRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListAccessKeysRequest](amazon_iam/models/action_list_access_keys_request.py) \| [ActionListAccessKeysRequestDict](amazon_iam/models/action_list_access_keys_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListAccessKeysErrorBody](amazon_iam/errors/list_access_keys_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAccessKeysErrorBody](amazon_iam/errors/list_access_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_access_key(body: ActionUpdateAccessKeyRequest | ActionUpdateAccessKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAccessKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the status of the specified access key from Active to Inactive, or vice versa. This operation can be used to disable a user's key as part of a key rotation workflow. If the UserName is not specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not required. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users. For information about rotating keys, see Managing keys and certificates in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_keys.with_raw_response.update_access_key(
    ActionUpdateAccessKeyRequest(access_key_id="some example string", status=StatusVariantAkjshq.ACTIVE)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccessKeyErrorBody
```

**Async**

```python
result = await async_client.access_keys.with_raw_response.update_access_key(
    ActionUpdateAccessKeyRequest(access_key_id="some example string", status=StatusVariantAkjshq.ACTIVE)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccessKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateAccessKeyRequest](amazon_iam/models/action_update_access_key_request.py) \| [ActionUpdateAccessKeyRequestDict](amazon_iam/models/action_update_access_key_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateAccessKeyErrorBody](amazon_iam/errors/update_access_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAccessKeyErrorBody](amazon_iam/errors/update_access_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AccountPasswordPolicy

> Source: [AccountPasswordPolicy](amazon_iam/apis/account_password_policy.py)

<details>
<summary><code>def delete_account_password_policy(body: ActionDeleteAccountPasswordPolicyRequest | ActionDeleteAccountPasswordPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccountPasswordPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the password policy for the Amazon Web Services account. There are no parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_password_policy.with_raw_response.delete_account_password_policy(
    ActionDeleteAccountPasswordPolicyRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountPasswordPolicyErrorBody
```

**Async**

```python
result = await async_client.account_password_policy.with_raw_response.delete_account_password_policy(
    ActionDeleteAccountPasswordPolicyRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountPasswordPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteAccountPasswordPolicyRequest](amazon_iam/models/action_delete_account_password_policy_request.py) \| [ActionDeleteAccountPasswordPolicyRequestDict](amazon_iam/models/action_delete_account_password_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteAccountPasswordPolicyErrorBody](amazon_iam/errors/delete_account_password_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccountPasswordPolicyErrorBody](amazon_iam/errors/delete_account_password_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_password_policy(body: ActionGetAccountPasswordPolicyRequest | ActionGetAccountPasswordPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountPasswordPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the password policy for the Amazon Web Services account. This tells you the complexity requirements and mandatory rotation periods for the IAM user passwords in your account. For more information about using a password policy, see Managing an IAM password policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_password_policy.with_raw_response.get_account_password_policy(
    ActionGetAccountPasswordPolicyRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountPasswordPolicyErrorBody
```

**Async**

```python
result = await async_client.account_password_policy.with_raw_response.get_account_password_policy(
    ActionGetAccountPasswordPolicyRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountPasswordPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetAccountPasswordPolicyRequest](amazon_iam/models/action_get_account_password_policy_request.py) \| [ActionGetAccountPasswordPolicyRequestDict](amazon_iam/models/action_get_account_password_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetAccountPasswordPolicyErrorBody](amazon_iam/errors/get_account_password_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountPasswordPolicyErrorBody](amazon_iam/errors/get_account_password_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_account_password_policy(body: ActionUpdateAccountPasswordPolicyRequest | ActionUpdateAccountPasswordPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAccountPasswordPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the password policy settings for the Amazon Web Services account. This operation does not support partial updates. No parameters are required, but if you do not specify a parameter, that parameter's value reverts to its default value. See the Request Parameters section for each parameter's default value. Also note that some parameters do not allow the default parameter to be explicitly set. Instead, to invoke the default value, do not include that parameter when you invoke the operation. For more information about using a password policy, see Managing an IAM password policy in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_password_policy.with_raw_response.update_account_password_policy(
    ActionUpdateAccountPasswordPolicyRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountPasswordPolicyErrorBody
```

**Async**

```python
result = await async_client.account_password_policy.with_raw_response.update_account_password_policy(
    ActionUpdateAccountPasswordPolicyRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountPasswordPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateAccountPasswordPolicyRequest](amazon_iam/models/action_update_account_password_policy_request.py) \| [ActionUpdateAccountPasswordPolicyRequestDict](amazon_iam/models/action_update_account_password_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateAccountPasswordPolicyErrorBody](amazon_iam/errors/update_account_password_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAccountPasswordPolicyErrorBody](amazon_iam/errors/update_account_password_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Crl

> Source: [Crl](amazon_iam/apis/crl.py)

<details>
<summary><code>def delete_crl(crl_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrlDetailResponse, DeleteCrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a certificate revocation list (CRL). Required permissions: rolesanywhere:DeleteCrl.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crl.with_raw_response.delete_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCrlErrorBody
```

**Async**

```python
result = await async_client.crl.with_raw_response.delete_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>crl_id</code> | <code>str</code> | The unique identifier of the certificate revocation list (CRL). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[CrlDetailResponse](amazon_iam/models/crl_detail_response.py), [DeleteCrlErrorBody](amazon_iam/errors/delete_crl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrlDetailResponse](amazon_iam/models/crl_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCrlErrorBody](amazon_iam/errors/delete_crl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_crl(crl_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrlDetailResponse, GetCrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a certificate revocation list (CRL). Required permissions: rolesanywhere:GetCrl.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crl.with_raw_response.get_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCrlErrorBody
```

**Async**

```python
result = await async_client.crl.with_raw_response.get_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>crl_id</code> | <code>str</code> | The unique identifier of the certificate revocation list (CRL). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[CrlDetailResponse](amazon_iam/models/crl_detail_response.py), [GetCrlErrorBody](amazon_iam/errors/get_crl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrlDetailResponse](amazon_iam/models/crl_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCrlErrorBody](amazon_iam/errors/get_crl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_crl(*, body: CrlsRequest | CrlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrlDetailResponse, ImportCrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crl.with_raw_response.import_crl()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportCrlErrorBody
```

**Async**

```python
result = await async_client.crl.with_raw_response.import_crl()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportCrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CrlsRequest](amazon_iam/models/crls_request.py) \| [CrlsRequestDict](amazon_iam/models/crls_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[CrlDetailResponse](amazon_iam/models/crl_detail_response.py), [ImportCrlErrorBody](amazon_iam/errors/import_crl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrlDetailResponse](amazon_iam/models/crl_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportCrlErrorBody](amazon_iam/errors/import_crl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_crls(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCrlsResponse, ListCrlsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region. Required permissions: rolesanywhere:ListCrls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crl.with_raw_response.list_crls()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCrlsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCrlsErrorBody
```

**Async**

```python
result = await async_client.crl.with_raw_response.list_crls()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCrlsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCrlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of resources in the paginated list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ListCrlsResponse](amazon_iam/models/list_crls_response.py), [ListCrlsErrorBody](amazon_iam/errors/list_crls_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCrlsResponse](amazon_iam/models/list_crls_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCrlsErrorBody](amazon_iam/errors/list_crls_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_crl(crl_id: str, *, body: CrlRequest | CrlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrlDetailResponse, UpdateCrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the issuing certificate authority (CA). IAM Roles Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:UpdateCrl.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crl.with_raw_response.update_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCrlErrorBody
```

**Async**

```python
result = await async_client.crl.with_raw_response.update_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>crl_id</code> | <code>str</code> | The unique identifier of the certificate revocation list (CRL). |
| <code>body</code> | <code>[CrlRequest](amazon_iam/models/crl_request.py) \| [CrlRequestDict](amazon_iam/models/crl_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[CrlDetailResponse](amazon_iam/models/crl_detail_response.py), [UpdateCrlErrorBody](amazon_iam/errors/update_crl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrlDetailResponse](amazon_iam/models/crl_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCrlErrorBody](amazon_iam/errors/update_crl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DelegationRequestApi

> Source: [DelegationRequestApi](amazon_iam/apis/delegation_request_api.py)

<details>
<summary><code>def accept_delegation_request(body: ActionAcceptDelegationRequestRequest | ActionAcceptDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AcceptDelegationRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a delegation request, granting the requested temporary access. Once the delegation request is accepted, it is eligible to send the exchange token to the partner. The SendDelegationToken API has to be explicitly called to send the delegation token. At the time of acceptance, IAM records the details and the state of the identity that called this API. This is the identity that gets mapped to the delegated credential. An accepted request may be rejected before the exchange token is sent to the partner.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegation_request_api.with_raw_response.accept_delegation_request(
    ActionAcceptDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptDelegationRequestErrorBody
```

**Async**

```python
result = await async_client.delegation_request_api.with_raw_response.accept_delegation_request(
    ActionAcceptDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptDelegationRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAcceptDelegationRequestRequest](amazon_iam/models/action_accept_delegation_request_request.py) \| [ActionAcceptDelegationRequestRequestDict](amazon_iam/models/action_accept_delegation_request_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AcceptDelegationRequestErrorBody](amazon_iam/errors/accept_delegation_request_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AcceptDelegationRequestErrorBody](amazon_iam/errors/accept_delegation_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_delegation_request(body: ActionAssociateDelegationRequestRequest | ActionAssociateDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateDelegationRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a delegation request with the current identity. If the partner that created the delegation request has specified the owner account during creation, only an identity from that owner account can call the AssociateDelegationRequest API for the specified delegation request. Once the AssociateDelegationRequest API call is successful, the ARN of the current calling identity will be stored as the ownerId of the request. If the partner that created the delegation request has not specified the owner account during creation, any caller from any account can call the AssociateDelegationRequest API for the delegation request. Once this API call is successful, the ARN of the current calling identity will be stored as the ownerId and the Amazon Web Services account ID of the current calling identity will be stored as the ownerAccount of the request. For more details, see Managing Permissions for Delegation Requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegation_request_api.with_raw_response.associate_delegation_request(
    ActionAssociateDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateDelegationRequestErrorBody
```

**Async**

```python
result = await async_client.delegation_request_api.with_raw_response.associate_delegation_request(
    ActionAssociateDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateDelegationRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAssociateDelegationRequestRequest](amazon_iam/models/action_associate_delegation_request_request.py) \| [ActionAssociateDelegationRequestRequestDict](amazon_iam/models/action_associate_delegation_request_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AssociateDelegationRequestErrorBody](amazon_iam/errors/associate_delegation_request_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateDelegationRequestErrorBody](amazon_iam/errors/associate_delegation_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_delegation_request(body: ActionCreateDelegationRequestRequest | ActionCreateDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDelegationRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IAM delegation request for temporary access delegation. This API is not available for general use. In order to use this API, a caller first need to go through an onboarding process described in the partner onboarding documentation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegation_request_api.with_raw_response.create_delegation_request(
    ActionCreateDelegationRequestRequest(
        description="some example string",
        permissions=DelegationPermission(),
        requestor_workflow_id="some example string",
        notification_channel="some example string",
        session_duration=1,
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDelegationRequestErrorBody
```

**Async**

```python
result = await async_client.delegation_request_api.with_raw_response.create_delegation_request(
    ActionCreateDelegationRequestRequest(
        description="some example string",
        permissions=DelegationPermission(),
        requestor_workflow_id="some example string",
        notification_channel="some example string",
        session_duration=1,
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDelegationRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDelegationRequestRequest](amazon_iam/models/action_create_delegation_request_request.py) \| [ActionCreateDelegationRequestRequestDict](amazon_iam/models/action_create_delegation_request_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateDelegationRequestErrorBody](amazon_iam/errors/create_delegation_request_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDelegationRequestErrorBody](amazon_iam/errors/create_delegation_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delegation_request(body: ActionGetDelegationRequestRequest | ActionGetDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDelegationRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a specific delegation request. If a delegation request has no owner or owner account, GetDelegationRequest for that delegation request can be called by any account. If the owner account is assigned but there is no owner id, only identities within that owner account can call GetDelegationRequest for the delegation request. Once the delegation request is fully owned, the owner of the request gets a default permission to get that delegation request. For more details, see Managing Permissions for Delegation Requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegation_request_api.with_raw_response.get_delegation_request(
    ActionGetDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDelegationRequestErrorBody
```

**Async**

```python
result = await async_client.delegation_request_api.with_raw_response.get_delegation_request(
    ActionGetDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDelegationRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetDelegationRequestRequest](amazon_iam/models/action_get_delegation_request_request.py) \| [ActionGetDelegationRequestRequestDict](amazon_iam/models/action_get_delegation_request_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetDelegationRequestErrorBody](amazon_iam/errors/get_delegation_request_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDelegationRequestErrorBody](amazon_iam/errors/get_delegation_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_delegation_requests(body: ActionListDelegationRequestsRequest | ActionListDelegationRequestsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDelegationRequestsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists delegation requests based on the specified criteria. If a delegation request has no owner, even if it is assigned to a specific account, it will not be part of the ListDelegationRequests output for that account. For more details, see Managing Permissions for Delegation Requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegation_request_api.with_raw_response.list_delegation_requests(ActionListDelegationRequestsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDelegationRequestsErrorBody
```

**Async**

```python
result = await async_client.delegation_request_api.with_raw_response.list_delegation_requests(
    ActionListDelegationRequestsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDelegationRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListDelegationRequestsRequest](amazon_iam/models/action_list_delegation_requests_request.py) \| [ActionListDelegationRequestsRequestDict](amazon_iam/models/action_list_delegation_requests_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListDelegationRequestsErrorBody](amazon_iam/errors/list_delegation_requests_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDelegationRequestsErrorBody](amazon_iam/errors/list_delegation_requests_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_delegation_request(body: ActionRejectDelegationRequestRequest | ActionRejectDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RejectDelegationRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects a delegation request, denying the requested temporary access. Once a request is rejected, it cannot be accepted or updated later. Rejected requests expire after 7 days. When rejecting a request, an optional explanation can be added using the Notes request parameter. For more details, see Managing Permissions for Delegation Requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegation_request_api.with_raw_response.reject_delegation_request(
    ActionRejectDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectDelegationRequestErrorBody
```

**Async**

```python
result = await async_client.delegation_request_api.with_raw_response.reject_delegation_request(
    ActionRejectDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectDelegationRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRejectDelegationRequestRequest](amazon_iam/models/action_reject_delegation_request_request.py) \| [ActionRejectDelegationRequestRequestDict](amazon_iam/models/action_reject_delegation_request_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RejectDelegationRequestErrorBody](amazon_iam/errors/reject_delegation_request_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RejectDelegationRequestErrorBody](amazon_iam/errors/reject_delegation_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_delegation_request(body: ActionUpdateDelegationRequestRequest | ActionUpdateDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDelegationRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing delegation request with additional information. When the delegation request is updated, it reaches the PENDING_APPROVAL state. Once a delegation request has an owner, that owner gets a default permission to update the delegation request. For more details, see Managing Permissions for Delegation Requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegation_request_api.with_raw_response.update_delegation_request(
    ActionUpdateDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDelegationRequestErrorBody
```

**Async**

```python
result = await async_client.delegation_request_api.with_raw_response.update_delegation_request(
    ActionUpdateDelegationRequestRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDelegationRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateDelegationRequestRequest](amazon_iam/models/action_update_delegation_request_request.py) \| [ActionUpdateDelegationRequestRequestDict](amazon_iam/models/action_update_delegation_request_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateDelegationRequestErrorBody](amazon_iam/errors/update_delegation_request_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDelegationRequestErrorBody](amazon_iam/errors/update_delegation_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Disable

> Source: [Disable](amazon_iam/apis/disable.py)

<details>
<summary><code>def disable_crl(crl_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrlDetailResponse, DisableCrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables a certificate revocation list (CRL). Required permissions: rolesanywhere:DisableCrl.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.disable.with_raw_response.disable_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableCrlErrorBody
```

**Async**

```python
result = await async_client.disable.with_raw_response.disable_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableCrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>crl_id</code> | <code>str</code> | The unique identifier of the certificate revocation list (CRL). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[CrlDetailResponse](amazon_iam/models/crl_detail_response.py), [DisableCrlErrorBody](amazon_iam/errors/disable_crl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrlDetailResponse](amazon_iam/models/crl_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisableCrlErrorBody](amazon_iam/errors/disable_crl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ProfileDetailResponse, DisableProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables a profile. When disabled, temporary credential requests with this profile fail. Required permissions: rolesanywhere:DisableProfile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.disable.with_raw_response.disable_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableProfileErrorBody
```

**Async**

```python
result = await async_client.disable.with_raw_response.disable_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | The unique identifier of the profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py), [DisableProfileErrorBody](amazon_iam/errors/disable_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisableProfileErrorBody](amazon_iam/errors/disable_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_trust_anchor(trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustAnchorDetailResponse, DisableTrustAnchorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables a trust anchor. When disabled, temporary credential requests specifying this trust anchor are unauthorized. Required permissions: rolesanywhere:DisableTrustAnchor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.disable.with_raw_response.disable_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableTrustAnchorErrorBody
```

**Async**

```python
result = await async_client.disable.with_raw_response.disable_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableTrustAnchorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>trust_anchor_id</code> | <code>str</code> | The unique identifier of the trust anchor. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py), [DisableTrustAnchorErrorBody](amazon_iam/errors/disable_trust_anchor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisableTrustAnchorErrorBody](amazon_iam/errors/disable_trust_anchor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Enable

> Source: [Enable](amazon_iam/apis/enable.py)

<details>
<summary><code>def enable_crl(crl_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrlDetailResponse, EnableCrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables a certificate revocation list (CRL). When enabled, certificates stored in the CRL are unauthorized to receive session credentials. Required permissions: rolesanywhere:EnableCrl.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.enable.with_raw_response.enable_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableCrlErrorBody
```

**Async**

```python
result = await async_client.enable.with_raw_response.enable_crl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableCrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>crl_id</code> | <code>str</code> | The unique identifier of the certificate revocation list (CRL). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[CrlDetailResponse](amazon_iam/models/crl_detail_response.py), [EnableCrlErrorBody](amazon_iam/errors/enable_crl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrlDetailResponse](amazon_iam/models/crl_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[EnableCrlErrorBody](amazon_iam/errors/enable_crl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ProfileDetailResponse, EnableProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables temporary credential requests for a profile. Required permissions: rolesanywhere:EnableProfile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.enable.with_raw_response.enable_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableProfileErrorBody
```

**Async**

```python
result = await async_client.enable.with_raw_response.enable_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | The unique identifier of the profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py), [EnableProfileErrorBody](amazon_iam/errors/enable_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[EnableProfileErrorBody](amazon_iam/errors/enable_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_trust_anchor(trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustAnchorDetailResponse, EnableTrustAnchorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables a trust anchor. When enabled, certificates in the trust anchor chain are authorized for trust validation. Required permissions: rolesanywhere:EnableTrustAnchor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.enable.with_raw_response.enable_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableTrustAnchorErrorBody
```

**Async**

```python
result = await async_client.enable.with_raw_response.enable_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableTrustAnchorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>trust_anchor_id</code> | <code>str</code> | The unique identifier of the trust anchor. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py), [EnableTrustAnchorErrorBody](amazon_iam/errors/enable_trust_anchor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[EnableTrustAnchorErrorBody](amazon_iam/errors/enable_trust_anchor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GroupPolicy

> Source: [GroupPolicy](amazon_iam/apis/group_policy.py)

<details>
<summary><code>def attach_group_policy(body: ActionAttachGroupPolicyRequest | ActionAttachGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachGroupPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified managed policy to the specified IAM group. You use this operation to attach a managed policy to a group. To embed an inline policy in a group, use PutGroupPolicy . As a best practice, you can validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_policy.with_raw_response.attach_group_policy(
    ActionAttachGroupPolicyRequest(group_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachGroupPolicyErrorBody
```

**Async**

```python
result = await async_client.group_policy.with_raw_response.attach_group_policy(
    ActionAttachGroupPolicyRequest(group_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachGroupPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachGroupPolicyRequest](amazon_iam/models/action_attach_group_policy_request.py) \| [ActionAttachGroupPolicyRequestDict](amazon_iam/models/action_attach_group_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AttachGroupPolicyErrorBody](amazon_iam/errors/attach_group_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachGroupPolicyErrorBody](amazon_iam/errors/attach_group_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_group_policy(body: ActionDeleteGroupPolicyRequest | ActionDeleteGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGroupPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified inline policy that is embedded in the specified IAM group. A group can also have managed policies attached to it. To detach a managed policy from a group, use DetachGroupPolicy. For more information about policies, refer to Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_policy.with_raw_response.delete_group_policy(
    ActionDeleteGroupPolicyRequest(group_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupPolicyErrorBody
```

**Async**

```python
result = await async_client.group_policy.with_raw_response.delete_group_policy(
    ActionDeleteGroupPolicyRequest(group_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteGroupPolicyRequest](amazon_iam/models/action_delete_group_policy_request.py) \| [ActionDeleteGroupPolicyRequestDict](amazon_iam/models/action_delete_group_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteGroupPolicyErrorBody](amazon_iam/errors/delete_group_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGroupPolicyErrorBody](amazon_iam/errors/delete_group_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_group_policy(body: ActionDetachGroupPolicyRequest | ActionDetachGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachGroupPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified managed policy from the specified IAM group. A group can also have inline policies embedded with it. To delete an inline policy, use DeleteGroupPolicy. For information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_policy.with_raw_response.detach_group_policy(
    ActionDetachGroupPolicyRequest(group_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachGroupPolicyErrorBody
```

**Async**

```python
result = await async_client.group_policy.with_raw_response.detach_group_policy(
    ActionDetachGroupPolicyRequest(group_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachGroupPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachGroupPolicyRequest](amazon_iam/models/action_detach_group_policy_request.py) \| [ActionDetachGroupPolicyRequestDict](amazon_iam/models/action_detach_group_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DetachGroupPolicyErrorBody](amazon_iam/errors/detach_group_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachGroupPolicyErrorBody](amazon_iam/errors/detach_group_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group_policy(body: ActionGetGroupPolicyRequest | ActionGetGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetGroupPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the specified inline policy document that is embedded in the specified IAM group. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically. An IAM group can also have managed policies attached to it. To retrieve a managed policy document that is attached to a group, use GetPolicy to determine the policy's default version, then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_policy.with_raw_response.get_group_policy(
    ActionGetGroupPolicyRequest(group_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupPolicyErrorBody
```

**Async**

```python
result = await async_client.group_policy.with_raw_response.get_group_policy(
    ActionGetGroupPolicyRequest(group_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetGroupPolicyRequest](amazon_iam/models/action_get_group_policy_request.py) \| [ActionGetGroupPolicyRequestDict](amazon_iam/models/action_get_group_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetGroupPolicyErrorBody](amazon_iam/errors/get_group_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetGroupPolicyErrorBody](amazon_iam/errors/get_group_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_group_policies(body: ActionListGroupPoliciesRequest | ActionListGroupPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGroupPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the names of the inline policies that are embedded in the specified IAM group. An IAM group can also have managed policies attached to it. To list the managed policies that are attached to a group, use ListAttachedGroupPolicies. For more information about policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline policies embedded with the specified group, the operation returns an empty list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_policy.with_raw_response.list_group_policies(
    ActionListGroupPoliciesRequest(group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupPoliciesErrorBody
```

**Async**

```python
result = await async_client.group_policy.with_raw_response.list_group_policies(
    ActionListGroupPoliciesRequest(group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListGroupPoliciesRequest](amazon_iam/models/action_list_group_policies_request.py) \| [ActionListGroupPoliciesRequestDict](amazon_iam/models/action_list_group_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListGroupPoliciesErrorBody](amazon_iam/errors/list_group_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGroupPoliciesErrorBody](amazon_iam/errors/list_group_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_group_policy(body: ActionPutGroupPolicyRequest | ActionPutGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutGroupPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates an inline policy document that is embedded in the specified IAM group. A user can also have managed policies attached to it. To attach a managed policy to a group, use AttachGroupPolicy . To create a new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies in the IAM User Guide. For information about the maximum number of inline policies that you can embed in a group, see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather than GET when calling PutGroupPolicy. For general information about using the Query API with IAM, see Making query requests in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_policy.with_raw_response.put_group_policy(
    ActionPutGroupPolicyRequest(
        group_name="some example string", policy_name="some example string", policy_document="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutGroupPolicyErrorBody
```

**Async**

```python
result = await async_client.group_policy.with_raw_response.put_group_policy(
    ActionPutGroupPolicyRequest(
        group_name="some example string", policy_name="some example string", policy_document="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutGroupPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutGroupPolicyRequest](amazon_iam/models/action_put_group_policy_request.py) \| [ActionPutGroupPolicyRequestDict](amazon_iam/models/action_put_group_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [PutGroupPolicyErrorBody](amazon_iam/errors/put_group_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutGroupPolicyErrorBody](amazon_iam/errors/put_group_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Groups

> Source: [Groups](amazon_iam/apis/groups.py)

<details>
<summary><code>def add_user_to_group(body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddUserToGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified user to the specified group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.add_user_to_group(
    ActionAddUserToGroupRequest(group_name="some example string", user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddUserToGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.add_user_to_group(
    ActionAddUserToGroupRequest(group_name="some example string", user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddUserToGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddUserToGroupRequest](amazon_iam/models/action_add_user_to_group_request.py) \| [ActionAddUserToGroupRequestDict](amazon_iam/models/action_add_user_to_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AddUserToGroupErrorBody](amazon_iam/errors/add_user_to_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddUserToGroupErrorBody](amazon_iam/errors/add_user_to_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_group(body: ActionCreateGroupRequest | ActionCreateGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new group. For information about the number of groups you can create, see IAM and STS quotas in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.create_group(ActionCreateGroupRequest(group_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.create_group(
    ActionCreateGroupRequest(group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateGroupRequest](amazon_iam/models/action_create_group_request.py) \| [ActionCreateGroupRequestDict](amazon_iam/models/action_create_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateGroupErrorBody](amazon_iam/errors/create_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGroupErrorBody](amazon_iam/errors/create_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_group(body: ActionDeleteGroupRequest | ActionDeleteGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified IAM group. The group must not contain any users or have any attached policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.delete_group(ActionDeleteGroupRequest(group_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.delete_group(
    ActionDeleteGroupRequest(group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteGroupRequest](amazon_iam/models/action_delete_group_request.py) \| [ActionDeleteGroupRequestDict](amazon_iam/models/action_delete_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteGroupErrorBody](amazon_iam/errors/delete_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGroupErrorBody](amazon_iam/errors/delete_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group(body: ActionGetGroupRequest | ActionGetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of IAM users that are in the specified IAM group. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.get_group(ActionGetGroupRequest(group_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.get_group(ActionGetGroupRequest(group_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetGroupRequest](amazon_iam/models/action_get_group_request.py) \| [ActionGetGroupRequestDict](amazon_iam/models/action_get_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetGroupErrorBody](amazon_iam/errors/get_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetGroupErrorBody](amazon_iam/errors/get_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups(body: ActionListGroupsRequest | ActionListGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the IAM groups that have the specified path prefix. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.list_groups(ActionListGroupsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.list_groups(ActionListGroupsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListGroupsRequest](amazon_iam/models/action_list_groups_request.py) \| [ActionListGroupsRequestDict](amazon_iam/models/action_list_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListGroupsErrorBody](amazon_iam/errors/list_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGroupsErrorBody](amazon_iam/errors/list_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups_for_user(body: ActionListGroupsForUserRequest | ActionListGroupsForUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGroupsForUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the IAM groups that the specified IAM user belongs to. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.list_groups_for_user(
    ActionListGroupsForUserRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsForUserErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.list_groups_for_user(
    ActionListGroupsForUserRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsForUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListGroupsForUserRequest](amazon_iam/models/action_list_groups_for_user_request.py) \| [ActionListGroupsForUserRequestDict](amazon_iam/models/action_list_groups_for_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListGroupsForUserErrorBody](amazon_iam/errors/list_groups_for_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGroupsForUserErrorBody](amazon_iam/errors/list_groups_for_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_user_from_group(body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveUserFromGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified user from the specified group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.remove_user_from_group(
    ActionRemoveUserFromGroupRequest(group_name="some example string", user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveUserFromGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.remove_user_from_group(
    ActionRemoveUserFromGroupRequest(group_name="some example string", user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveUserFromGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveUserFromGroupRequest](amazon_iam/models/action_remove_user_from_group_request.py) \| [ActionRemoveUserFromGroupRequestDict](amazon_iam/models/action_remove_user_from_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RemoveUserFromGroupErrorBody](amazon_iam/errors/remove_user_from_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveUserFromGroupErrorBody](amazon_iam/errors/remove_user_from_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_group(body: ActionUpdateGroupRequest | ActionUpdateGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name and/or the path of the specified IAM group. You should understand the implications of changing a group's path or name. For more information, see Renaming users and groups in the IAM User Guide. The person making the request (the principal), must have permission to change the role group with the old name and the new name. For example, to change the group named Managers to MGRs, the principal must have a policy that allows them to update both groups. If the principal has permission to update the Managers group, but not the MGRs group, then the update fails. For more information about permissions, see Access management.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.update_group(ActionUpdateGroupRequest(group_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.update_group(
    ActionUpdateGroupRequest(group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateGroupRequest](amazon_iam/models/action_update_group_request.py) \| [ActionUpdateGroupRequestDict](amazon_iam/models/action_update_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateGroupErrorBody](amazon_iam/errors/update_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGroupErrorBody](amazon_iam/errors/update_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InstanceProfileApi

> Source: [InstanceProfileApi](amazon_iam/apis/instance_profile_api.py)

<details>
<summary><code>def create_instance_profile(body: ActionCreateInstanceProfileRequest | ActionCreateInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new instance profile. For information about instance profiles, see Using roles for applications on Amazon EC2 in the IAM User Guide, and Instance profiles in the Amazon EC2 User Guide. For information about the number of instance profiles you can create, see IAM object quotas in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.create_instance_profile(
    ActionCreateInstanceProfileRequest(instance_profile_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.create_instance_profile(
    ActionCreateInstanceProfileRequest(instance_profile_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateInstanceProfileRequest](amazon_iam/models/action_create_instance_profile_request.py) \| [ActionCreateInstanceProfileRequestDict](amazon_iam/models/action_create_instance_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateInstanceProfileErrorBody](amazon_iam/errors/create_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInstanceProfileErrorBody](amazon_iam/errors/create_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_instance_profile(body: ActionDeleteInstanceProfileRequest | ActionDeleteInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified instance profile. The instance profile must not have an associated role. Make sure that you do not have any Amazon EC2 instances running with the instance profile you are about to delete. Deleting a role or instance profile that is associated with a running instance will break any applications running on the instance. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.delete_instance_profile(
    ActionDeleteInstanceProfileRequest(instance_profile_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.delete_instance_profile(
    ActionDeleteInstanceProfileRequest(instance_profile_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteInstanceProfileRequest](amazon_iam/models/action_delete_instance_profile_request.py) \| [ActionDeleteInstanceProfileRequestDict](amazon_iam/models/action_delete_instance_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteInstanceProfileErrorBody](amazon_iam/errors/delete_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteInstanceProfileErrorBody](amazon_iam/errors/delete_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_profile(body: ActionGetInstanceProfileRequest | ActionGetInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified instance profile, including the instance profile's path, GUID, ARN, and role. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.get_instance_profile(
    ActionGetInstanceProfileRequest(instance_profile_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.get_instance_profile(
    ActionGetInstanceProfileRequest(instance_profile_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetInstanceProfileRequest](amazon_iam/models/action_get_instance_profile_request.py) \| [ActionGetInstanceProfileRequestDict](amazon_iam/models/action_get_instance_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetInstanceProfileErrorBody](amazon_iam/errors/get_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceProfileErrorBody](amazon_iam/errors/get_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instance_profiles(body: ActionListInstanceProfilesRequest | ActionListInstanceProfilesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInstanceProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the instance profiles that have the specified path prefix. If there are none, the operation returns an empty list. For more information about instance profiles, see Using instance profiles in the IAM User Guide. IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for an instance profile, see GetInstanceProfile. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.list_instance_profiles(ActionListInstanceProfilesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceProfilesErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.list_instance_profiles(
    ActionListInstanceProfilesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListInstanceProfilesRequest](amazon_iam/models/action_list_instance_profiles_request.py) \| [ActionListInstanceProfilesRequestDict](amazon_iam/models/action_list_instance_profiles_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListInstanceProfilesErrorBody](amazon_iam/errors/list_instance_profiles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInstanceProfilesErrorBody](amazon_iam/errors/list_instance_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instance_profiles_for_role(body: ActionListInstanceProfilesForRoleRequest | ActionListInstanceProfilesForRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInstanceProfilesForRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the instance profiles that have the specified associated IAM role. If there are none, the operation returns an empty list. For more information about instance profiles, go to Using instance profiles in the IAM User Guide. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.list_instance_profiles_for_role(
    ActionListInstanceProfilesForRoleRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceProfilesForRoleErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.list_instance_profiles_for_role(
    ActionListInstanceProfilesForRoleRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceProfilesForRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListInstanceProfilesForRoleRequest](amazon_iam/models/action_list_instance_profiles_for_role_request.py) \| [ActionListInstanceProfilesForRoleRequestDict](amazon_iam/models/action_list_instance_profiles_for_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListInstanceProfilesForRoleErrorBody](amazon_iam/errors/list_instance_profiles_for_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInstanceProfilesForRoleErrorBody](amazon_iam/errors/list_instance_profiles_for_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_instance_profile(body: ActionTagInstanceProfileRequest | ActionTagInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an IAM instance profile. If a tag with the same key name already exists, then that tag is overwritten with the new value. Each tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only an IAM instance profile that has a specified tag attached. For examples of policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide. Amazon Web Services always interprets the tag Value as a single string. If you need to store an array, y

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.tag_instance_profile(
    ActionTagInstanceProfileRequest(
        instance_profile_name="some example string",
        tags=[TagModel(key="some example string", value="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.tag_instance_profile(
    ActionTagInstanceProfileRequest(
        instance_profile_name="some example string",
        tags=[TagModel(key="some example string", value="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTagInstanceProfileRequest](amazon_iam/models/action_tag_instance_profile_request.py) \| [ActionTagInstanceProfileRequestDict](amazon_iam/models/action_tag_instance_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [TagInstanceProfileErrorBody](amazon_iam/errors/tag_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagInstanceProfileErrorBody](amazon_iam/errors/tag_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_instance_profile(body: ActionUntagInstanceProfileRequest | ActionUntagInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the IAM instance profile. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instance_profile_api.with_raw_response.untag_instance_profile(
    ActionUntagInstanceProfileRequest(instance_profile_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.instance_profile_api.with_raw_response.untag_instance_profile(
    ActionUntagInstanceProfileRequest(instance_profile_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUntagInstanceProfileRequest](amazon_iam/models/action_untag_instance_profile_request.py) \| [ActionUntagInstanceProfileRequestDict](amazon_iam/models/action_untag_instance_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UntagInstanceProfileErrorBody](amazon_iam/errors/untag_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagInstanceProfileErrorBody](amazon_iam/errors/untag_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LoginProfileApi

> Source: [LoginProfileApi](amazon_iam/apis/login_profile_api.py)

<details>
<summary><code>def create_login_profile(body: ActionCreateLoginProfileRequest | ActionCreateLoginProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLoginProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a password for the specified IAM user. A password allows an IAM user to access Amazon Web Services services through the Amazon Web Services Management Console. You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to create a password for any IAM user. Use ChangePassword to update your own existing password in the My Security Credentials page in the Amazon Web Services Management Console. For more information about managing passwords, see Managing passwords in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.login_profile_api.with_raw_response.create_login_profile(ActionCreateLoginProfileRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoginProfileErrorBody
```

**Async**

```python
result = await async_client.login_profile_api.with_raw_response.create_login_profile(ActionCreateLoginProfileRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoginProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateLoginProfileRequest](amazon_iam/models/action_create_login_profile_request.py) \| [ActionCreateLoginProfileRequestDict](amazon_iam/models/action_create_login_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateLoginProfileErrorBody](amazon_iam/errors/create_login_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLoginProfileErrorBody](amazon_iam/errors/create_login_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_login_profile(body: ActionDeleteLoginProfileRequest | ActionDeleteLoginProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLoginProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the password for the specified IAM user or root user, For more information, see Managing passwords for IAM users. You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to delete a password for any IAM user. You can use ChangePassword to update, but not delete, your own password in the My Security Credentials page in the Amazon Web Services Management Console. Deleting a user's password does not prevent a user from accessing Amazon Web Services through the command line interface or the API. To prevent all user access, you must also either make any access keys inactive or delete them. For more information about making keys inactive or deleting them, see UpdateAccessKey and DeleteAccessKey.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.login_profile_api.with_raw_response.delete_login_profile(ActionDeleteLoginProfileRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoginProfileErrorBody
```

**Async**

```python
result = await async_client.login_profile_api.with_raw_response.delete_login_profile(ActionDeleteLoginProfileRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoginProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteLoginProfileRequest](amazon_iam/models/action_delete_login_profile_request.py) \| [ActionDeleteLoginProfileRequestDict](amazon_iam/models/action_delete_login_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteLoginProfileErrorBody](amazon_iam/errors/delete_login_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLoginProfileErrorBody](amazon_iam/errors/delete_login_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_login_profile(body: ActionGetLoginProfileRequest | ActionGetLoginProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLoginProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the user name for the specified IAM user. A login profile is created when you create a password for the user to access the Amazon Web Services Management Console. If the user does not exist or does not have a password, the operation returns a 404 (NoSuchEntity) error. If you create an IAM user with access to the console, the CreateDate reflects the date you created the initial password for the user. If you create an IAM user with programmatic access, and then later add a password for the user to access the Amazon Web Services Management Console, the CreateDate reflects the initial password creation date. A user with programmatic access does not have a login profile unless you create a password for the user to access the Amazon Web Services Management Console.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.login_profile_api.with_raw_response.get_login_profile(ActionGetLoginProfileRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoginProfileErrorBody
```

**Async**

```python
result = await async_client.login_profile_api.with_raw_response.get_login_profile(ActionGetLoginProfileRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoginProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetLoginProfileRequest](amazon_iam/models/action_get_login_profile_request.py) \| [ActionGetLoginProfileRequestDict](amazon_iam/models/action_get_login_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetLoginProfileErrorBody](amazon_iam/errors/get_login_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLoginProfileErrorBody](amazon_iam/errors/get_login_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_login_profile(body: ActionUpdateLoginProfileRequest | ActionUpdateLoginProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLoginProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the password for the specified IAM user. You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to change the password for any IAM user. Use ChangePassword to change your own password in the My Security Credentials page in the Amazon Web Services Management Console. For more information about modifying passwords, see Managing passwords in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.login_profile_api.with_raw_response.update_login_profile(
    ActionUpdateLoginProfileRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoginProfileErrorBody
```

**Async**

```python
result = await async_client.login_profile_api.with_raw_response.update_login_profile(
    ActionUpdateLoginProfileRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoginProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateLoginProfileRequest](amazon_iam/models/action_update_login_profile_request.py) \| [ActionUpdateLoginProfileRequestDict](amazon_iam/models/action_update_login_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateLoginProfileErrorBody](amazon_iam/errors/update_login_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLoginProfileErrorBody](amazon_iam/errors/update_login_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MfaDeviceApi

> Source: [MfaDeviceApi](amazon_iam/apis/mfa_device_api.py)

<details>
<summary><code>def enable_mfa_device(body: ActionEnableMfaDeviceRequest | ActionEnableMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableMfaDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the specified MFA device and associates it with the specified IAM user. When enabled, the MFA device is required for every subsequent login by the IAM user associated with the device.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mfa_device_api.with_raw_response.enable_mfa_device(
    ActionEnableMfaDeviceRequest(
        user_name="some example string",
        serial_number="some example string",
        authentication_code1="some example string",
        authentication_code2="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableMfaDeviceErrorBody
```

**Async**

```python
result = await async_client.mfa_device_api.with_raw_response.enable_mfa_device(
    ActionEnableMfaDeviceRequest(
        user_name="some example string",
        serial_number="some example string",
        authentication_code1="some example string",
        authentication_code2="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableMfaDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionEnableMfaDeviceRequest](amazon_iam/models/action_enable_mfa_device_request.py) \| [ActionEnableMfaDeviceRequestDict](amazon_iam/models/action_enable_mfa_device_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [EnableMfaDeviceErrorBody](amazon_iam/errors/enable_mfa_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableMfaDeviceErrorBody](amazon_iam/errors/enable_mfa_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_mfa_device(body: ActionGetMfaDeviceRequest | ActionGetMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetMfaDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an MFA device for a specified user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mfa_device_api.with_raw_response.get_mfa_device(
    ActionGetMfaDeviceRequest(serial_number="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMfaDeviceErrorBody
```

**Async**

```python
result = await async_client.mfa_device_api.with_raw_response.get_mfa_device(
    ActionGetMfaDeviceRequest(serial_number="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMfaDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetMfaDeviceRequest](amazon_iam/models/action_get_mfa_device_request.py) \| [ActionGetMfaDeviceRequestDict](amazon_iam/models/action_get_mfa_device_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetMfaDeviceErrorBody](amazon_iam/errors/get_mfa_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetMfaDeviceErrorBody](amazon_iam/errors/get_mfa_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_mfa_devices(body: ActionListMfaDevicesRequest | ActionListMfaDevicesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListMfaDevicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the MFA devices for an IAM user. If the request includes a IAM user name, then this operation lists all the MFA devices associated with the specified user. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID signing the request for this operation. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mfa_device_api.with_raw_response.list_mfa_devices(ActionListMfaDevicesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMfaDevicesErrorBody
```

**Async**

```python
result = await async_client.mfa_device_api.with_raw_response.list_mfa_devices(ActionListMfaDevicesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMfaDevicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListMfaDevicesRequest](amazon_iam/models/action_list_mfa_devices_request.py) \| [ActionListMfaDevicesRequestDict](amazon_iam/models/action_list_mfa_devices_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListMfaDevicesErrorBody](amazon_iam/errors/list_mfa_devices_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListMfaDevicesErrorBody](amazon_iam/errors/list_mfa_devices_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_mfa_device(body: ActionTagMfaDeviceRequest | ActionTagMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagMfaDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an IAM virtual multi-factor authentication (MFA) device. If a tag with the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only an IAM virtual MFA device that has a specified tag attached. For examples of policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide. Amazon Web Services always interprets the tag Value as a single string. I

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mfa_device_api.with_raw_response.tag_mfa_device(
    ActionTagMfaDeviceRequest(
        serial_number="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagMfaDeviceErrorBody
```

**Async**

```python
result = await async_client.mfa_device_api.with_raw_response.tag_mfa_device(
    ActionTagMfaDeviceRequest(
        serial_number="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagMfaDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTagMfaDeviceRequest](amazon_iam/models/action_tag_mfa_device_request.py) \| [ActionTagMfaDeviceRequestDict](amazon_iam/models/action_tag_mfa_device_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [TagMfaDeviceErrorBody](amazon_iam/errors/tag_mfa_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagMfaDeviceErrorBody](amazon_iam/errors/tag_mfa_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_mfa_device(body: ActionUntagMfaDeviceRequest | ActionUntagMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagMfaDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the IAM virtual multi-factor authentication (MFA) device. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mfa_device_api.with_raw_response.untag_mfa_device(
    ActionUntagMfaDeviceRequest(serial_number="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagMfaDeviceErrorBody
```

**Async**

```python
result = await async_client.mfa_device_api.with_raw_response.untag_mfa_device(
    ActionUntagMfaDeviceRequest(serial_number="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagMfaDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUntagMfaDeviceRequest](amazon_iam/models/action_untag_mfa_device_request.py) \| [ActionUntagMfaDeviceRequestDict](amazon_iam/models/action_untag_mfa_device_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UntagMfaDeviceErrorBody](amazon_iam/errors/untag_mfa_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagMfaDeviceErrorBody](amazon_iam/errors/untag_mfa_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## OpenIdConnectProvider

> Source: [OpenIdConnectProvider](amazon_iam/apis/open_id_connect_provider.py)

<details>
<summary><code>def create_open_id_connect_provider(body: ActionCreateOpenIdConnectProviderRequest | ActionCreateOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateOpenIdConnectProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IAM entity to describe an identity provider (IdP) that supports OpenID Connect (OIDC). The OIDC provider that you create with this operation can be used as a principal in a role's trust policy. Such a policy establishes a trust relationship between Amazon Web Services and the OIDC provider. If you are using an OIDC identity provider from Google, Facebook, or Amazon Cognito, you don't need to create a separate IAM identity provider. These OIDC identity providers are already built-in to Amazon Web Services and are available for your use. Instead, you can move directly to creating new roles using your identity provider. To learn more, see Creating a role for web identity or OpenID connect federation in the IAM User Guide. When you create the IAM OIDC provider, you specify the following: The URL of the OIDC identity provider (IdP) to trust A list of client IDs (also known as audiences) that identify the application or applications allowed to authenticate using the OIDC provider A list of tags that are attached to the specified IAM OIDC provider A list of thumbprints of one or more server certificates that the IdP uses You get all of this information from the OIDC IdP you wan

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_id_connect_provider.with_raw_response.create_open_id_connect_provider(
    ActionCreateOpenIdConnectProviderRequest(url="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOpenIdConnectProviderErrorBody
```

**Async**

```python
result = await async_client.open_id_connect_provider.with_raw_response.create_open_id_connect_provider(
    ActionCreateOpenIdConnectProviderRequest(url="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOpenIdConnectProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateOpenIdConnectProviderRequest](amazon_iam/models/action_create_open_id_connect_provider_request.py) \| [ActionCreateOpenIdConnectProviderRequestDict](amazon_iam/models/action_create_open_id_connect_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateOpenIdConnectProviderErrorBody](amazon_iam/errors/create_open_id_connect_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateOpenIdConnectProviderErrorBody](amazon_iam/errors/create_open_id_connect_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_open_id_connect_provider(body: ActionDeleteOpenIdConnectProviderRequest | ActionDeleteOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteOpenIdConnectProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an OpenID Connect identity provider (IdP) resource object in IAM. Deleting an IAM OIDC provider resource does not update any roles that reference the provider as a principal in their trust policies. Any attempt to assume a role that references a deleted provider fails. This operation is idempotent; it does not fail or return an error if you call the operation for a provider that does not exist.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_id_connect_provider.with_raw_response.delete_open_id_connect_provider(
    ActionDeleteOpenIdConnectProviderRequest(open_id_connect_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOpenIdConnectProviderErrorBody
```

**Async**

```python
result = await async_client.open_id_connect_provider.with_raw_response.delete_open_id_connect_provider(
    ActionDeleteOpenIdConnectProviderRequest(open_id_connect_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOpenIdConnectProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteOpenIdConnectProviderRequest](amazon_iam/models/action_delete_open_id_connect_provider_request.py) \| [ActionDeleteOpenIdConnectProviderRequestDict](amazon_iam/models/action_delete_open_id_connect_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteOpenIdConnectProviderErrorBody](amazon_iam/errors/delete_open_id_connect_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteOpenIdConnectProviderErrorBody](amazon_iam/errors/delete_open_id_connect_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_open_id_connect_provider(body: ActionGetOpenIdConnectProviderRequest | ActionGetOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOpenIdConnectProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified OpenID Connect (OIDC) provider resource object in IAM.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_id_connect_provider.with_raw_response.get_open_id_connect_provider(
    ActionGetOpenIdConnectProviderRequest(open_id_connect_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOpenIdConnectProviderErrorBody
```

**Async**

```python
result = await async_client.open_id_connect_provider.with_raw_response.get_open_id_connect_provider(
    ActionGetOpenIdConnectProviderRequest(open_id_connect_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOpenIdConnectProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetOpenIdConnectProviderRequest](amazon_iam/models/action_get_open_id_connect_provider_request.py) \| [ActionGetOpenIdConnectProviderRequestDict](amazon_iam/models/action_get_open_id_connect_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetOpenIdConnectProviderErrorBody](amazon_iam/errors/get_open_id_connect_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOpenIdConnectProviderErrorBody](amazon_iam/errors/get_open_id_connect_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_open_id_connect_providers(body: ActionListOpenIdConnectProvidersRequest | ActionListOpenIdConnectProvidersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListOpenIdConnectProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about the IAM OpenID Connect (OIDC) provider resource objects defined in the Amazon Web Services account. IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for an OIDC provider, see GetOpenIDConnectProvider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_id_connect_provider.with_raw_response.list_open_id_connect_providers(
    ActionListOpenIdConnectProvidersRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOpenIdConnectProvidersErrorBody
```

**Async**

```python
result = await async_client.open_id_connect_provider.with_raw_response.list_open_id_connect_providers(
    ActionListOpenIdConnectProvidersRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOpenIdConnectProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListOpenIdConnectProvidersRequest](amazon_iam/models/action_list_open_id_connect_providers_request.py) \| [ActionListOpenIdConnectProvidersRequestDict](amazon_iam/models/action_list_open_id_connect_providers_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListOpenIdConnectProvidersErrorBody](amazon_iam/errors/list_open_id_connect_providers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListOpenIdConnectProvidersErrorBody](amazon_iam/errors/list_open_id_connect_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_open_id_connect_provider(body: ActionTagOpenIdConnectProviderRequest | ActionTagOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagOpenIdConnectProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an OpenID Connect (OIDC)-compatible identity provider. For more information about these providers, see About web identity federation. If a tag with the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict access to only an OIDC provider that has a specified tag attached. For examples of policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide. A

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_id_connect_provider.with_raw_response.tag_open_id_connect_provider(
    ActionTagOpenIdConnectProviderRequest(
        open_id_connect_provider_arn="some example string",
        tags=[TagModel(key="some example string", value="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagOpenIdConnectProviderErrorBody
```

**Async**

```python
result = await async_client.open_id_connect_provider.with_raw_response.tag_open_id_connect_provider(
    ActionTagOpenIdConnectProviderRequest(
        open_id_connect_provider_arn="some example string",
        tags=[TagModel(key="some example string", value="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagOpenIdConnectProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTagOpenIdConnectProviderRequest](amazon_iam/models/action_tag_open_id_connect_provider_request.py) \| [ActionTagOpenIdConnectProviderRequestDict](amazon_iam/models/action_tag_open_id_connect_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [TagOpenIdConnectProviderErrorBody](amazon_iam/errors/tag_open_id_connect_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagOpenIdConnectProviderErrorBody](amazon_iam/errors/tag_open_id_connect_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_open_id_connect_provider(body: ActionUntagOpenIdConnectProviderRequest | ActionUntagOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagOpenIdConnectProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the specified OpenID Connect (OIDC)-compatible identity provider in IAM. For more information about OIDC providers, see About web identity federation. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_id_connect_provider.with_raw_response.untag_open_id_connect_provider(
    ActionUntagOpenIdConnectProviderRequest(
        open_id_connect_provider_arn="some example string", tag_keys=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagOpenIdConnectProviderErrorBody
```

**Async**

```python
result = await async_client.open_id_connect_provider.with_raw_response.untag_open_id_connect_provider(
    ActionUntagOpenIdConnectProviderRequest(
        open_id_connect_provider_arn="some example string", tag_keys=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagOpenIdConnectProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUntagOpenIdConnectProviderRequest](amazon_iam/models/action_untag_open_id_connect_provider_request.py) \| [ActionUntagOpenIdConnectProviderRequestDict](amazon_iam/models/action_untag_open_id_connect_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UntagOpenIdConnectProviderErrorBody](amazon_iam/errors/untag_open_id_connect_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagOpenIdConnectProviderErrorBody](amazon_iam/errors/untag_open_id_connect_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_iam/apis/operations.py)

<details>
<summary><code>def acquire_role(body: ActionAcquireRoleRequest | ActionAcquireRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AcquireRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IAM role from the specified role template. The new role takes its configuration—including its name, path, trust policy, inline and managed policies, permissions boundary, tags, and maximum session duration—from the role template version that you specify. For more information about roles, see IAM roles in the IAM User Guide. If the template version defines parameters, use the ReplacementValues parameter to supply the values that the service substitutes into the role during creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.acquire_role(ActionAcquireRoleRequest(template_arn="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcquireRoleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.acquire_role(
    ActionAcquireRoleRequest(template_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcquireRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAcquireRoleRequest](amazon_iam/models/action_acquire_role_request.py) \| [ActionAcquireRoleRequestDict](amazon_iam/models/action_acquire_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AcquireRoleErrorBody](amazon_iam/errors/acquire_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AcquireRoleErrorBody](amazon_iam/errors/acquire_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_client_id_to_open_id_connect_provider(body: ActionAddClientIdToOpenIdConnectProviderRequest | ActionAddClientIdToOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddClientIdToOpenIdConnectProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a new client ID (also known as audience) to the list of client IDs already registered for the specified IAM OpenID Connect (OIDC) provider resource. This operation is idempotent; it does not fail or return an error if you add an existing client ID to the provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.add_client_id_to_open_id_connect_provider(
    ActionAddClientIdToOpenIdConnectProviderRequest(
        open_id_connect_provider_arn="some example string", client_id="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddClientIdToOpenIdConnectProviderErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.add_client_id_to_open_id_connect_provider(
    ActionAddClientIdToOpenIdConnectProviderRequest(
        open_id_connect_provider_arn="some example string", client_id="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddClientIdToOpenIdConnectProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddClientIdToOpenIdConnectProviderRequest](amazon_iam/models/action_add_client_id_to_open_id_connect_provider_request.py) \| [ActionAddClientIdToOpenIdConnectProviderRequestDict](amazon_iam/models/action_add_client_id_to_open_id_connect_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AddClientIdToOpenIdConnectProviderErrorBody](amazon_iam/errors/add_client_id_to_open_id_connect_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddClientIdToOpenIdConnectProviderErrorBody](amazon_iam/errors/add_client_id_to_open_id_connect_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_role(body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssumeRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a set of temporary security credentials that you can use to access Amazon Web Services resources. These temporary credentials consist of an access key ID, a secret access key, and a security token. Typically, you use AssumeRole within your account or for cross-account access. For a comparison of AssumeRole with other API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User Guide. Permissions The temporary security credentials created by AssumeRole can be used to make API calls to any Amazon Web Services service with the following exception: You cannot call the Amazon Web Services STS GetFederationToken or GetSessionToken API operations. (Optional) You can pass inline or managed session policies to this operation. You can pass a single JSON policy document to use as an inline session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. Passing policies to this operation returns new temporary credentials. The resulting session's

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.assume_role(
    ActionAssumeRoleRequest(role_arn="some example string", role_session_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRoleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.assume_role(
    ActionAssumeRoleRequest(role_arn="some example string", role_session_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAssumeRoleRequest](amazon_iam/models/action_assume_role_request.py) \| [ActionAssumeRoleRequestDict](amazon_iam/models/action_assume_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AssumeRoleErrorBody](amazon_iam/errors/assume_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssumeRoleErrorBody](amazon_iam/errors/assume_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_role_with_saml(body: ActionAssumeRoleWithSamlRequest | ActionAssumeRoleWithSamlRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssumeRoleWithSamlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a set of temporary security credentials for users who have been authenticated via a SAML authentication response. This operation provides a mechanism for tying an enterprise identity store or directory to role-based Amazon Web Services access without user-specific credentials or configuration. For a comparison of AssumeRoleWithSAML with the other API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User Guide. The temporary security credentials returned by this operation consist of an access key ID, a secret access key, and a security token. Applications can use these temporary security credentials to sign calls to Amazon Web Services services. AssumeRoleWithSAML will not work on IAM Identity Center managed roles. These roles' names start with AWSReservedSSO_. Session Duration By default, the temporary security credentials created by AssumeRoleWithSAML last for one hour. However, you can use the optional DurationSeconds parameter to specify the duration of your session. Your role session lasts for the duration that you specify, or until the time specified in the SAML authentication response's

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.assume_role_with_saml(
    ActionAssumeRoleWithSamlRequest(
        role_arn="some example string", principal_arn="some example string", saml_assertion="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRoleWithSamlErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.assume_role_with_saml(
    ActionAssumeRoleWithSamlRequest(
        role_arn="some example string", principal_arn="some example string", saml_assertion="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRoleWithSamlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAssumeRoleWithSamlRequest](amazon_iam/models/action_assume_role_with_saml_request.py) \| [ActionAssumeRoleWithSamlRequestDict](amazon_iam/models/action_assume_role_with_saml_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AssumeRoleWithSamlErrorBody](amazon_iam/errors/assume_role_with_saml_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssumeRoleWithSamlErrorBody](amazon_iam/errors/assume_role_with_saml_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_role_with_web_identity(body: ActionAssumeRoleWithWebIdentityRequest | ActionAssumeRoleWithWebIdentityRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssumeRoleWithWebIdentityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a set of temporary security credentials for users who have been authenticated in a mobile or web application with a web identity provider. Example providers include the OAuth 2.0 providers Login with Amazon and Facebook, or any OpenID Connect-compatible identity provider such as Google or Amazon Cognito federated identities. For mobile applications, we recommend that you use Amazon Cognito. You can use Amazon Cognito with the Amazon Web Services SDK for iOS Developer Guide and the Amazon Web Services SDK for Android Developer Guide to uniquely identify a user. You can also supply the user with a consistent identity throughout the lifetime of an application. To learn more about Amazon Cognito, see Amazon Cognito identity pools in Amazon Cognito Developer Guide. Calling AssumeRoleWithWebIdentity does not require the use of Amazon Web Services security credentials. Therefore, you can distribute an application (for example, on mobile devices) that requests temporary security credentials without including long-term Amazon Web Services credentials in the application. You also don't need to deploy server-based proxy services that use long-term Amazon Web Services credentials. Inst

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.assume_role_with_web_identity(
    ActionAssumeRoleWithWebIdentityRequest(
        role_arn="some example string",
        role_session_name="some example string",
        web_identity_token="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRoleWithWebIdentityErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.assume_role_with_web_identity(
    ActionAssumeRoleWithWebIdentityRequest(
        role_arn="some example string",
        role_session_name="some example string",
        web_identity_token="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRoleWithWebIdentityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAssumeRoleWithWebIdentityRequest](amazon_iam/models/action_assume_role_with_web_identity_request.py) \| [ActionAssumeRoleWithWebIdentityRequestDict](amazon_iam/models/action_assume_role_with_web_identity_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AssumeRoleWithWebIdentityErrorBody](amazon_iam/errors/assume_role_with_web_identity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssumeRoleWithWebIdentityErrorBody](amazon_iam/errors/assume_role_with_web_identity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_root(body: ActionAssumeRootRequest | ActionAssumeRootRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssumeRootErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a set of short term credentials you can use to perform privileged tasks on a member account in your organization. You must use credentials from an Organizations management account or a delegated administrator account for IAM to call AssumeRoot. You cannot use root user credentials to make this call. Before you can launch a privileged session, you must have centralized root access in your organization. For steps to enable this feature, see Centralize root access for member accounts in the IAM User Guide. The STS global endpoint is not supported for AssumeRoot. You must send this request to a Regional STS endpoint. For more information, see Endpoints. You can track AssumeRoot in CloudTrail logs to determine what actions were performed in a session. For more information, see Track privileged tasks in CloudTrail in the IAM User Guide. When granting access to privileged tasks you should only grant the necessary permissions required to perform that task. For more information, see Security best practices in IAM. In addition, you can use service control policies (SCPs) to manage and limit permissions in your organization. See General examples in the Organizations User Guide for mor

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.assume_root(
    ActionAssumeRootRequest(target_principal="some example string", task_policy_arn=PolicyDescriptorType())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRootErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.assume_root(
    ActionAssumeRootRequest(target_principal="some example string", task_policy_arn=PolicyDescriptorType())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRootErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAssumeRootRequest](amazon_iam/models/action_assume_root_request.py) \| [ActionAssumeRootRequestDict](amazon_iam/models/action_assume_root_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AssumeRootErrorBody](amazon_iam/errors/assume_root_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssumeRootErrorBody](amazon_iam/errors/assume_root_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def change_password(body: ActionChangePasswordRequest | ActionChangePasswordRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ChangePasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the password of the IAM user who is calling this operation. This operation can be performed using the CLI, the Amazon Web Services API, or the My Security Credentials page in the Amazon Web Services Management Console. The Amazon Web Services account root user password is not affected by this operation. Use UpdateLoginProfile to use the CLI, the Amazon Web Services API, or the Users page in the IAM console to change the password for any IAM user. For more information about modifying passwords, see Managing passwords in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.change_password(
    ActionChangePasswordRequest(old_password="some example string", new_password="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChangePasswordErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.change_password(
    ActionChangePasswordRequest(old_password="some example string", new_password="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChangePasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionChangePasswordRequest](amazon_iam/models/action_change_password_request.py) \| [ActionChangePasswordRequestDict](amazon_iam/models/action_change_password_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ChangePasswordErrorBody](amazon_iam/errors/change_password_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ChangePasswordErrorBody](amazon_iam/errors/change_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_account_alias(body: ActionCreateAccountAliasRequest | ActionCreateAccountAliasRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAccountAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an alias for your Amazon Web Services account. For information about using an Amazon Web Services account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web Services Sign-In User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_account_alias(
    ActionCreateAccountAliasRequest(account_alias="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccountAliasErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_account_alias(
    ActionCreateAccountAliasRequest(account_alias="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccountAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateAccountAliasRequest](amazon_iam/models/action_create_account_alias_request.py) \| [ActionCreateAccountAliasRequestDict](amazon_iam/models/action_create_account_alias_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateAccountAliasErrorBody](amazon_iam/errors/create_account_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAccountAliasErrorBody](amazon_iam/errors/create_account_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_profile(*, body: ProfilesRequest | ProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ProfileDetailResponse, CreateProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_profile()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProfileErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_profile()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ProfilesRequest](amazon_iam/models/profiles_request.py) \| [ProfilesRequestDict](amazon_iam/models/profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py), [CreateProfileErrorBody](amazon_iam/errors/create_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProfileErrorBody](amazon_iam/errors/create_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_service_linked_role(body: ActionCreateServiceLinkedRoleRequest | ActionCreateServiceLinkedRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateServiceLinkedRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IAM role that is linked to a specific Amazon Web Services service. The service controls the attached policies and when the role can be deleted. This helps ensure that the service is not broken by an unexpectedly changed or deleted role, which could put your Amazon Web Services resources into an unknown state. Allowing the service to control the role helps improve service stability and proper cleanup when a service and its role are no longer needed. For more information, see Using service-linked roles in the IAM User Guide. To attach a policy to this service-linked role, you must make the request using the Amazon Web Services service that depends on this role.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_service_linked_role(
    ActionCreateServiceLinkedRoleRequest(aws_service_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceLinkedRoleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_service_linked_role(
    ActionCreateServiceLinkedRoleRequest(aws_service_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceLinkedRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateServiceLinkedRoleRequest](amazon_iam/models/action_create_service_linked_role_request.py) \| [ActionCreateServiceLinkedRoleRequestDict](amazon_iam/models/action_create_service_linked_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateServiceLinkedRoleErrorBody](amazon_iam/errors/create_service_linked_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateServiceLinkedRoleErrorBody](amazon_iam/errors/create_service_linked_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_trust_anchor(*, body: TrustanchorsRequest | TrustanchorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustAnchorDetailResponse, CreateTrustAnchorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials. Required permissions: rolesanywhere:CreateTrustAnchor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_trust_anchor()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustAnchorErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_trust_anchor()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustAnchorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TrustanchorsRequest](amazon_iam/models/trustanchors_request.py) \| [TrustanchorsRequestDict](amazon_iam/models/trustanchors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py), [CreateTrustAnchorErrorBody](amazon_iam/errors/create_trust_anchor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTrustAnchorErrorBody](amazon_iam/errors/create_trust_anchor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deactivate_mfa_device(body: ActionDeactivateMfaDeviceRequest | ActionDeactivateMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeactivateMfaDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates the specified MFA device and removes it from association with the user name for which it was originally enabled. For more information about creating and working with virtual MFA devices, see Enabling a virtual multi-factor authentication (MFA) device in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deactivate_mfa_device(
    ActionDeactivateMfaDeviceRequest(serial_number="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivateMfaDeviceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deactivate_mfa_device(
    ActionDeactivateMfaDeviceRequest(serial_number="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivateMfaDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeactivateMfaDeviceRequest](amazon_iam/models/action_deactivate_mfa_device_request.py) \| [ActionDeactivateMfaDeviceRequestDict](amazon_iam/models/action_deactivate_mfa_device_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeactivateMfaDeviceErrorBody](amazon_iam/errors/deactivate_mfa_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeactivateMfaDeviceErrorBody](amazon_iam/errors/deactivate_mfa_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def decode_authorization_message(body: ActionDecodeAuthorizationMessageRequest | ActionDecodeAuthorizationMessageRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DecodeAuthorizationMessageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Decodes additional information about the authorization status of a request from an encoded message returned in response to an Amazon Web Services request. For example, if a user is not authorized to perform an operation that he or she has requested, the request returns a Client.UnauthorizedOperation response (an HTTP 403 response). Some Amazon Web Services operations additionally return an encoded message that can provide details about this authorization failure. Only certain Amazon Web Services operations return an encoded authorization message. The documentation for an individual operation indicates whether that operation returns an encoded message in addition to returning an HTTP code. The message is encoded because the details of the authorization status can contain privileged information that the user who requested the operation should not see. To decode an authorization status message, a user must be granted permissions through an IAM policy to request the DecodeAuthorizationMessage (sts:DecodeAuthorizationMessage) action. The decoded message includes the following type of information: Whether the request was denied due to an explicit deny or due to the absence of an explicit

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.decode_authorization_message(
    ActionDecodeAuthorizationMessageRequest(encoded_message="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecodeAuthorizationMessageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.decode_authorization_message(
    ActionDecodeAuthorizationMessageRequest(encoded_message="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecodeAuthorizationMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDecodeAuthorizationMessageRequest](amazon_iam/models/action_decode_authorization_message_request.py) \| [ActionDecodeAuthorizationMessageRequestDict](amazon_iam/models/action_decode_authorization_message_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DecodeAuthorizationMessageErrorBody](amazon_iam/errors/decode_authorization_message_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DecodeAuthorizationMessageErrorBody](amazon_iam/errors/decode_authorization_message_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_account_alias(body: ActionDeleteAccountAliasRequest | ActionDeleteAccountAliasRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccountAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified Amazon Web Services account alias. For information about using an Amazon Web Services account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the Amazon Web Services Sign-In User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_account_alias(
    ActionDeleteAccountAliasRequest(account_alias="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountAliasErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_account_alias(
    ActionDeleteAccountAliasRequest(account_alias="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteAccountAliasRequest](amazon_iam/models/action_delete_account_alias_request.py) \| [ActionDeleteAccountAliasRequestDict](amazon_iam/models/action_delete_account_alias_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteAccountAliasErrorBody](amazon_iam/errors/delete_account_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccountAliasErrorBody](amazon_iam/errors/delete_account_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_attribute_mapping(profile_id: str, certificate_field: str, *, specifiers: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteAttributeMappingResponse, DeleteAttributeMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an entry from the attribute mapping rules enforced by a given profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_attribute_mapping("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAttributeMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAttributeMappingErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_attribute_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAttributeMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAttributeMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | The unique identifier of the profile. |
| <code>certificate_field</code> | <code>str</code> | Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates. |
| <code>specifiers</code> | <code>list&#91;str&#93; \| None</code> | A list of specifiers of a certificate field; for example, CN, OU, UID from a Subject.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[DeleteAttributeMappingResponse](amazon_iam/models/delete_attribute_mapping_response.py), [DeleteAttributeMappingErrorBody](amazon_iam/errors/delete_attribute_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteAttributeMappingResponse](amazon_iam/models/delete_attribute_mapping_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAttributeMappingErrorBody](amazon_iam/errors/delete_attribute_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_role_permissions_boundary(body: ActionDeleteRolePermissionsBoundaryRequest | ActionDeleteRolePermissionsBoundaryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRolePermissionsBoundaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the permissions boundary for the specified IAM role. You cannot set the boundary for a service-linked role. Deleting the permissions boundary for a role might increase its permissions. For example, it might allow anyone who assumes the role to perform all the actions granted in its permissions policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_role_permissions_boundary(
    ActionDeleteRolePermissionsBoundaryRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRolePermissionsBoundaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_role_permissions_boundary(
    ActionDeleteRolePermissionsBoundaryRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRolePermissionsBoundaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteRolePermissionsBoundaryRequest](amazon_iam/models/action_delete_role_permissions_boundary_request.py) \| [ActionDeleteRolePermissionsBoundaryRequestDict](amazon_iam/models/action_delete_role_permissions_boundary_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteRolePermissionsBoundaryErrorBody](amazon_iam/errors/delete_role_permissions_boundary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRolePermissionsBoundaryErrorBody](amazon_iam/errors/delete_role_permissions_boundary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_service_linked_role(body: ActionDeleteServiceLinkedRoleRequest | ActionDeleteServiceLinkedRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServiceLinkedRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits a service-linked role deletion request and returns a DeletionTaskId, which you can use to check the status of the deletion. Before you call this operation, confirm that the role has no active sessions and that any resources used by the role in the linked service are deleted. If you call this operation more than once for the same service-linked role and an earlier deletion task is not complete, then the DeletionTaskId of the earlier request is returned. If you submit a deletion request for a service-linked role whose linked service is still accessing a resource, then the deletion task fails. If it fails, the GetServiceLinkedRoleDeletionStatus operation returns the reason for the failure, usually including the resources that must be deleted. To delete the service-linked role, you must first remove those resources from the linked service and then submit the deletion request again. Resources are specific to the service that is linked to the role. For more information about removing resources from a service, see the Amazon Web Services documentation for your service. For more information about service-linked roles, see Roles terms and concepts: Amazon Web Services service-linked

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_service_linked_role(
    ActionDeleteServiceLinkedRoleRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceLinkedRoleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_service_linked_role(
    ActionDeleteServiceLinkedRoleRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceLinkedRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteServiceLinkedRoleRequest](amazon_iam/models/action_delete_service_linked_role_request.py) \| [ActionDeleteServiceLinkedRoleRequestDict](amazon_iam/models/action_delete_service_linked_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteServiceLinkedRoleErrorBody](amazon_iam/errors/delete_service_linked_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServiceLinkedRoleErrorBody](amazon_iam/errors/delete_service_linked_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_permissions_boundary(body: ActionDeleteUserPermissionsBoundaryRequest | ActionDeleteUserPermissionsBoundaryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserPermissionsBoundaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the permissions boundary for the specified IAM user. Deleting the permissions boundary for a user might increase its permissions by allowing the user to perform all the actions granted in its permissions policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_user_permissions_boundary(
    ActionDeleteUserPermissionsBoundaryRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPermissionsBoundaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_user_permissions_boundary(
    ActionDeleteUserPermissionsBoundaryRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPermissionsBoundaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteUserPermissionsBoundaryRequest](amazon_iam/models/action_delete_user_permissions_boundary_request.py) \| [ActionDeleteUserPermissionsBoundaryRequestDict](amazon_iam/models/action_delete_user_permissions_boundary_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteUserPermissionsBoundaryErrorBody](amazon_iam/errors/delete_user_permissions_boundary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserPermissionsBoundaryErrorBody](amazon_iam/errors/delete_user_permissions_boundary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_organizations_root_credentials_management(body: ActionDisableOrganizationsRootCredentialsManagementRequest | ActionDisableOrganizationsRootCredentialsManagementRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableOrganizationsRootCredentialsManagementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the management of privileged root user credentials across member accounts in your organization. When you disable this feature, the management account and the delegated administrator for IAM can no longer manage root user credentials for member accounts in your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disable_organizations_root_credentials_management(
    ActionDisableOrganizationsRootCredentialsManagementRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationsRootCredentialsManagementErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disable_organizations_root_credentials_management(
    ActionDisableOrganizationsRootCredentialsManagementRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationsRootCredentialsManagementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDisableOrganizationsRootCredentialsManagementRequest](amazon_iam/models/action_disable_organizations_root_credentials_management_request.py) \| [ActionDisableOrganizationsRootCredentialsManagementRequestDict](amazon_iam/models/action_disable_organizations_root_credentials_management_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DisableOrganizationsRootCredentialsManagementErrorBody](amazon_iam/errors/disable_organizations_root_credentials_management_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableOrganizationsRootCredentialsManagementErrorBody](amazon_iam/errors/disable_organizations_root_credentials_management_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_organizations_root_sessions(body: ActionDisableOrganizationsRootSessionsRequest | ActionDisableOrganizationsRootSessionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableOrganizationsRootSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables root user sessions for privileged tasks across member accounts in your organization. When you disable this feature, the management account and the delegated administrator for IAM can no longer perform privileged tasks on member accounts in your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disable_organizations_root_sessions(
    ActionDisableOrganizationsRootSessionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationsRootSessionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disable_organizations_root_sessions(
    ActionDisableOrganizationsRootSessionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationsRootSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDisableOrganizationsRootSessionsRequest](amazon_iam/models/action_disable_organizations_root_sessions_request.py) \| [ActionDisableOrganizationsRootSessionsRequestDict](amazon_iam/models/action_disable_organizations_root_sessions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DisableOrganizationsRootSessionsErrorBody](amazon_iam/errors/disable_organizations_root_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableOrganizationsRootSessionsErrorBody](amazon_iam/errors/disable_organizations_root_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_outbound_web_identity_federation(body: ActionDisableOutboundWebIdentityFederationRequest | ActionDisableOutboundWebIdentityFederationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableOutboundWebIdentityFederationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the outbound identity federation feature for your Amazon Web Services account. When disabled, IAM principals in the account cannot use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for authentication with external services. This operation does not affect tokens that were issued before the feature was disabled.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disable_outbound_web_identity_federation(
    ActionDisableOutboundWebIdentityFederationRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOutboundWebIdentityFederationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disable_outbound_web_identity_federation(
    ActionDisableOutboundWebIdentityFederationRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOutboundWebIdentityFederationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDisableOutboundWebIdentityFederationRequest](amazon_iam/models/action_disable_outbound_web_identity_federation_request.py) \| [ActionDisableOutboundWebIdentityFederationRequestDict](amazon_iam/models/action_disable_outbound_web_identity_federation_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DisableOutboundWebIdentityFederationErrorBody](amazon_iam/errors/disable_outbound_web_identity_federation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableOutboundWebIdentityFederationErrorBody](amazon_iam/errors/disable_outbound_web_identity_federation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_organizations_root_credentials_management(body: ActionEnableOrganizationsRootCredentialsManagementRequest | ActionEnableOrganizationsRootCredentialsManagementRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableOrganizationsRootCredentialsManagementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the management of privileged root user credentials across member accounts in your organization. When you enable root credentials management for centralized root access, the management account and the delegated administrator for IAM can manage root user credentials for member accounts in your organization. Before you enable centralized root access, you must have an account configured with the following settings: You must manage your Amazon Web Services accounts in Organizations. Enable trusted access for Identity and Access Management in Organizations. For details, see IAM and Organizations in the Organizations User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.enable_organizations_root_credentials_management(
    ActionEnableOrganizationsRootCredentialsManagementRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationsRootCredentialsManagementErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.enable_organizations_root_credentials_management(
    ActionEnableOrganizationsRootCredentialsManagementRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationsRootCredentialsManagementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionEnableOrganizationsRootCredentialsManagementRequest](amazon_iam/models/action_enable_organizations_root_credentials_management_request.py) \| [ActionEnableOrganizationsRootCredentialsManagementRequestDict](amazon_iam/models/action_enable_organizations_root_credentials_management_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [EnableOrganizationsRootCredentialsManagementErrorBody](amazon_iam/errors/enable_organizations_root_credentials_management_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableOrganizationsRootCredentialsManagementErrorBody](amazon_iam/errors/enable_organizations_root_credentials_management_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_organizations_root_sessions(body: ActionEnableOrganizationsRootSessionsRequest | ActionEnableOrganizationsRootSessionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableOrganizationsRootSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the management account or delegated administrator to perform privileged tasks on member accounts in your organization. For more information, see Centrally manage root access for member accounts in the Identity and Access Management User Guide. Before you enable this feature, you must have an account configured with the following settings: You must manage your Amazon Web Services accounts in Organizations. Enable trusted access for Identity and Access Management in Organizations. For details, see IAM and Organizations in the Organizations User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.enable_organizations_root_sessions(
    ActionEnableOrganizationsRootSessionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationsRootSessionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.enable_organizations_root_sessions(
    ActionEnableOrganizationsRootSessionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationsRootSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionEnableOrganizationsRootSessionsRequest](amazon_iam/models/action_enable_organizations_root_sessions_request.py) \| [ActionEnableOrganizationsRootSessionsRequestDict](amazon_iam/models/action_enable_organizations_root_sessions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [EnableOrganizationsRootSessionsErrorBody](amazon_iam/errors/enable_organizations_root_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableOrganizationsRootSessionsErrorBody](amazon_iam/errors/enable_organizations_root_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_outbound_web_identity_federation(body: ActionEnableOutboundWebIdentityFederationRequest | ActionEnableOutboundWebIdentityFederationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableOutboundWebIdentityFederationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the outbound identity federation feature for your Amazon Web Services account. When enabled, IAM principals in your account can use the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for secure authentication with external services. This operation also generates a unique issuer URL for your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.enable_outbound_web_identity_federation(
    ActionEnableOutboundWebIdentityFederationRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOutboundWebIdentityFederationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.enable_outbound_web_identity_federation(
    ActionEnableOutboundWebIdentityFederationRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOutboundWebIdentityFederationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionEnableOutboundWebIdentityFederationRequest](amazon_iam/models/action_enable_outbound_web_identity_federation_request.py) \| [ActionEnableOutboundWebIdentityFederationRequestDict](amazon_iam/models/action_enable_outbound_web_identity_federation_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [EnableOutboundWebIdentityFederationErrorBody](amazon_iam/errors/enable_outbound_web_identity_federation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableOutboundWebIdentityFederationErrorBody](amazon_iam/errors/enable_outbound_web_identity_federation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_credential_report(body: ActionGenerateCredentialReportRequest | ActionGenerateCredentialReportRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateCredentialReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a credential report for the Amazon Web Services account. For more information about the credential report, see Getting credential reports in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_credential_report(ActionGenerateCredentialReportRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateCredentialReportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_credential_report(
    ActionGenerateCredentialReportRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateCredentialReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGenerateCredentialReportRequest](amazon_iam/models/action_generate_credential_report_request.py) \| [ActionGenerateCredentialReportRequestDict](amazon_iam/models/action_generate_credential_report_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GenerateCredentialReportErrorBody](amazon_iam/errors/generate_credential_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateCredentialReportErrorBody](amazon_iam/errors/generate_credential_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_organizations_access_report(body: ActionGenerateOrganizationsAccessReportRequest | ActionGenerateOrganizationsAccessReportRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateOrganizationsAccessReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a report for service last accessed data for Organizations. You can generate a report for any entities (organization root, organizational unit, or account) or policies in your organization. To call this operation, you must be signed in using your Organizations management account credentials. You can use your long-term IAM user or root user credentials, or temporary credentials from assuming an IAM role. SCPs must be enabled for your organization root. You must have the required IAM and Organizations permissions. For more information, see Refining permissions using service last accessed data in the IAM User Guide. You can generate a service last accessed data report for entities by specifying only the entity's path. This data includes a list of services that are allowed by any service control policies (SCPs) that apply to the entity. You can generate a service last accessed data report for a policy by specifying an entity's path and an optional Organizations policy ID. This data includes a list of services that are allowed by the specified SCP. For each service in both report types, the data includes the most recent account activity that the policy allows to account princip

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_organizations_access_report(
    ActionGenerateOrganizationsAccessReportRequest(entity_path="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateOrganizationsAccessReportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_organizations_access_report(
    ActionGenerateOrganizationsAccessReportRequest(entity_path="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateOrganizationsAccessReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGenerateOrganizationsAccessReportRequest](amazon_iam/models/action_generate_organizations_access_report_request.py) \| [ActionGenerateOrganizationsAccessReportRequestDict](amazon_iam/models/action_generate_organizations_access_report_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GenerateOrganizationsAccessReportErrorBody](amazon_iam/errors/generate_organizations_access_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateOrganizationsAccessReportErrorBody](amazon_iam/errors/generate_organizations_access_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_key_info(body: ActionGetAccessKeyInfoRequest | ActionGetAccessKeyInfoRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the account identifier for the specified access key ID. Access keys consist of two parts: an access key ID (for example, AKIAIOSFODNN7EXAMPLE) and a secret access key (for example, wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY). For more information about access keys, see Managing Access Keys for IAM Users in the IAM User Guide. When you pass an access key ID to this operation, it returns the ID of the Amazon Web Services account to which the keys belong. Access key IDs beginning with AKIA are long-term credentials for an IAM user or the Amazon Web Services account root user. Access key IDs beginning with ASIA are temporary credentials that are created using STS operations. If the account in the response belongs to you, you can sign in as the root user and review your root user access keys. Then, you can pull a credentials report to learn which IAM user owns the keys. To learn who requested the temporary credentials for an ASIA access key, view the STS events in your CloudTrail logs in the IAM User Guide. This operation does not indicate the state of the access key. The key might be active, inactive, or deleted. Active keys might not have permissions to perform an operation. Pro

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_access_key_info(
    ActionGetAccessKeyInfoRequest(access_key_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_access_key_info(
    ActionGetAccessKeyInfoRequest(access_key_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetAccessKeyInfoRequest](amazon_iam/models/action_get_access_key_info_request.py) \| [ActionGetAccessKeyInfoRequestDict](amazon_iam/models/action_get_access_key_info_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RawError](amazon_iam/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_iam/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_key_last_used(body: ActionGetAccessKeyLastUsedRequest | ActionGetAccessKeyLastUsedRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about when the specified access key was last used. The information includes the date and time of last use, along with the Amazon Web Services service and Region that were specified in the last request made with that key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_access_key_last_used(
    ActionGetAccessKeyLastUsedRequest(access_key_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_access_key_last_used(
    ActionGetAccessKeyLastUsedRequest(access_key_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetAccessKeyLastUsedRequest](amazon_iam/models/action_get_access_key_last_used_request.py) \| [ActionGetAccessKeyLastUsedRequestDict](amazon_iam/models/action_get_access_key_last_used_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RawError](amazon_iam/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_iam/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_authorization_details(body: ActionGetAccountAuthorizationDetailsRequest | ActionGetAccountAuthorizationDetailsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountAuthorizationDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about all IAM users, groups, roles, and policies in your Amazon Web Services account, including their relationships to one another. Use this operation to obtain a snapshot of the configuration of IAM permissions (users, groups, roles, and policies) in your account. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically. You can optionally filter the results using the Filter parameter. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_account_authorization_details(
    ActionGetAccountAuthorizationDetailsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountAuthorizationDetailsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_account_authorization_details(
    ActionGetAccountAuthorizationDetailsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountAuthorizationDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetAccountAuthorizationDetailsRequest](amazon_iam/models/action_get_account_authorization_details_request.py) \| [ActionGetAccountAuthorizationDetailsRequestDict](amazon_iam/models/action_get_account_authorization_details_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetAccountAuthorizationDetailsErrorBody](amazon_iam/errors/get_account_authorization_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountAuthorizationDetailsErrorBody](amazon_iam/errors/get_account_authorization_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_properties(body: ActionGetAccountPropertiesRequest | ActionGetAccountPropertiesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountPropertiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the account-level properties for the caller's Amazon Web Services account. Account properties are configuration settings that control account-wide IAM features such as Role Manager. The service returns properties as key-value pairs in Namespace/PropertyName format. Each namespace groups related configuration settings. Use PutAccountProperties to modify these properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_account_properties(ActionGetAccountPropertiesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountPropertiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_account_properties(ActionGetAccountPropertiesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountPropertiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetAccountPropertiesRequest](amazon_iam/models/action_get_account_properties_request.py) \| [ActionGetAccountPropertiesRequestDict](amazon_iam/models/action_get_account_properties_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetAccountPropertiesErrorBody](amazon_iam/errors/get_account_properties_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountPropertiesErrorBody](amazon_iam/errors/get_account_properties_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_summary(body: ActionGetAccountSummaryRequest | ActionGetAccountSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about IAM entity usage and IAM quotas in the Amazon Web Services account. For information about IAM quotas, see IAM and STS quotas in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_account_summary(ActionGetAccountSummaryRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountSummaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_account_summary(ActionGetAccountSummaryRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetAccountSummaryRequest](amazon_iam/models/action_get_account_summary_request.py) \| [ActionGetAccountSummaryRequestDict](amazon_iam/models/action_get_account_summary_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetAccountSummaryErrorBody](amazon_iam/errors/get_account_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountSummaryErrorBody](amazon_iam/errors/get_account_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_caller_identity(body: ActionGetCallerIdentityRequest | ActionGetCallerIdentityRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about the IAM user or role whose credentials are used to call the operation. No permissions are required to perform this operation. If an administrator attaches a policy to your identity that explicitly denies access to the sts:GetCallerIdentity action, you can still perform this operation. Permissions are not required because the same information is returned when access is denied. To view an example response, see I Am Not Authorized to Perform: iam:DeleteVirtualMFADevice in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_caller_identity(ActionGetCallerIdentityRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_caller_identity(ActionGetCallerIdentityRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetCallerIdentityRequest](amazon_iam/models/action_get_caller_identity_request.py) \| [ActionGetCallerIdentityRequestDict](amazon_iam/models/action_get_caller_identity_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RawError](amazon_iam/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_iam/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_context_keys_for_custom_policy(body: ActionGetContextKeysForCustomPolicyRequest | ActionGetContextKeysForCustomPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContextKeysForCustomPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of all of the context keys referenced in the input policies. The policies are supplied as a list of one or more strings. To get the context keys from policies associated with an IAM user, group, or role, use GetContextKeysForPrincipalPolicy. Context keys are variables maintained by Amazon Web Services and its services that provide details about the context of an API query request. Context keys can be evaluated by testing against a value specified in an IAM policy. Use GetContextKeysForCustomPolicy to understand what key names and values you must supply when you call SimulateCustomPolicy. Note that all parameters are shown in unencoded form here for clarity but must be URL encoded to be included as a part of a real HTML request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_context_keys_for_custom_policy(
    ActionGetContextKeysForCustomPolicyRequest(policy_input_list=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContextKeysForCustomPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_context_keys_for_custom_policy(
    ActionGetContextKeysForCustomPolicyRequest(policy_input_list=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContextKeysForCustomPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetContextKeysForCustomPolicyRequest](amazon_iam/models/action_get_context_keys_for_custom_policy_request.py) \| [ActionGetContextKeysForCustomPolicyRequestDict](amazon_iam/models/action_get_context_keys_for_custom_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetContextKeysForCustomPolicyErrorBody](amazon_iam/errors/get_context_keys_for_custom_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContextKeysForCustomPolicyErrorBody](amazon_iam/errors/get_context_keys_for_custom_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_context_keys_for_principal_policy(body: ActionGetContextKeysForPrincipalPolicyRequest | ActionGetContextKeysForPrincipalPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContextKeysForPrincipalPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of all of the context keys referenced in all the IAM policies that are attached to the specified IAM entity. The entity can be an IAM user, group, or role. If you specify a user, then the request also includes all of the policies attached to groups that the user is a member of. You can optionally include a list of one or more additional policies, specified as strings. If you want to include only a list of policies by string, use GetContextKeysForCustomPolicy instead. Note: This operation discloses information about the permissions granted to other users. If you do not want users to see other user's permissions, then consider allowing them to use GetContextKeysForCustomPolicy instead. Context keys are variables maintained by Amazon Web Services and its services that provide details about the context of an API query request. Context keys can be evaluated by testing against a value in an IAM policy. Use GetContextKeysForPrincipalPolicy to understand what key names and values you must supply when you call SimulatePrincipalPolicy. This operation doesn't return context keys referenced by service control policies (SCPs). Only context keys referenced by the identity-based polic

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_context_keys_for_principal_policy(
    ActionGetContextKeysForPrincipalPolicyRequest(policy_source_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContextKeysForPrincipalPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_context_keys_for_principal_policy(
    ActionGetContextKeysForPrincipalPolicyRequest(policy_source_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContextKeysForPrincipalPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetContextKeysForPrincipalPolicyRequest](amazon_iam/models/action_get_context_keys_for_principal_policy_request.py) \| [ActionGetContextKeysForPrincipalPolicyRequestDict](amazon_iam/models/action_get_context_keys_for_principal_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetContextKeysForPrincipalPolicyErrorBody](amazon_iam/errors/get_context_keys_for_principal_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContextKeysForPrincipalPolicyErrorBody](amazon_iam/errors/get_context_keys_for_principal_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credential_report(body: ActionGetCredentialReportRequest | ActionGetCredentialReportRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCredentialReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a credential report for the Amazon Web Services account. For more information about the credential report, see Getting credential reports in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_credential_report(ActionGetCredentialReportRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialReportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_credential_report(ActionGetCredentialReportRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetCredentialReportRequest](amazon_iam/models/action_get_credential_report_request.py) \| [ActionGetCredentialReportRequestDict](amazon_iam/models/action_get_credential_report_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetCredentialReportErrorBody](amazon_iam/errors/get_credential_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCredentialReportErrorBody](amazon_iam/errors/get_credential_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 410, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delegated_access_token(body: ActionGetDelegatedAccessTokenRequest | ActionGetDelegatedAccessTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDelegatedAccessTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exchanges a trade-in token for temporary Amazon Web Services credentials with the permissions associated with the assumed principal. This operation allows you to obtain credentials for a specific principal based on a trade-in token, enabling delegation of access to Amazon Web Services resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_delegated_access_token(
    ActionGetDelegatedAccessTokenRequest(trade_in_token="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDelegatedAccessTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_delegated_access_token(
    ActionGetDelegatedAccessTokenRequest(trade_in_token="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDelegatedAccessTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetDelegatedAccessTokenRequest](amazon_iam/models/action_get_delegated_access_token_request.py) \| [ActionGetDelegatedAccessTokenRequestDict](amazon_iam/models/action_get_delegated_access_token_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetDelegatedAccessTokenErrorBody](amazon_iam/errors/get_delegated_access_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDelegatedAccessTokenErrorBody](amazon_iam/errors/get_delegated_access_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_federation_token(body: ActionGetFederationTokenRequest | ActionGetFederationTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetFederationTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a set of temporary security credentials (consisting of an access key ID, a secret access key, and a security token) for a user. A typical use is in a proxy application that gets temporary security credentials on behalf of distributed applications inside a corporate network. You must call the GetFederationToken operation using the long-term security credentials of an IAM user. As a result, this call is appropriate in contexts where those credentials can be safeguarded, usually in a server-based application. For a comparison of GetFederationToken with the other API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User Guide. Although it is possible to call GetFederationToken using the security credentials of an Amazon Web Services account root user rather than an IAM user that you create for the purpose of a proxy application, we do not recommend it. For more information, see Safeguard your root user credentials and don't use them for everyday tasks in the IAM User Guide. You can create a mobile-based or browser-based app that can authenticate users using a web identity provider like Login with

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_federation_token(
    ActionGetFederationTokenRequest(name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFederationTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_federation_token(
    ActionGetFederationTokenRequest(name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFederationTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetFederationTokenRequest](amazon_iam/models/action_get_federation_token_request.py) \| [ActionGetFederationTokenRequestDict](amazon_iam/models/action_get_federation_token_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetFederationTokenErrorBody](amazon_iam/errors/get_federation_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetFederationTokenErrorBody](amazon_iam/errors/get_federation_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_human_readable_summary(body: ActionGetHumanReadableSummaryRequest | ActionGetHumanReadableSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetHumanReadableSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a human readable summary for a given entity. At this time, the only supported entity type is delegation-request This method uses a Large Language Model (LLM) to generate the summary. If a delegation request has no owner or owner account, GetHumanReadableSummary for that delegation request can be called by any account. If the owner account is assigned but there is no owner id, only identities within that owner account can call GetHumanReadableSummary for the delegation request to retrieve a summary of that request. Once the delegation request is fully owned, the owner of the request gets a default permission to get that delegation request. For more details, read default permissions granted to delegation requests. These rules are identical to GetDelegationRequest API behavior, such that a party who has permissions to call GetDelegationRequest for a given delegation request will always be able to retrieve the human readable summary for that request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_human_readable_summary(
    ActionGetHumanReadableSummaryRequest(entity_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHumanReadableSummaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_human_readable_summary(
    ActionGetHumanReadableSummaryRequest(entity_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHumanReadableSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetHumanReadableSummaryRequest](amazon_iam/models/action_get_human_readable_summary_request.py) \| [ActionGetHumanReadableSummaryRequestDict](amazon_iam/models/action_get_human_readable_summary_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetHumanReadableSummaryErrorBody](amazon_iam/errors/get_human_readable_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetHumanReadableSummaryErrorBody](amazon_iam/errors/get_human_readable_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_organizations_access_report(body: ActionGetOrganizationsAccessReportRequest | ActionGetOrganizationsAccessReportRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOrganizationsAccessReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the service last accessed data report for Organizations that was previously generated using the GenerateOrganizationsAccessReport operation. This operation retrieves the status of your report job and the report contents. Depending on the parameters that you passed when you generated the report, the data returned could include different information. For details, see GenerateOrganizationsAccessReport. To call this operation, you must be signed in to the management account in your organization. SCPs must be enabled for your organization root. You must have permissions to perform this operation. For more information, see Refining permissions using service last accessed data in the IAM User Guide. For each service that principals in an account (root user, IAM users, or IAM roles) could access using SCPs, the operation returns details about the most recent access attempt. If there was no attempt, the service is listed without details about the most recent attempt to access the service. If the operation fails, it returns the reason that it failed. By default, the list is sorted by service namespace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_organizations_access_report(
    ActionGetOrganizationsAccessReportRequest(job_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationsAccessReportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_organizations_access_report(
    ActionGetOrganizationsAccessReportRequest(job_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationsAccessReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetOrganizationsAccessReportRequest](amazon_iam/models/action_get_organizations_access_report_request.py) \| [ActionGetOrganizationsAccessReportRequestDict](amazon_iam/models/action_get_organizations_access_report_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetOrganizationsAccessReportErrorBody](amazon_iam/errors/get_organizations_access_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOrganizationsAccessReportErrorBody](amazon_iam/errors/get_organizations_access_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_outbound_web_identity_federation_info(body: ActionGetOutboundWebIdentityFederationInfoRequest | ActionGetOutboundWebIdentityFederationInfoRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOutboundWebIdentityFederationInfoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration information for the outbound identity federation feature in your Amazon Web Services account. The response includes the unique issuer URL for your Amazon Web Services account and the current enabled/disabled status of the feature. Use this operation to obtain the issuer URL that you need to configure trust relationships with external services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_outbound_web_identity_federation_info(
    ActionGetOutboundWebIdentityFederationInfoRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOutboundWebIdentityFederationInfoErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_outbound_web_identity_federation_info(
    ActionGetOutboundWebIdentityFederationInfoRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOutboundWebIdentityFederationInfoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetOutboundWebIdentityFederationInfoRequest](amazon_iam/models/action_get_outbound_web_identity_federation_info_request.py) \| [ActionGetOutboundWebIdentityFederationInfoRequestDict](amazon_iam/models/action_get_outbound_web_identity_federation_info_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetOutboundWebIdentityFederationInfoErrorBody](amazon_iam/errors/get_outbound_web_identity_federation_info_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOutboundWebIdentityFederationInfoErrorBody](amazon_iam/errors/get_outbound_web_identity_federation_info_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_role_template_version(body: ActionGetRoleTemplateVersionRequest | ActionGetRoleTemplateVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRoleTemplateVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a version of the specified role template. Role templates define a reusable configuration—including role name and path patterns, trust policy, inline and managed policies, permissions boundary, tags, and maximum session duration—that you use to create IAM roles with AcquireRole. If you do not specify a minor version, the service returns the template's default minor version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_role_template_version(
    ActionGetRoleTemplateVersionRequest(template_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoleTemplateVersionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_role_template_version(
    ActionGetRoleTemplateVersionRequest(template_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoleTemplateVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetRoleTemplateVersionRequest](amazon_iam/models/action_get_role_template_version_request.py) \| [ActionGetRoleTemplateVersionRequestDict](amazon_iam/models/action_get_role_template_version_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetRoleTemplateVersionErrorBody](amazon_iam/errors/get_role_template_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRoleTemplateVersionErrorBody](amazon_iam/errors/get_role_template_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_linked_role_deletion_status(body: ActionGetServiceLinkedRoleDeletionStatusRequest | ActionGetServiceLinkedRoleDeletionStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetServiceLinkedRoleDeletionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status of your service-linked role deletion. After you use DeleteServiceLinkedRole to submit a service-linked role for deletion, you can use the DeletionTaskId parameter in GetServiceLinkedRoleDeletionStatus to check the status of the deletion. If the deletion fails, this operation returns the reason that it failed, if that information is returned by the service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_service_linked_role_deletion_status(
    ActionGetServiceLinkedRoleDeletionStatusRequest(deletion_task_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceLinkedRoleDeletionStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_service_linked_role_deletion_status(
    ActionGetServiceLinkedRoleDeletionStatusRequest(deletion_task_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceLinkedRoleDeletionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetServiceLinkedRoleDeletionStatusRequest](amazon_iam/models/action_get_service_linked_role_deletion_status_request.py) \| [ActionGetServiceLinkedRoleDeletionStatusRequestDict](amazon_iam/models/action_get_service_linked_role_deletion_status_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetServiceLinkedRoleDeletionStatusErrorBody](amazon_iam/errors/get_service_linked_role_deletion_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetServiceLinkedRoleDeletionStatusErrorBody](amazon_iam/errors/get_service_linked_role_deletion_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_session_token(body: ActionGetSessionTokenRequest | ActionGetSessionTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSessionTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a set of temporary credentials for an Amazon Web Services account or IAM user. The credentials consist of an access key ID, a secret access key, and a security token. Typically, you use GetSessionToken if you want to use MFA to protect programmatic calls to specific Amazon Web Services API operations like Amazon EC2 StopInstances. MFA-enabled IAM users must call GetSessionToken and submit an MFA code that is associated with their MFA device. Using the temporary security credentials that the call returns, IAM users can then make programmatic calls to API operations that require MFA authentication. An incorrect MFA code causes the API to return an access denied error. For a comparison of GetSessionToken with the other API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User Guide. No permissions are required for users to perform this operation. The purpose of the sts:GetSessionToken operation is to authenticate the user using MFA. You cannot use policies to control authentication operations. For more information, see Permissions for GetSessionToken in the IAM User Guide. Session Duration The G

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_session_token(ActionGetSessionTokenRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSessionTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_session_token(ActionGetSessionTokenRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSessionTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetSessionTokenRequest](amazon_iam/models/action_get_session_token_request.py) \| [ActionGetSessionTokenRequestDict](amazon_iam/models/action_get_session_token_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetSessionTokenErrorBody](amazon_iam/errors/get_session_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSessionTokenErrorBody](amazon_iam/errors/get_session_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subject(subject_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubjectDetailResponse, GetSubjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a subject, which associates a certificate identity with authentication attempts. The subject stores auditing information such as the status of the last authentication attempt, the certificate data used in the attempt, and the last time the associated identity attempted authentication. Required permissions: rolesanywhere:GetSubject.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_subject("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubjectDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubjectErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_subject("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubjectDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subject_id</code> | <code>str</code> | The unique identifier of the subject. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[SubjectDetailResponse](amazon_iam/models/subject_detail_response.py), [GetSubjectErrorBody](amazon_iam/errors/get_subject_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubjectDetailResponse](amazon_iam/models/subject_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSubjectErrorBody](amazon_iam/errors/get_subject_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_web_identity_token(body: ActionGetWebIdentityTokenRequest | ActionGetWebIdentityTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetWebIdentityTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a signed JSON Web Token (JWT) that represents the calling Amazon Web Services identity. The returned JWT can be used to authenticate with external services that support OIDC discovery. The token is signed by Amazon Web Services STS and can be publicly verified using the verification keys published at the issuer's JWKS endpoint. The GetWebIdentityToken API is not available on the STS Global endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_web_identity_token(
    ActionGetWebIdentityTokenRequest(audience=["some example string"], signing_algorithm="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebIdentityTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_web_identity_token(
    ActionGetWebIdentityTokenRequest(audience=["some example string"], signing_algorithm="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebIdentityTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetWebIdentityTokenRequest](amazon_iam/models/action_get_web_identity_token_request.py) \| [ActionGetWebIdentityTokenRequestDict](amazon_iam/models/action_get_web_identity_token_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetWebIdentityTokenErrorBody](amazon_iam/errors/get_web_identity_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetWebIdentityTokenErrorBody](amazon_iam/errors/get_web_identity_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_crl2(*, body: CrlsRequest | CrlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrlDetailResponse, ImportCrl2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.import_crl2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportCrl2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.import_crl2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrlDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportCrl2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CrlsRequest](amazon_iam/models/crls_request.py) \| [CrlsRequestDict](amazon_iam/models/crls_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[CrlDetailResponse](amazon_iam/models/crl_detail_response.py), [ImportCrl2ErrorBody](amazon_iam/errors/import_crl2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrlDetailResponse](amazon_iam/models/crl_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportCrl2ErrorBody](amazon_iam/errors/import_crl2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_aliases(body: ActionListAccountAliasesRequest | ActionListAccountAliasesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAccountAliasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the account alias associated with the Amazon Web Services account (Note: you can have only one). For information about using an Amazon Web Services account alias, see Creating, deleting, and listing an Amazon Web Services account alias in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_account_aliases(ActionListAccountAliasesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountAliasesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_account_aliases(ActionListAccountAliasesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountAliasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListAccountAliasesRequest](amazon_iam/models/action_list_account_aliases_request.py) \| [ActionListAccountAliasesRequestDict](amazon_iam/models/action_list_account_aliases_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListAccountAliasesErrorBody](amazon_iam/errors/list_account_aliases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAccountAliasesErrorBody](amazon_iam/errors/list_account_aliases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_attached_group_policies(body: ActionListAttachedGroupPoliciesRequest | ActionListAttachedGroupPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAttachedGroupPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all managed policies that are attached to the specified IAM group. An IAM group can also have inline policies embedded with it. To list the inline policies for a group, use ListGroupPolicies. For information about policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those matching the specified path prefix. If there are no policies attached to the specified group (or none that match the specified path prefix), the operation returns an empty list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_attached_group_policies(
    ActionListAttachedGroupPoliciesRequest(group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedGroupPoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_attached_group_policies(
    ActionListAttachedGroupPoliciesRequest(group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedGroupPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListAttachedGroupPoliciesRequest](amazon_iam/models/action_list_attached_group_policies_request.py) \| [ActionListAttachedGroupPoliciesRequestDict](amazon_iam/models/action_list_attached_group_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListAttachedGroupPoliciesErrorBody](amazon_iam/errors/list_attached_group_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAttachedGroupPoliciesErrorBody](amazon_iam/errors/list_attached_group_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_attached_role_policies(body: ActionListAttachedRolePoliciesRequest | ActionListAttachedRolePoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAttachedRolePoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all managed policies that are attached to the specified IAM role. An IAM role can also have inline policies embedded with it. To list the inline policies for a role, use ListRolePolicies. For information about policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those matching the specified path prefix. If there are no policies attached to the specified role (or none that match the specified path prefix), the operation returns an empty list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_attached_role_policies(
    ActionListAttachedRolePoliciesRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedRolePoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_attached_role_policies(
    ActionListAttachedRolePoliciesRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedRolePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListAttachedRolePoliciesRequest](amazon_iam/models/action_list_attached_role_policies_request.py) \| [ActionListAttachedRolePoliciesRequestDict](amazon_iam/models/action_list_attached_role_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListAttachedRolePoliciesErrorBody](amazon_iam/errors/list_attached_role_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAttachedRolePoliciesErrorBody](amazon_iam/errors/list_attached_role_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_attached_user_policies(body: ActionListAttachedUserPoliciesRequest | ActionListAttachedUserPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAttachedUserPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all managed policies that are attached to the specified IAM user. An IAM user can also have inline policies embedded with it. To list the inline policies for a user, use ListUserPolicies. For information about policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. You can use the PathPrefix parameter to limit the list of policies to only those matching the specified path prefix. If there are no policies attached to the specified group (or none that match the specified path prefix), the operation returns an empty list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_attached_user_policies(
    ActionListAttachedUserPoliciesRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedUserPoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_attached_user_policies(
    ActionListAttachedUserPoliciesRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedUserPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListAttachedUserPoliciesRequest](amazon_iam/models/action_list_attached_user_policies_request.py) \| [ActionListAttachedUserPoliciesRequestDict](amazon_iam/models/action_list_attached_user_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListAttachedUserPoliciesErrorBody](amazon_iam/errors/list_attached_user_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAttachedUserPoliciesErrorBody](amazon_iam/errors/list_attached_user_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_crls2(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCrlsResponse, ListCrls2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region. Required permissions: rolesanywhere:ListCrls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_crls2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCrlsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCrls2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_crls2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCrlsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCrls2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of resources in the paginated list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ListCrlsResponse](amazon_iam/models/list_crls_response.py), [ListCrls2ErrorBody](amazon_iam/errors/list_crls2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCrlsResponse](amazon_iam/models/list_crls_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCrls2ErrorBody](amazon_iam/errors/list_crls2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_entities_for_policy(body: ActionListEntitiesForPolicyRequest | ActionListEntitiesForPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEntitiesForPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all IAM users, groups, and roles that the specified managed policy is attached to. You can use the optional EntityFilter parameter to limit the results to a particular type of entity (users, groups, or roles). For example, to list only the roles that are attached to the specified policy, set EntityFilter to Role. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_entities_for_policy(
    ActionListEntitiesForPolicyRequest(policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntitiesForPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_entities_for_policy(
    ActionListEntitiesForPolicyRequest(policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntitiesForPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListEntitiesForPolicyRequest](amazon_iam/models/action_list_entities_for_policy_request.py) \| [ActionListEntitiesForPolicyRequestDict](amazon_iam/models/action_list_entities_for_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListEntitiesForPolicyErrorBody](amazon_iam/errors/list_entities_for_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEntitiesForPolicyErrorBody](amazon_iam/errors/list_entities_for_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instance_profile_tags(body: ActionListInstanceProfileTagsRequest | ActionListInstanceProfileTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInstanceProfileTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified IAM instance profile. The returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_instance_profile_tags(
    ActionListInstanceProfileTagsRequest(instance_profile_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceProfileTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_instance_profile_tags(
    ActionListInstanceProfileTagsRequest(instance_profile_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceProfileTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListInstanceProfileTagsRequest](amazon_iam/models/action_list_instance_profile_tags_request.py) \| [ActionListInstanceProfileTagsRequestDict](amazon_iam/models/action_list_instance_profile_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListInstanceProfileTagsErrorBody](amazon_iam/errors/list_instance_profile_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInstanceProfileTagsErrorBody](amazon_iam/errors/list_instance_profile_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_mfa_device_tags(body: ActionListMfaDeviceTagsRequest | ActionListMfaDeviceTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListMfaDeviceTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified IAM virtual multi-factor authentication (MFA) device. The returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_mfa_device_tags(
    ActionListMfaDeviceTagsRequest(serial_number="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMfaDeviceTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_mfa_device_tags(
    ActionListMfaDeviceTagsRequest(serial_number="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMfaDeviceTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListMfaDeviceTagsRequest](amazon_iam/models/action_list_mfa_device_tags_request.py) \| [ActionListMfaDeviceTagsRequestDict](amazon_iam/models/action_list_mfa_device_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListMfaDeviceTagsErrorBody](amazon_iam/errors/list_mfa_device_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListMfaDeviceTagsErrorBody](amazon_iam/errors/list_mfa_device_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_open_id_connect_provider_tags(body: ActionListOpenIdConnectProviderTagsRequest | ActionListOpenIdConnectProviderTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListOpenIdConnectProviderTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified OpenID Connect (OIDC)-compatible identity provider. The returned list of tags is sorted by tag key. For more information, see About web identity federation. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_open_id_connect_provider_tags(
    ActionListOpenIdConnectProviderTagsRequest(open_id_connect_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOpenIdConnectProviderTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_open_id_connect_provider_tags(
    ActionListOpenIdConnectProviderTagsRequest(open_id_connect_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOpenIdConnectProviderTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListOpenIdConnectProviderTagsRequest](amazon_iam/models/action_list_open_id_connect_provider_tags_request.py) \| [ActionListOpenIdConnectProviderTagsRequestDict](amazon_iam/models/action_list_open_id_connect_provider_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListOpenIdConnectProviderTagsErrorBody](amazon_iam/errors/list_open_id_connect_provider_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListOpenIdConnectProviderTagsErrorBody](amazon_iam/errors/list_open_id_connect_provider_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_organizations_features(body: ActionListOrganizationsFeaturesRequest | ActionListOrganizationsFeaturesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListOrganizationsFeaturesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the centralized root access features enabled for your organization. For more information, see Centrally manage root access for member accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_organizations_features(ActionListOrganizationsFeaturesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOrganizationsFeaturesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_organizations_features(
    ActionListOrganizationsFeaturesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOrganizationsFeaturesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListOrganizationsFeaturesRequest](amazon_iam/models/action_list_organizations_features_request.py) \| [ActionListOrganizationsFeaturesRequestDict](amazon_iam/models/action_list_organizations_features_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListOrganizationsFeaturesErrorBody](amazon_iam/errors/list_organizations_features_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListOrganizationsFeaturesErrorBody](amazon_iam/errors/list_organizations_features_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policies_granting_service_access(body: ActionListPoliciesGrantingServiceAccessRequest | ActionListPoliciesGrantingServiceAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPoliciesGrantingServiceAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of policies that the IAM identity (user, group, or role) can use to access each specified service. This operation does not use other policy types when determining whether a resource could access a service. These other policy types include resource-based policies, access control lists, Organizations policies, IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about the evaluation of policy types, see Evaluating policies in the IAM User Guide. The list of policies returned by the operation depends on the ARN of the identity that you provide. User – The list of policies includes the managed and inline policies that are attached to the user directly. The list also includes any additional managed and inline policies that are attached to the group to which the user belongs. Group – The list of policies includes only the managed and inline policies that are attached to the group directly. Policies that are attached to the group’s user are not included. Role – The list of policies includes only the managed and inline policies that are attached to the role. For each managed policy, this operation returns the ARN and

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_policies_granting_service_access(
    ActionListPoliciesGrantingServiceAccessRequest(
        arn="some example string", service_namespaces=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPoliciesGrantingServiceAccessErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_policies_granting_service_access(
    ActionListPoliciesGrantingServiceAccessRequest(
        arn="some example string", service_namespaces=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPoliciesGrantingServiceAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListPoliciesGrantingServiceAccessRequest](amazon_iam/models/action_list_policies_granting_service_access_request.py) \| [ActionListPoliciesGrantingServiceAccessRequestDict](amazon_iam/models/action_list_policies_granting_service_access_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListPoliciesGrantingServiceAccessErrorBody](amazon_iam/errors/list_policies_granting_service_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPoliciesGrantingServiceAccessErrorBody](amazon_iam/errors/list_policies_granting_service_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policy_tags(body: ActionListPolicyTagsRequest | ActionListPolicyTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPolicyTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified IAM customer managed policy. The returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_policy_tags(
    ActionListPolicyTagsRequest(policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_policy_tags(
    ActionListPolicyTagsRequest(policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListPolicyTagsRequest](amazon_iam/models/action_list_policy_tags_request.py) \| [ActionListPolicyTagsRequestDict](amazon_iam/models/action_list_policy_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListPolicyTagsErrorBody](amazon_iam/errors/list_policy_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPolicyTagsErrorBody](amazon_iam/errors/list_policy_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_profiles(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProfilesResponse, ListProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions: rolesanywhere:ListProfiles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_profiles()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProfilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfilesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_profiles()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProfilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of resources in the paginated list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ListProfilesResponse](amazon_iam/models/list_profiles_response.py), [ListProfilesErrorBody](amazon_iam/errors/list_profiles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProfilesResponse](amazon_iam/models/list_profiles_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProfilesErrorBody](amazon_iam/errors/list_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_role_tags(body: ActionListRoleTagsRequest | ActionListRoleTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRoleTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified role. The returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_role_tags(ActionListRoleTagsRequest(role_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRoleTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_role_tags(
    ActionListRoleTagsRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRoleTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListRoleTagsRequest](amazon_iam/models/action_list_role_tags_request.py) \| [ActionListRoleTagsRequestDict](amazon_iam/models/action_list_role_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListRoleTagsErrorBody](amazon_iam/errors/list_role_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRoleTagsErrorBody](amazon_iam/errors/list_role_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_saml_provider_tags(body: ActionListSamlProviderTagsRequest | ActionListSamlProviderTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSamlProviderTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified Security Assertion Markup Language (SAML) identity provider. The returned list of tags is sorted by tag key. For more information, see About SAML 2.0-based federation. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_saml_provider_tags(
    ActionListSamlProviderTagsRequest(saml_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSamlProviderTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_saml_provider_tags(
    ActionListSamlProviderTagsRequest(saml_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSamlProviderTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListSamlProviderTagsRequest](amazon_iam/models/action_list_saml_provider_tags_request.py) \| [ActionListSamlProviderTagsRequestDict](amazon_iam/models/action_list_saml_provider_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListSamlProviderTagsErrorBody](amazon_iam/errors/list_saml_provider_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSamlProviderTagsErrorBody](amazon_iam/errors/list_saml_provider_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_server_certificate_tags(body: ActionListServerCertificateTagsRequest | ActionListServerCertificateTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListServerCertificateTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified IAM server certificate. The returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide. For certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information about IAM server certificates, Working with server certificates in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_server_certificate_tags(
    ActionListServerCertificateTagsRequest(server_certificate_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServerCertificateTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_server_certificate_tags(
    ActionListServerCertificateTagsRequest(server_certificate_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServerCertificateTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListServerCertificateTagsRequest](amazon_iam/models/action_list_server_certificate_tags_request.py) \| [ActionListServerCertificateTagsRequestDict](amazon_iam/models/action_list_server_certificate_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListServerCertificateTagsErrorBody](amazon_iam/errors/list_server_certificate_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListServerCertificateTagsErrorBody](amazon_iam/errors/list_server_certificate_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subjects(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubjectsResponse, ListSubjectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the subjects in the authenticated account and Amazon Web Services Region. Required permissions: rolesanywhere:ListSubjects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_subjects()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubjectsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubjectsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_subjects()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubjectsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of resources in the paginated list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ListSubjectsResponse](amazon_iam/models/list_subjects_response.py), [ListSubjectsErrorBody](amazon_iam/errors/list_subjects_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubjectsResponse](amazon_iam/models/list_subjects_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubjectsErrorBody](amazon_iam/errors/list_subjects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags attached to the resource. Required permissions: rolesanywhere:ListTagsForResource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ListTagsForResourceResponse](amazon_iam/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_iam/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_iam/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_iam/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_trust_anchors(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTrustAnchorsResponse, ListTrustAnchorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions: rolesanywhere:ListTrustAnchors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_trust_anchors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrustAnchorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrustAnchorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_trust_anchors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrustAnchorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrustAnchorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of resources in the paginated list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ListTrustAnchorsResponse](amazon_iam/models/list_trust_anchors_response.py), [ListTrustAnchorsErrorBody](amazon_iam/errors/list_trust_anchors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTrustAnchorsResponse](amazon_iam/models/list_trust_anchors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTrustAnchorsErrorBody](amazon_iam/errors/list_trust_anchors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_tags(body: ActionListUserTagsRequest | ActionListUserTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUserTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified IAM user. The returned list of tags is sorted by tag key. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_user_tags(ActionListUserTagsRequest(user_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_user_tags(
    ActionListUserTagsRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListUserTagsRequest](amazon_iam/models/action_list_user_tags_request.py) \| [ActionListUserTagsRequestDict](amazon_iam/models/action_list_user_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListUserTagsErrorBody](amazon_iam/errors/list_user_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUserTagsErrorBody](amazon_iam/errors/list_user_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_account_properties(body: ActionPutAccountPropertiesRequest | ActionPutAccountPropertiesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAccountPropertiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets account-level properties for the caller's Amazon Web Services account. Account properties are configuration settings that control account-wide IAM features such as Role Manager. Specify properties as key-value pairs in Namespace/PropertyName format. All properties in a single request must belong to the same namespace. Use GetAccountProperties to view the current properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_account_properties(
    ActionPutAccountPropertiesRequest(properties={"key": "some example string"})
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountPropertiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_account_properties(
    ActionPutAccountPropertiesRequest(properties={"key": "some example string"})
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountPropertiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutAccountPropertiesRequest](amazon_iam/models/action_put_account_properties_request.py) \| [ActionPutAccountPropertiesRequestDict](amazon_iam/models/action_put_account_properties_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [PutAccountPropertiesErrorBody](amazon_iam/errors/put_account_properties_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAccountPropertiesErrorBody](amazon_iam/errors/put_account_properties_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_attribute_mapping(profile_id: str, *, body: ProfilesMappingsRequest | ProfilesMappingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutAttributeMappingResponse, PutAttributeMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Put an entry in the attribute mapping rules that will be enforced by a given profile. A mapping specifies a certificate field and one or more specifiers that have contextual meanings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_attribute_mapping(
    "some example string",
    body=ProfilesMappingsRequest(certificate_field="x509Subject", mapping_rules=[MappingRule(specifier="CN")]),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutAttributeMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAttributeMappingErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_attribute_mapping(
    "some example string",
    body=ProfilesMappingsRequest(certificate_field="x509Subject", mapping_rules=[MappingRule(specifier="CN")]),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutAttributeMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAttributeMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | The unique identifier of the profile. |
| <code>body</code> | <code>[ProfilesMappingsRequest](amazon_iam/models/profiles_mappings_request.py) \| [ProfilesMappingsRequestDict](amazon_iam/models/profiles_mappings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[PutAttributeMappingResponse](amazon_iam/models/put_attribute_mapping_response.py), [PutAttributeMappingErrorBody](amazon_iam/errors/put_attribute_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutAttributeMappingResponse](amazon_iam/models/put_attribute_mapping_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutAttributeMappingErrorBody](amazon_iam/errors/put_attribute_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_notification_settings(*, body: PutNotificationsSettingsRequest | PutNotificationsSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutNotificationSettingsResponse, PutNotificationSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a list of notification settings to a trust anchor. A notification setting includes information such as event name, threshold, status of the notification setting, and the channel to notify. Required permissions: rolesanywhere:PutNotificationSettings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_notification_settings(
    body=PutNotificationsSettingsRequest(
        trust_anchor_id="c2505e61-2fc1-4a18-9fcf-94e18a22928b",
        notification_settings=[NotificationSetting(enabled=True, event="END_ENTITY_CERTIFICATE_EXPIRY", threshold=10)],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutNotificationSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutNotificationSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_notification_settings(
    body=PutNotificationsSettingsRequest(
        trust_anchor_id="c2505e61-2fc1-4a18-9fcf-94e18a22928b",
        notification_settings=[NotificationSetting(enabled=True, event="END_ENTITY_CERTIFICATE_EXPIRY", threshold=10)],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutNotificationSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutNotificationSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutNotificationsSettingsRequest](amazon_iam/models/put_notifications_settings_request.py) \| [PutNotificationsSettingsRequestDict](amazon_iam/models/put_notifications_settings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[PutNotificationSettingsResponse](amazon_iam/models/put_notification_settings_response.py), [PutNotificationSettingsErrorBody](amazon_iam/errors/put_notification_settings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutNotificationSettingsResponse](amazon_iam/models/put_notification_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutNotificationSettingsErrorBody](amazon_iam/errors/put_notification_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_role_permissions_boundary(body: ActionPutRolePermissionsBoundaryRequest | ActionPutRolePermissionsBoundaryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRolePermissionsBoundaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates the policy that is specified as the IAM role's permissions boundary. You can use an Amazon Web Services managed policy or a customer managed policy to set the boundary for a role. Use the boundary to control the maximum permissions that the role can have. Setting a permissions boundary is an advanced feature that can affect the permissions for the role. You cannot set the boundary for a service-linked role. Policies used as permissions boundaries do not provide permissions. You must also attach a permissions policy to the role. To learn how the effective permissions for a role are evaluated, see IAM JSON policy evaluation logic in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_role_permissions_boundary(
    ActionPutRolePermissionsBoundaryRequest(role_name="some example string", permissions_boundary="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRolePermissionsBoundaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_role_permissions_boundary(
    ActionPutRolePermissionsBoundaryRequest(role_name="some example string", permissions_boundary="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRolePermissionsBoundaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutRolePermissionsBoundaryRequest](amazon_iam/models/action_put_role_permissions_boundary_request.py) \| [ActionPutRolePermissionsBoundaryRequestDict](amazon_iam/models/action_put_role_permissions_boundary_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [PutRolePermissionsBoundaryErrorBody](amazon_iam/errors/put_role_permissions_boundary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRolePermissionsBoundaryErrorBody](amazon_iam/errors/put_role_permissions_boundary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_user_permissions_boundary(body: ActionPutUserPermissionsBoundaryRequest | ActionPutUserPermissionsBoundaryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutUserPermissionsBoundaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates the policy that is specified as the IAM user's permissions boundary. You can use an Amazon Web Services managed policy or a customer managed policy to set the boundary for a user. Use the boundary to control the maximum permissions that the user can have. Setting a permissions boundary is an advanced feature that can affect the permissions for the user. Policies that are used as permissions boundaries do not provide permissions. You must also attach a permissions policy to the user. To learn how the effective permissions for a user are evaluated, see IAM JSON policy evaluation logic in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_user_permissions_boundary(
    ActionPutUserPermissionsBoundaryRequest(user_name="some example string", permissions_boundary="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutUserPermissionsBoundaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_user_permissions_boundary(
    ActionPutUserPermissionsBoundaryRequest(user_name="some example string", permissions_boundary="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutUserPermissionsBoundaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutUserPermissionsBoundaryRequest](amazon_iam/models/action_put_user_permissions_boundary_request.py) \| [ActionPutUserPermissionsBoundaryRequestDict](amazon_iam/models/action_put_user_permissions_boundary_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [PutUserPermissionsBoundaryErrorBody](amazon_iam/errors/put_user_permissions_boundary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutUserPermissionsBoundaryErrorBody](amazon_iam/errors/put_user_permissions_boundary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_client_id_from_open_id_connect_provider(body: ActionRemoveClientIdFromOpenIdConnectProviderRequest | ActionRemoveClientIdFromOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveClientIdFromOpenIdConnectProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified client ID (also known as audience) from the list of client IDs registered for the specified IAM OpenID Connect (OIDC) provider resource object. This operation is idempotent; it does not fail or return an error if you try to remove a client ID that does not exist.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_client_id_from_open_id_connect_provider(
    ActionRemoveClientIdFromOpenIdConnectProviderRequest(
        open_id_connect_provider_arn="some example string", client_id="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveClientIdFromOpenIdConnectProviderErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_client_id_from_open_id_connect_provider(
    ActionRemoveClientIdFromOpenIdConnectProviderRequest(
        open_id_connect_provider_arn="some example string", client_id="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveClientIdFromOpenIdConnectProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveClientIdFromOpenIdConnectProviderRequest](amazon_iam/models/action_remove_client_id_from_open_id_connect_provider_request.py) \| [ActionRemoveClientIdFromOpenIdConnectProviderRequestDict](amazon_iam/models/action_remove_client_id_from_open_id_connect_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RemoveClientIdFromOpenIdConnectProviderErrorBody](amazon_iam/errors/remove_client_id_from_open_id_connect_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveClientIdFromOpenIdConnectProviderErrorBody](amazon_iam/errors/remove_client_id_from_open_id_connect_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_notification_settings(*, body: ResetNotificationsSettingsRequest | ResetNotificationsSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResetNotificationSettingsResponse, ResetNotificationSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resets the custom notification setting to IAM Roles Anywhere default setting. Required permissions: rolesanywhere:ResetNotificationSettings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reset_notification_settings(
    body=ResetNotificationsSettingsRequest(
        trust_anchor_id="c2505e61-2fc1-4a18-9fcf-94e18a22928b",
        notification_setting_keys=[NotificationSettingKey(event="END_ENTITY_CERTIFICATE_EXPIRY")],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResetNotificationSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetNotificationSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reset_notification_settings(
    body=ResetNotificationsSettingsRequest(
        trust_anchor_id="c2505e61-2fc1-4a18-9fcf-94e18a22928b",
        notification_setting_keys=[NotificationSettingKey(event="END_ENTITY_CERTIFICATE_EXPIRY")],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResetNotificationSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetNotificationSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResetNotificationsSettingsRequest](amazon_iam/models/reset_notifications_settings_request.py) \| [ResetNotificationsSettingsRequestDict](amazon_iam/models/reset_notifications_settings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ResetNotificationSettingsResponse](amazon_iam/models/reset_notification_settings_response.py), [ResetNotificationSettingsErrorBody](amazon_iam/errors/reset_notification_settings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResetNotificationSettingsResponse](amazon_iam/models/reset_notification_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ResetNotificationSettingsErrorBody](amazon_iam/errors/reset_notification_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resync_mfa_device(body: ActionResyncMfaDeviceRequest | ActionResyncMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResyncMfaDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Synchronizes the specified MFA device with its IAM resource object on the Amazon Web Services servers. For more information about creating and working with virtual MFA devices, see Using a virtual MFA device in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.resync_mfa_device(
    ActionResyncMfaDeviceRequest(
        user_name="some example string",
        serial_number="some example string",
        authentication_code1="some example string",
        authentication_code2="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResyncMfaDeviceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.resync_mfa_device(
    ActionResyncMfaDeviceRequest(
        user_name="some example string",
        serial_number="some example string",
        authentication_code1="some example string",
        authentication_code2="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResyncMfaDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionResyncMfaDeviceRequest](amazon_iam/models/action_resync_mfa_device_request.py) \| [ActionResyncMfaDeviceRequestDict](amazon_iam/models/action_resync_mfa_device_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ResyncMfaDeviceErrorBody](amazon_iam/errors/resync_mfa_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResyncMfaDeviceErrorBody](amazon_iam/errors/resync_mfa_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_delegation_token(body: ActionSendDelegationTokenRequest | ActionSendDelegationTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SendDelegationTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends the exchange token for an accepted delegation request. The exchange token is sent to the partner via an asynchronous notification channel, established by the partner. The delegation request must be in the ACCEPTED state when calling this API. After the SendDelegationToken API call is successful, the request transitions to a FINALIZED state and cannot be rolled back. However, a user may reject an accepted request before the SendDelegationToken API is called. For more details, see Managing Permissions for Delegation Requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.send_delegation_token(
    ActionSendDelegationTokenRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendDelegationTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.send_delegation_token(
    ActionSendDelegationTokenRequest(delegation_request_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendDelegationTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSendDelegationTokenRequest](amazon_iam/models/action_send_delegation_token_request.py) \| [ActionSendDelegationTokenRequestDict](amazon_iam/models/action_send_delegation_token_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [SendDelegationTokenErrorBody](amazon_iam/errors/send_delegation_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SendDelegationTokenErrorBody](amazon_iam/errors/send_delegation_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_default_policy_version(body: ActionSetDefaultPolicyVersionRequest | ActionSetDefaultPolicyVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetDefaultPolicyVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the specified version of the specified policy as the policy's default (operative) version. This operation affects all users, groups, and roles that the policy is attached to. To list the users, groups, and roles that the policy is attached to, use ListEntitiesForPolicy. For information about managed policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_default_policy_version(
    ActionSetDefaultPolicyVersionRequest(policy_arn="some example string", version_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetDefaultPolicyVersionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_default_policy_version(
    ActionSetDefaultPolicyVersionRequest(policy_arn="some example string", version_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetDefaultPolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetDefaultPolicyVersionRequest](amazon_iam/models/action_set_default_policy_version_request.py) \| [ActionSetDefaultPolicyVersionRequestDict](amazon_iam/models/action_set_default_policy_version_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [SetDefaultPolicyVersionErrorBody](amazon_iam/errors/set_default_policy_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetDefaultPolicyVersionErrorBody](amazon_iam/errors/set_default_policy_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_security_token_service_preferences(body: ActionSetSecurityTokenServicePreferencesRequest | ActionSetSecurityTokenServicePreferencesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetSecurityTokenServicePreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the specified version of the global endpoint token as the token version used for the Amazon Web Services account. By default, Security Token Service (STS) is available as a global service, and all STS requests go to a single endpoint at https://sts.amazonaws.com. Amazon Web Services recommends using Regional STS endpoints to reduce latency, build in redundancy, and increase session token availability. For information about Regional endpoints for STS, see Security Token Service endpoints and quotas in the Amazon Web Services General Reference. If you make an STS call to the global endpoint, the resulting session tokens might be valid in some Regions but not others. It depends on the version that is set in this operation. Version 1 tokens are valid only in Amazon Web Services Regions that are available by default. These tokens do not work in manually enabled Regions, such as Asia Pacific (Hong Kong). Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and might affect systems where you temporarily store tokens. For information, see Activating and deactivating STS in an Amazon Web Services Region in the IAM User Guide. To view the current session token

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_security_token_service_preferences(
    ActionSetSecurityTokenServicePreferencesRequest(global_endpoint_token_version=GlobalEndpointTokenVersion.V1_TOKEN)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetSecurityTokenServicePreferencesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_security_token_service_preferences(
    ActionSetSecurityTokenServicePreferencesRequest(global_endpoint_token_version=GlobalEndpointTokenVersion.V1_TOKEN)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetSecurityTokenServicePreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetSecurityTokenServicePreferencesRequest](amazon_iam/models/action_set_security_token_service_preferences_request.py) \| [ActionSetSecurityTokenServicePreferencesRequestDict](amazon_iam/models/action_set_security_token_service_preferences_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [SetSecurityTokenServicePreferencesErrorBody](amazon_iam/errors/set_security_token_service_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetSecurityTokenServicePreferencesErrorBody](amazon_iam/errors/set_security_token_service_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def simulate_custom_policy(body: ActionSimulateCustomPolicyRequest | ActionSimulateCustomPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SimulateCustomPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Simulate how a set of IAM policies and optionally a resource-based policy works with a list of API operations and Amazon Web Services resources to determine the policies' effective permissions. The policies are provided as strings. The simulation does not perform the API operations; it only checks the authorization to determine if the simulated policies allow or deny the operations. You can simulate resources that don't exist in your account. If you want to simulate existing policies that are attached to an IAM user, group, or role, use SimulatePrincipalPolicy instead. Context keys are variables that are maintained by Amazon Web Services and its services and which provide details about the context of an API query request. You can use the Condition element of an IAM policy to evaluate context keys. To get the list of context keys that the policies require for correct simulation, use GetContextKeysForCustomPolicy. If the output is long, you can use MaxItems and Marker parameters to paginate the results. The IAM policy simulator evaluates statements in identity-based policies, service control policies (SCPs) including their condition keys and resource scoping, and the inputs that you

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.simulate_custom_policy(
    ActionSimulateCustomPolicyRequest(policy_input_list=["some example string"], action_names=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SimulateCustomPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.simulate_custom_policy(
    ActionSimulateCustomPolicyRequest(policy_input_list=["some example string"], action_names=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SimulateCustomPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSimulateCustomPolicyRequest](amazon_iam/models/action_simulate_custom_policy_request.py) \| [ActionSimulateCustomPolicyRequestDict](amazon_iam/models/action_simulate_custom_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [SimulateCustomPolicyErrorBody](amazon_iam/errors/simulate_custom_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SimulateCustomPolicyErrorBody](amazon_iam/errors/simulate_custom_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def simulate_principal_policy(body: ActionSimulatePrincipalPolicyRequest | ActionSimulatePrincipalPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SimulatePrincipalPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Simulate how a set of IAM policies attached to an IAM entity works with a list of API operations and Amazon Web Services resources to determine the policies' effective permissions. The entity can be an IAM user, group, or role. If you specify a user, then the simulation also includes all of the policies that are attached to groups that the user belongs to. You can simulate resources that don't exist in your account. You can optionally include a list of one or more additional policies specified as strings to include in the simulation. If you want to simulate only policies specified as strings, use SimulateCustomPolicy instead. You can also optionally include one resource-based policy to be evaluated with each of the resources included in the simulation for IAM users only. The simulation does not perform the API operations; it only checks the authorization to determine if the simulated policies allow or deny the operations. For cross-account simulations, EvalDecisionDetails returns the decision for each policy type (identity-based policy, resource-based policy, and permissions boundary). This helps you identify which policy type is responsible for an allow or deny decision when polic

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.simulate_principal_policy(
    ActionSimulatePrincipalPolicyRequest(policy_source_arn="some example string", action_names=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SimulatePrincipalPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.simulate_principal_policy(
    ActionSimulatePrincipalPolicyRequest(policy_source_arn="some example string", action_names=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SimulatePrincipalPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSimulatePrincipalPolicyRequest](amazon_iam/models/action_simulate_principal_policy_request.py) \| [ActionSimulatePrincipalPolicyRequestDict](amazon_iam/models/action_simulate_principal_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [SimulatePrincipalPolicyErrorBody](amazon_iam/errors/simulate_principal_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SimulatePrincipalPolicyErrorBody](amazon_iam/errors/simulate_principal_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(*, body: TagResourceRequest | TagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches tags to a resource. Required permissions: rolesanywhere:TagResource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagResourceRequest](amazon_iam/models/tag_resource_request.py) \| [TagResourceRequestDict](amazon_iam/models/tag_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_iam/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_iam/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TooManyTagsException](amazon_iam/models/too_many_tags_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(*, body: UntagResourceRequest | UntagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from the resource. Required permissions: rolesanywhere:UntagResource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UntagResourceRequest](amazon_iam/models/untag_resource_request.py) \| [UntagResourceRequestDict](amazon_iam/models/untag_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_iam/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_iam/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_assume_role_policy(body: ActionUpdateAssumeRolePolicyRequest | ActionUpdateAssumeRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAssumeRolePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the policy that grants an IAM entity permission to assume a role. This is typically referred to as the "role trust policy". For more information about roles, see Using roles to delegate permissions and federate identities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_assume_role_policy(
    ActionUpdateAssumeRolePolicyRequest(role_name="some example string", policy_document="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAssumeRolePolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_assume_role_policy(
    ActionUpdateAssumeRolePolicyRequest(role_name="some example string", policy_document="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAssumeRolePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateAssumeRolePolicyRequest](amazon_iam/models/action_update_assume_role_policy_request.py) \| [ActionUpdateAssumeRolePolicyRequestDict](amazon_iam/models/action_update_assume_role_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateAssumeRolePolicyErrorBody](amazon_iam/errors/update_assume_role_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAssumeRolePolicyErrorBody](amazon_iam/errors/update_assume_role_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_open_id_connect_provider_thumbprint(body: ActionUpdateOpenIdConnectProviderThumbprintRequest | ActionUpdateOpenIdConnectProviderThumbprintRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateOpenIdConnectProviderThumbprintErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the existing list of server certificate thumbprints associated with an OpenID Connect (OIDC) provider resource object with a new list of thumbprints. The list that you pass with this operation completely replaces the existing list of thumbprints. (The lists are not merged.) Typically, you need to update a thumbprint only when the identity provider certificate changes, which occurs rarely. However, if the provider's certificate does change, any attempt to assume an IAM role that specifies the OIDC provider as a principal fails until the certificate thumbprint is updated. Amazon Web Services secures communication with OIDC identity providers (IdPs) using our library of trusted root certificate authorities (CAs) to verify the JSON Web Key Set (JWKS) endpoint's TLS certificate. If your OIDC IdP relies on a certificate that is not signed by one of these trusted CAs, only then we secure communication using the thumbprints set in the IdP's configuration. Trust for the OIDC provider is derived from the provider certificate and is validated by the thumbprint. Therefore, it is best to limit access to the UpdateOpenIDConnectProviderThumbprint operation to highly privileged users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_open_id_connect_provider_thumbprint(
    ActionUpdateOpenIdConnectProviderThumbprintRequest(
        open_id_connect_provider_arn="some example string", thumbprint_list=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOpenIdConnectProviderThumbprintErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_open_id_connect_provider_thumbprint(
    ActionUpdateOpenIdConnectProviderThumbprintRequest(
        open_id_connect_provider_arn="some example string", thumbprint_list=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOpenIdConnectProviderThumbprintErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateOpenIdConnectProviderThumbprintRequest](amazon_iam/models/action_update_open_id_connect_provider_thumbprint_request.py) \| [ActionUpdateOpenIdConnectProviderThumbprintRequestDict](amazon_iam/models/action_update_open_id_connect_provider_thumbprint_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateOpenIdConnectProviderThumbprintErrorBody](amazon_iam/errors/update_open_id_connect_provider_thumbprint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateOpenIdConnectProviderThumbprintErrorBody](amazon_iam/errors/update_open_id_connect_provider_thumbprint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_role_description(body: ActionUpdateRoleDescriptionRequest | ActionUpdateRoleDescriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRoleDescriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use UpdateRole instead. Modifies only the description of a role. This operation performs the same function as the Description parameter in the UpdateRole operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_role_description(
    ActionUpdateRoleDescriptionRequest(role_name="some example string", description="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRoleDescriptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_role_description(
    ActionUpdateRoleDescriptionRequest(role_name="some example string", description="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRoleDescriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateRoleDescriptionRequest](amazon_iam/models/action_update_role_description_request.py) \| [ActionUpdateRoleDescriptionRequestDict](amazon_iam/models/action_update_role_description_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateRoleDescriptionErrorBody](amazon_iam/errors/update_role_description_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRoleDescriptionErrorBody](amazon_iam/errors/update_role_description_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_ssh_public_key(body: ActionUploadSshPublicKeyRequest | ActionUploadSshPublicKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UploadSshPublicKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads an SSH public key and associates it with the specified IAM user. The SSH public key uploaded by this operation can be used only for authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.upload_ssh_public_key(
    ActionUploadSshPublicKeyRequest(user_name="some example string", ssh_public_key_body="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadSshPublicKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.upload_ssh_public_key(
    ActionUploadSshPublicKeyRequest(user_name="some example string", ssh_public_key_body="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadSshPublicKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUploadSshPublicKeyRequest](amazon_iam/models/action_upload_ssh_public_key_request.py) \| [ActionUploadSshPublicKeyRequestDict](amazon_iam/models/action_upload_ssh_public_key_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UploadSshPublicKeyErrorBody](amazon_iam/errors/upload_ssh_public_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UploadSshPublicKeyErrorBody](amazon_iam/errors/upload_ssh_public_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_server_certificate(body: ActionUploadServerCertificateRequest | ActionUploadServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UploadServerCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads a server certificate entity for the Amazon Web Services account. The server certificate entity includes a public key certificate, a private key, and an optional certificate chain, which should all be PEM-encoded. We recommend that you use Certificate Manager to provision, manage, and deploy your server certificates. With ACM you can request a certificate, deploy it to Amazon Web Services resources, and let ACM handle certificate renewals for you. Certificates provided by ACM are free. For more information about using ACM, see the Certificate Manager User Guide. For more information about working with server certificates, see Working with server certificates in the IAM User Guide. This topic includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM. For information about the number of server certificates you can upload, see IAM and STS quotas in the IAM User Guide. Because the body of the public key certificate, private key, and the certificate chain can be large, you should use POST rather than GET when calling UploadServerCertificate. For information about setting up signatures and authorization through the API, see Signi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.upload_server_certificate(
    ActionUploadServerCertificateRequest(
        server_certificate_name="some example string",
        certificate_body="some example string",
        private_key="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadServerCertificateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.upload_server_certificate(
    ActionUploadServerCertificateRequest(
        server_certificate_name="some example string",
        certificate_body="some example string",
        private_key="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadServerCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUploadServerCertificateRequest](amazon_iam/models/action_upload_server_certificate_request.py) \| [ActionUploadServerCertificateRequestDict](amazon_iam/models/action_upload_server_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UploadServerCertificateErrorBody](amazon_iam/errors/upload_server_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UploadServerCertificateErrorBody](amazon_iam/errors/upload_server_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_signing_certificate(body: ActionUploadSigningCertificateRequest | ActionUploadSigningCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UploadSigningCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads an X.509 signing certificate and associates it with the specified IAM user. Some Amazon Web Services services require you to use certificates to validate requests that are signed with a corresponding private key. When you upload the certificate, its default status is Active. For information about when you would use an X.509 signing certificate, see Managing server certificates in IAM in the IAM User Guide. If the UserName is not specified, the IAM user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users. Because the body of an X.509 certificate can be large, you should use POST rather than GET when calling UploadSigningCertificate. For information about setting up signatures and authorization through the API, see Signing Amazon Web Services API requests in the Amazon Web Services General Reference. For general information about using the Query API with IAM, see Making query requests in t

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.upload_signing_certificate(
    ActionUploadSigningCertificateRequest(certificate_body="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadSigningCertificateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.upload_signing_certificate(
    ActionUploadSigningCertificateRequest(certificate_body="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadSigningCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUploadSigningCertificateRequest](amazon_iam/models/action_upload_signing_certificate_request.py) \| [ActionUploadSigningCertificateRequestDict](amazon_iam/models/action_upload_signing_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UploadSigningCertificateErrorBody](amazon_iam/errors/upload_signing_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UploadSigningCertificateErrorBody](amazon_iam/errors/upload_signing_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policies

> Source: [Policies](amazon_iam/apis/policies.py)

<details>
<summary><code>def attach_role_policy(body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachRolePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified managed policy to the specified IAM role. When you attach a managed policy to a role, the managed policy becomes part of the role's permission (access) policy. You cannot use a managed policy as the role's trust policy. The role's trust policy is created at the same time as the role, using CreateRole . You can update a role's trust policy using UpdateAssumerolePolicy . Use this operation to attach a managed policy to a role. To embed an inline policy in a role, use PutRolePolicy . For more information about policies, see Managed policies and inline policies in the IAM User Guide. As a best practice, you can validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.attach_role_policy(
    ActionAttachRolePolicyRequest(role_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachRolePolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.attach_role_policy(
    ActionAttachRolePolicyRequest(role_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachRolePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachRolePolicyRequest](amazon_iam/models/action_attach_role_policy_request.py) \| [ActionAttachRolePolicyRequestDict](amazon_iam/models/action_attach_role_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AttachRolePolicyErrorBody](amazon_iam/errors/attach_role_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachRolePolicyErrorBody](amazon_iam/errors/attach_role_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def attach_user_policy(body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachUserPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified managed policy to the specified user. You use this operation to attach a managed policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.attach_user_policy(
    ActionAttachUserPolicyRequest(user_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachUserPolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.attach_user_policy(
    ActionAttachUserPolicyRequest(user_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachUserPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachUserPolicyRequest](amazon_iam/models/action_attach_user_policy_request.py) \| [ActionAttachUserPolicyRequestDict](amazon_iam/models/action_attach_user_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AttachUserPolicyErrorBody](amazon_iam/errors/attach_user_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachUserPolicyErrorBody](amazon_iam/errors/attach_user_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_policy(body: ActionCreatePolicyRequest | ActionCreatePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new managed policy for your Amazon Web Services account. This operation creates a policy version with a version identifier of v1 and sets v1 as the policy's default version. For more information about policy versions, see Versioning for managed policies in the IAM User Guide. As a best practice, you can validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about managed policies in general, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.create_policy(
    ActionCreatePolicyRequest(policy_name="some example string", policy_document="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.create_policy(
    ActionCreatePolicyRequest(policy_name="some example string", policy_document="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreatePolicyRequest](amazon_iam/models/action_create_policy_request.py) \| [ActionCreatePolicyRequestDict](amazon_iam/models/action_create_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreatePolicyErrorBody](amazon_iam/errors/create_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePolicyErrorBody](amazon_iam/errors/create_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_policy(body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified managed policy. Before you can delete a managed policy, you must first detach the policy from all users, groups, and roles that it is attached to. In addition, you must delete all the policy's versions. The following steps describe the process for deleting a managed policy: Detach the policy from all users, groups, and roles that the policy is attached to, using DetachUserPolicy, DetachGroupPolicy, or DetachRolePolicy. To list all the users, groups, and roles that a policy is attached to, use ListEntitiesForPolicy. Delete all versions of the policy using DeletePolicyVersion. To list the policy's versions, use ListPolicyVersions. You cannot use DeletePolicyVersion to delete the version that is marked as the default version. You delete the policy's default version in the next step of the process. Delete the policy (this automatically deletes the policy's default version) using this operation. For information about managed policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.delete_policy(ActionDeletePolicyRequest(policy_arn="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.delete_policy(
    ActionDeletePolicyRequest(policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeletePolicyRequest](amazon_iam/models/action_delete_policy_request.py) \| [ActionDeletePolicyRequestDict](amazon_iam/models/action_delete_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeletePolicyErrorBody](amazon_iam/errors/delete_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePolicyErrorBody](amazon_iam/errors/delete_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_role_policy(body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachRolePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified managed policy from the specified role. A role can also have inline policies embedded with it. To delete an inline policy, use DeleteRolePolicy. For information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.detach_role_policy(
    ActionDetachRolePolicyRequest(role_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachRolePolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.detach_role_policy(
    ActionDetachRolePolicyRequest(role_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachRolePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachRolePolicyRequest](amazon_iam/models/action_detach_role_policy_request.py) \| [ActionDetachRolePolicyRequestDict](amazon_iam/models/action_detach_role_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DetachRolePolicyErrorBody](amazon_iam/errors/detach_role_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachRolePolicyErrorBody](amazon_iam/errors/detach_role_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_user_policy(body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachUserPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified managed policy from the specified user. A user can also have inline policies embedded with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.detach_user_policy(
    ActionDetachUserPolicyRequest(user_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachUserPolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.detach_user_policy(
    ActionDetachUserPolicyRequest(user_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachUserPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachUserPolicyRequest](amazon_iam/models/action_detach_user_policy_request.py) \| [ActionDetachUserPolicyRequestDict](amazon_iam/models/action_detach_user_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DetachUserPolicyErrorBody](amazon_iam/errors/detach_user_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachUserPolicyErrorBody](amazon_iam/errors/detach_user_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_policy(body: ActionGetPolicyRequest | ActionGetPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified managed policy, including the policy's default version and the total number of IAM users, groups, and roles to which the policy is attached. To retrieve the list of the specific users, groups, and roles that the policy is attached to, use ListEntitiesForPolicy. This operation returns metadata about the policy. To retrieve the actual policy document for a specific version of the policy, use GetPolicyVersion. This operation retrieves information about managed policies. To retrieve information about an inline policy that is embedded with an IAM user, group, or role, use GetUserPolicy, GetGroupPolicy, or GetRolePolicy. For more information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.get_policy(ActionGetPolicyRequest(policy_arn="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.get_policy(
    ActionGetPolicyRequest(policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetPolicyRequest](amazon_iam/models/action_get_policy_request.py) \| [ActionGetPolicyRequestDict](amazon_iam/models/action_get_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetPolicyErrorBody](amazon_iam/errors/get_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPolicyErrorBody](amazon_iam/errors/get_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policies(body: ActionListPoliciesRequest | ActionListPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the managed policies that are available in your Amazon Web Services account, including your own customer-defined managed policies and all Amazon Web Services managed policies. You can filter the list of policies that is returned using the optional OnlyAttached, Scope, and PathPrefix parameters. For example, to list only the customer managed policies in your Amazon Web Services account, set Scope to Local. To list only Amazon Web Services managed policies, set Scope to AWS. You can paginate the results using the MaxItems and Marker parameters. For more information about managed policies, see Managed policies and inline policies in the IAM User Guide. IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for a customer manged policy, see GetPolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.list_policies(ActionListPoliciesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPoliciesErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.list_policies(ActionListPoliciesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListPoliciesRequest](amazon_iam/models/action_list_policies_request.py) \| [ActionListPoliciesRequestDict](amazon_iam/models/action_list_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListPoliciesErrorBody](amazon_iam/errors/list_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPoliciesErrorBody](amazon_iam/errors/list_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_policy(body: ActionTagPolicyRequest | ActionTagPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an IAM customer managed policy. If a tag with the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only an IAM customer managed policy that has a specified tag attached. For examples of policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide. Amazon Web Services always interprets the tag Value as a single string. If you need to store

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.tag_policy(
    ActionTagPolicyRequest(
        policy_arn="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagPolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.tag_policy(
    ActionTagPolicyRequest(
        policy_arn="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTagPolicyRequest](amazon_iam/models/action_tag_policy_request.py) \| [ActionTagPolicyRequestDict](amazon_iam/models/action_tag_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [TagPolicyErrorBody](amazon_iam/errors/tag_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagPolicyErrorBody](amazon_iam/errors/tag_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_policy(body: ActionUntagPolicyRequest | ActionUntagPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the customer managed policy. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.untag_policy(
    ActionUntagPolicyRequest(policy_arn="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagPolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.untag_policy(
    ActionUntagPolicyRequest(policy_arn="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUntagPolicyRequest](amazon_iam/models/action_untag_policy_request.py) \| [ActionUntagPolicyRequestDict](amazon_iam/models/action_untag_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UntagPolicyErrorBody](amazon_iam/errors/untag_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagPolicyErrorBody](amazon_iam/errors/untag_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PolicyVersionApi

> Source: [PolicyVersionApi](amazon_iam/apis/policy_version_api.py)

<details>
<summary><code>def create_policy_version(body: ActionCreatePolicyVersionRequest | ActionCreatePolicyVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePolicyVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new version of the specified managed policy. To update a managed policy, you create a new policy version. A managed policy can have up to five versions. If the policy has five versions, you must delete an existing version using DeletePolicyVersion before you create a new version. Optionally, you can set the new version as the policy's default version. The default version is the version that is in effect for the IAM users, groups, and roles to which the policy is attached. For more information about managed policy versions, see Versioning for managed policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_version_api.with_raw_response.create_policy_version(
    ActionCreatePolicyVersionRequest(policy_arn="some example string", policy_document="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePolicyVersionErrorBody
```

**Async**

```python
result = await async_client.policy_version_api.with_raw_response.create_policy_version(
    ActionCreatePolicyVersionRequest(policy_arn="some example string", policy_document="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreatePolicyVersionRequest](amazon_iam/models/action_create_policy_version_request.py) \| [ActionCreatePolicyVersionRequestDict](amazon_iam/models/action_create_policy_version_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreatePolicyVersionErrorBody](amazon_iam/errors/create_policy_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePolicyVersionErrorBody](amazon_iam/errors/create_policy_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_policy_version(body: ActionDeletePolicyVersionRequest | ActionDeletePolicyVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePolicyVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified version from the specified managed policy. You cannot delete the default version from a policy using this operation. To delete the default version from a policy, use DeletePolicy. To find out which version of a policy is marked as the default version, use ListPolicyVersions. For information about versions for managed policies, see Versioning for managed policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_version_api.with_raw_response.delete_policy_version(
    ActionDeletePolicyVersionRequest(policy_arn="some example string", version_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyVersionErrorBody
```

**Async**

```python
result = await async_client.policy_version_api.with_raw_response.delete_policy_version(
    ActionDeletePolicyVersionRequest(policy_arn="some example string", version_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeletePolicyVersionRequest](amazon_iam/models/action_delete_policy_version_request.py) \| [ActionDeletePolicyVersionRequestDict](amazon_iam/models/action_delete_policy_version_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeletePolicyVersionErrorBody](amazon_iam/errors/delete_policy_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePolicyVersionErrorBody](amazon_iam/errors/delete_policy_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_policy_version(body: ActionGetPolicyVersionRequest | ActionGetPolicyVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPolicyVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified version of the specified managed policy, including the policy document. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically. To list the available versions for a policy, use ListPolicyVersions. This operation retrieves information about managed policies. To retrieve information about an inline policy that is embedded in a user, group, or role, use GetUserPolicy, GetGroupPolicy, or GetRolePolicy. For more information about the types of policies, see Managed policies and inline policies in the IAM User Guide. For more information about managed policy versions, see Versioning for managed policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_version_api.with_raw_response.get_policy_version(
    ActionGetPolicyVersionRequest(policy_arn="some example string", version_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyVersionErrorBody
```

**Async**

```python
result = await async_client.policy_version_api.with_raw_response.get_policy_version(
    ActionGetPolicyVersionRequest(policy_arn="some example string", version_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetPolicyVersionRequest](amazon_iam/models/action_get_policy_version_request.py) \| [ActionGetPolicyVersionRequestDict](amazon_iam/models/action_get_policy_version_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetPolicyVersionErrorBody](amazon_iam/errors/get_policy_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPolicyVersionErrorBody](amazon_iam/errors/get_policy_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policy_versions(body: ActionListPolicyVersionsRequest | ActionListPolicyVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPolicyVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about the versions of the specified managed policy, including the version that is currently set as the policy's default version. For more information about managed policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_version_api.with_raw_response.list_policy_versions(
    ActionListPolicyVersionsRequest(policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyVersionsErrorBody
```

**Async**

```python
result = await async_client.policy_version_api.with_raw_response.list_policy_versions(
    ActionListPolicyVersionsRequest(policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListPolicyVersionsRequest](amazon_iam/models/action_list_policy_versions_request.py) \| [ActionListPolicyVersionsRequestDict](amazon_iam/models/action_list_policy_versions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListPolicyVersionsErrorBody](amazon_iam/errors/list_policy_versions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPolicyVersionsErrorBody](amazon_iam/errors/list_policy_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Profile

> Source: [Profile](amazon_iam/apis/profile.py)

<details>
<summary><code>def create_profile2(*, body: ProfilesRequest | ProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ProfileDetailResponse, CreateProfile2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profile.with_raw_response.create_profile2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProfile2ErrorBody
```

**Async**

```python
result = await async_client.profile.with_raw_response.create_profile2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProfile2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ProfilesRequest](amazon_iam/models/profiles_request.py) \| [ProfilesRequestDict](amazon_iam/models/profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py), [CreateProfile2ErrorBody](amazon_iam/errors/create_profile2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProfile2ErrorBody](amazon_iam/errors/create_profile2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ProfileDetailResponse, DeleteProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a profile. Required permissions: rolesanywhere:DeleteProfile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profile.with_raw_response.delete_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProfileErrorBody
```

**Async**

```python
result = await async_client.profile.with_raw_response.delete_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | The unique identifier of the profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py), [DeleteProfileErrorBody](amazon_iam/errors/delete_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProfileErrorBody](amazon_iam/errors/delete_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ProfileDetailResponse, GetProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a profile. Required permissions: rolesanywhere:GetProfile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profile.with_raw_response.get_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

**Async**

```python
result = await async_client.profile.with_raw_response.get_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | The unique identifier of the profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py), [GetProfileErrorBody](amazon_iam/errors/get_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProfileErrorBody](amazon_iam/errors/get_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_profiles2(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProfilesResponse, ListProfiles2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions: rolesanywhere:ListProfiles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profile.with_raw_response.list_profiles2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProfilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfiles2ErrorBody
```

**Async**

```python
result = await async_client.profile.with_raw_response.list_profiles2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProfilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfiles2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of resources in the paginated list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ListProfilesResponse](amazon_iam/models/list_profiles_response.py), [ListProfiles2ErrorBody](amazon_iam/errors/list_profiles2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProfilesResponse](amazon_iam/models/list_profiles_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProfiles2ErrorBody](amazon_iam/errors/list_profiles2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_profile(profile_id: str, *, body: ProfileRequest | ProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ProfileDetailResponse, UpdateProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a profile, a list of the roles that IAM Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies. Required permissions: rolesanywhere:UpdateProfile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profile.with_raw_response.update_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProfileErrorBody
```

**Async**

```python
result = await async_client.profile.with_raw_response.update_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ProfileDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | The unique identifier of the profile. |
| <code>body</code> | <code>[ProfileRequest](amazon_iam/models/profile_request.py) \| [ProfileRequestDict](amazon_iam/models/profile_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py), [UpdateProfileErrorBody](amazon_iam/errors/update_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ProfileDetailResponse](amazon_iam/models/profile_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProfileErrorBody](amazon_iam/errors/update_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RolePolicy

> Source: [RolePolicy](amazon_iam/apis/role_policy.py)

<details>
<summary><code>def attach_role_policy2(body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachRolePolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified managed policy to the specified IAM role. When you attach a managed policy to a role, the managed policy becomes part of the role's permission (access) policy. You cannot use a managed policy as the role's trust policy. The role's trust policy is created at the same time as the role, using CreateRole . You can update a role's trust policy using UpdateAssumerolePolicy . Use this operation to attach a managed policy to a role. To embed an inline policy in a role, use PutRolePolicy . For more information about policies, see Managed policies and inline policies in the IAM User Guide. As a best practice, you can validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_policy.with_raw_response.attach_role_policy2(
    ActionAttachRolePolicyRequest(role_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachRolePolicy2ErrorBody
```

**Async**

```python
result = await async_client.role_policy.with_raw_response.attach_role_policy2(
    ActionAttachRolePolicyRequest(role_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachRolePolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachRolePolicyRequest](amazon_iam/models/action_attach_role_policy_request.py) \| [ActionAttachRolePolicyRequestDict](amazon_iam/models/action_attach_role_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AttachRolePolicy2ErrorBody](amazon_iam/errors/attach_role_policy2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachRolePolicy2ErrorBody](amazon_iam/errors/attach_role_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_role_policy(body: ActionDeleteRolePolicyRequest | ActionDeleteRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRolePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified inline policy that is embedded in the specified IAM role. A role can also have managed policies attached to it. To detach a managed policy from a role, use DetachRolePolicy. For more information about policies, refer to Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_policy.with_raw_response.delete_role_policy(
    ActionDeleteRolePolicyRequest(role_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRolePolicyErrorBody
```

**Async**

```python
result = await async_client.role_policy.with_raw_response.delete_role_policy(
    ActionDeleteRolePolicyRequest(role_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRolePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteRolePolicyRequest](amazon_iam/models/action_delete_role_policy_request.py) \| [ActionDeleteRolePolicyRequestDict](amazon_iam/models/action_delete_role_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteRolePolicyErrorBody](amazon_iam/errors/delete_role_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRolePolicyErrorBody](amazon_iam/errors/delete_role_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_role_policy2(body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachRolePolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified managed policy from the specified role. A role can also have inline policies embedded with it. To delete an inline policy, use DeleteRolePolicy. For information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_policy.with_raw_response.detach_role_policy2(
    ActionDetachRolePolicyRequest(role_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachRolePolicy2ErrorBody
```

**Async**

```python
result = await async_client.role_policy.with_raw_response.detach_role_policy2(
    ActionDetachRolePolicyRequest(role_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachRolePolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachRolePolicyRequest](amazon_iam/models/action_detach_role_policy_request.py) \| [ActionDetachRolePolicyRequestDict](amazon_iam/models/action_detach_role_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DetachRolePolicy2ErrorBody](amazon_iam/errors/detach_role_policy2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachRolePolicy2ErrorBody](amazon_iam/errors/detach_role_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_role_policy(body: ActionGetRolePolicyRequest | ActionGetRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRolePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the specified inline policy document that is embedded with the specified IAM role. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically. An IAM role can also have managed policies attached to it. To retrieve a managed policy document that is attached to a role, use GetPolicy to determine the policy's default version, then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed policies and inline policies in the IAM User Guide. For more information about roles, see IAM roles in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_policy.with_raw_response.get_role_policy(
    ActionGetRolePolicyRequest(role_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRolePolicyErrorBody
```

**Async**

```python
result = await async_client.role_policy.with_raw_response.get_role_policy(
    ActionGetRolePolicyRequest(role_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRolePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetRolePolicyRequest](amazon_iam/models/action_get_role_policy_request.py) \| [ActionGetRolePolicyRequestDict](amazon_iam/models/action_get_role_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetRolePolicyErrorBody](amazon_iam/errors/get_role_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRolePolicyErrorBody](amazon_iam/errors/get_role_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_role_policies(body: ActionListRolePoliciesRequest | ActionListRolePoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRolePoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the names of the inline policies that are embedded in the specified IAM role. An IAM role can also have managed policies attached to it. To list the managed policies that are attached to a role, use ListAttachedRolePolicies. For more information about policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline policies embedded with the specified role, the operation returns an empty list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_policy.with_raw_response.list_role_policies(
    ActionListRolePoliciesRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRolePoliciesErrorBody
```

**Async**

```python
result = await async_client.role_policy.with_raw_response.list_role_policies(
    ActionListRolePoliciesRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRolePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListRolePoliciesRequest](amazon_iam/models/action_list_role_policies_request.py) \| [ActionListRolePoliciesRequestDict](amazon_iam/models/action_list_role_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListRolePoliciesErrorBody](amazon_iam/errors/list_role_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRolePoliciesErrorBody](amazon_iam/errors/list_role_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_role_policy(body: ActionPutRolePolicyRequest | ActionPutRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRolePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates an inline policy document that is embedded in the specified IAM role. When you embed an inline policy in a role, the inline policy is used as part of the role's access (permissions) policy. The role's trust policy is created at the same time as the role, using CreateRole . You can update a role's trust policy using UpdateAssumeRolePolicy . For more information about roles, see IAM roles in the IAM User Guide. A role can also have a managed policy attached to it. To attach a managed policy to a role, use AttachRolePolicy . To create a new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies in the IAM User Guide. For information about the maximum number of inline policies that you can embed with a role, see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather than GET when calling PutRolePolicy. For general information about using the Query API with IAM, see Making query requests in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_policy.with_raw_response.put_role_policy(
    ActionPutRolePolicyRequest(
        role_name="some example string", policy_name="some example string", policy_document="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRolePolicyErrorBody
```

**Async**

```python
result = await async_client.role_policy.with_raw_response.put_role_policy(
    ActionPutRolePolicyRequest(
        role_name="some example string", policy_name="some example string", policy_document="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRolePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutRolePolicyRequest](amazon_iam/models/action_put_role_policy_request.py) \| [ActionPutRolePolicyRequestDict](amazon_iam/models/action_put_role_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [PutRolePolicyErrorBody](amazon_iam/errors/put_role_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRolePolicyErrorBody](amazon_iam/errors/put_role_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Roles

> Source: [Roles](amazon_iam/apis/roles.py)

<details>
<summary><code>def add_role_to_instance_profile(body: ActionAddRoleToInstanceProfileRequest | ActionAddRoleToInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddRoleToInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified IAM role to the specified instance profile. An instance profile can contain only one role, and this quota cannot be increased. You can remove the existing role and then add a different role to an instance profile. You must then wait for the change to appear across all of Amazon Web Services because of eventual consistency. To force the change, you must disassociate the instance profile and then associate the instance profile, or you can stop your instance and then restart it. The caller of this operation must be granted the PassRole permission on the IAM role by a permissions policy. When using the iam:AssociatedResourceArn condition in a policy to restrict the PassRole IAM action, special considerations apply if the policy is intended to define access for the AddRoleToInstanceProfile action. In this case, you cannot specify a Region or instance ID in the EC2 instance ARN. The ARN value must be arn:aws:ec2:*:CallerAccountId:instance/*. Using any other ARN value may lead to unexpected evaluation results. For more information about roles, see IAM roles in the IAM User Guide. For more information about instance profiles, see Using instance profiles in the IAM User G

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.add_role_to_instance_profile(
    ActionAddRoleToInstanceProfileRequest(instance_profile_name="some example string", role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddRoleToInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.add_role_to_instance_profile(
    ActionAddRoleToInstanceProfileRequest(instance_profile_name="some example string", role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddRoleToInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddRoleToInstanceProfileRequest](amazon_iam/models/action_add_role_to_instance_profile_request.py) \| [ActionAddRoleToInstanceProfileRequestDict](amazon_iam/models/action_add_role_to_instance_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AddRoleToInstanceProfileErrorBody](amazon_iam/errors/add_role_to_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddRoleToInstanceProfileErrorBody](amazon_iam/errors/add_role_to_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def assume_role2(body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssumeRole2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a set of temporary security credentials that you can use to access Amazon Web Services resources. These temporary credentials consist of an access key ID, a secret access key, and a security token. Typically, you use AssumeRole within your account or for cross-account access. For a comparison of AssumeRole with other API operations that produce temporary credentials, see Requesting Temporary Security Credentials and Compare STS credentials in the IAM User Guide. Permissions The temporary security credentials created by AssumeRole can be used to make API calls to any Amazon Web Services service with the following exception: You cannot call the Amazon Web Services STS GetFederationToken or GetSessionToken API operations. (Optional) You can pass inline or managed session policies to this operation. You can pass a single JSON policy document to use as an inline session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. Passing policies to this operation returns new temporary credentials. The resulting session's

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.assume_role2(
    ActionAssumeRoleRequest(role_arn="some example string", role_session_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRole2ErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.assume_role2(
    ActionAssumeRoleRequest(role_arn="some example string", role_session_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssumeRole2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAssumeRoleRequest](amazon_iam/models/action_assume_role_request.py) \| [ActionAssumeRoleRequestDict](amazon_iam/models/action_assume_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AssumeRole2ErrorBody](amazon_iam/errors/assume_role2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssumeRole2ErrorBody](amazon_iam/errors/assume_role2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_role(body: ActionCreateRoleRequest | ActionCreateRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new role for your Amazon Web Services account. For more information about roles, see IAM roles in the IAM User Guide. For information about quotas for role names and the number of roles you can create, see IAM and STS quotas in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.create_role(
    ActionCreateRoleRequest(role_name="some example string", assume_role_policy_document="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRoleErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.create_role(
    ActionCreateRoleRequest(role_name="some example string", assume_role_policy_document="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateRoleRequest](amazon_iam/models/action_create_role_request.py) \| [ActionCreateRoleRequestDict](amazon_iam/models/action_create_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateRoleErrorBody](amazon_iam/errors/create_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRoleErrorBody](amazon_iam/errors/create_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_role(body: ActionDeleteRoleRequest | ActionDeleteRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified role. Unlike the Amazon Web Services Management Console, when you delete a role programmatically, you must delete the items attached to the role manually, or the deletion fails. For more information, see Deleting an IAM role. Before attempting to delete a role, remove the following attached items: Inline policies (DeleteRolePolicy) Attached managed policies (DetachRolePolicy) Instance profile (RemoveRoleFromInstanceProfile) Optional – Delete instance profile after detaching from role for resource clean up (DeleteInstanceProfile) Make sure that you do not have any Amazon EC2 instances running with the role you are about to delete. Deleting a role or instance profile that is associated with a running instance will break any applications running on the instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.delete_role(ActionDeleteRoleRequest(role_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoleErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.delete_role(
    ActionDeleteRoleRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteRoleRequest](amazon_iam/models/action_delete_role_request.py) \| [ActionDeleteRoleRequestDict](amazon_iam/models/action_delete_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteRoleErrorBody](amazon_iam/errors/delete_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRoleErrorBody](amazon_iam/errors/delete_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_role(body: ActionGetRoleRequest | ActionGetRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified role, including the role's path, GUID, ARN, and the role's trust policy that grants permission to assume the role. For more information about roles, see IAM roles in the IAM User Guide. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.get_role(ActionGetRoleRequest(role_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoleErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.get_role(ActionGetRoleRequest(role_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetRoleRequest](amazon_iam/models/action_get_role_request.py) \| [ActionGetRoleRequestDict](amazon_iam/models/action_get_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetRoleErrorBody](amazon_iam/errors/get_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRoleErrorBody](amazon_iam/errors/get_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_roles(body: ActionListRolesRequest | ActionListRolesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRolesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the IAM roles that have the specified path prefix. If there are none, the operation returns an empty list. For more information about roles, see IAM roles in the IAM User Guide. IAM resource-listing operations return a subset of the available attributes for the resource. This operation does not return the following attributes, even though they are an attribute of the returned object: PermissionsBoundary RoleLastUsed Tags To view all of the information for a role, see GetRole. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.list_roles(ActionListRolesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRolesErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.list_roles(ActionListRolesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRolesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListRolesRequest](amazon_iam/models/action_list_roles_request.py) \| [ActionListRolesRequestDict](amazon_iam/models/action_list_roles_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListRolesErrorBody](amazon_iam/errors/list_roles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRolesErrorBody](amazon_iam/errors/list_roles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_role_from_instance_profile(body: ActionRemoveRoleFromInstanceProfileRequest | ActionRemoveRoleFromInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveRoleFromInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified IAM role from the specified Amazon EC2 instance profile. Make sure that you do not have any Amazon EC2 instances running with the role you are about to remove from the instance profile. Removing a role from an instance profile that is associated with a running instance might break any applications running on the instance. For more information about roles, see IAM roles in the IAM User Guide. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.remove_role_from_instance_profile(
    ActionRemoveRoleFromInstanceProfileRequest(
        instance_profile_name="some example string", role_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveRoleFromInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.remove_role_from_instance_profile(
    ActionRemoveRoleFromInstanceProfileRequest(
        instance_profile_name="some example string", role_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveRoleFromInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveRoleFromInstanceProfileRequest](amazon_iam/models/action_remove_role_from_instance_profile_request.py) \| [ActionRemoveRoleFromInstanceProfileRequestDict](amazon_iam/models/action_remove_role_from_instance_profile_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RemoveRoleFromInstanceProfileErrorBody](amazon_iam/errors/remove_role_from_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveRoleFromInstanceProfileErrorBody](amazon_iam/errors/remove_role_from_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_role(body: ActionTagRoleRequest | ActionTagRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an IAM role. The role can be a regular role or a service-linked role. If a tag with the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only an IAM role that has a specified tag attached. You can also restrict access to only those resources that have a certain tag attached. For examples of policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to help track which individuals and teams are using which Amazon Web Services resources. If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire req

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.tag_role(
    ActionTagRoleRequest(
        role_name="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagRoleErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.tag_role(
    ActionTagRoleRequest(
        role_name="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTagRoleRequest](amazon_iam/models/action_tag_role_request.py) \| [ActionTagRoleRequestDict](amazon_iam/models/action_tag_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [TagRoleErrorBody](amazon_iam/errors/tag_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagRoleErrorBody](amazon_iam/errors/tag_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_role(body: ActionUntagRoleRequest | ActionUntagRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the role. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.untag_role(
    ActionUntagRoleRequest(role_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagRoleErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.untag_role(
    ActionUntagRoleRequest(role_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUntagRoleRequest](amazon_iam/models/action_untag_role_request.py) \| [ActionUntagRoleRequestDict](amazon_iam/models/action_untag_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UntagRoleErrorBody](amazon_iam/errors/untag_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagRoleErrorBody](amazon_iam/errors/untag_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_role(body: ActionUpdateRoleRequest | ActionUpdateRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the description or maximum session duration setting of a role.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.roles.with_raw_response.update_role(ActionUpdateRoleRequest(role_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRoleErrorBody
```

**Async**

```python
result = await async_client.roles.with_raw_response.update_role(
    ActionUpdateRoleRequest(role_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateRoleRequest](amazon_iam/models/action_update_role_request.py) \| [ActionUpdateRoleRequestDict](amazon_iam/models/action_update_role_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateRoleErrorBody](amazon_iam/errors/update_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRoleErrorBody](amazon_iam/errors/update_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SamlProvider

> Source: [SamlProvider](amazon_iam/apis/saml_provider.py)

<details>
<summary><code>def create_saml_provider(body: ActionCreateSamlProviderRequest | ActionCreateSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateSamlProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IAM resource that describes an identity provider (IdP) that supports SAML 2.0. The SAML provider resource that you create with this operation can be used as a principal in an IAM role's trust policy. Such a policy can enable federated users who sign in using the SAML IdP to assume the role. You can create an IAM role that supports Web-based single sign-on (SSO) to the Amazon Web Services Management Console or one that supports API access to Amazon Web Services. When you create the SAML provider resource, you upload a SAML metadata document that you get from your IdP. That document includes the issuer's name, expiration information, and keys that can be used to validate the SAML authentication response (assertions) that the IdP sends. You must generate the metadata document using the identity management software that is used as your organization's IdP. This operation requires Signature Version 4. For more information, see Enabling SAML 2.0 federated users to access the Amazon Web Services Management Console and About SAML 2.0-based federation in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.saml_provider.with_raw_response.create_saml_provider(
    ActionCreateSamlProviderRequest(saml_metadata_document="some example string", name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSamlProviderErrorBody
```

**Async**

```python
result = await async_client.saml_provider.with_raw_response.create_saml_provider(
    ActionCreateSamlProviderRequest(saml_metadata_document="some example string", name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSamlProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateSamlProviderRequest](amazon_iam/models/action_create_saml_provider_request.py) \| [ActionCreateSamlProviderRequestDict](amazon_iam/models/action_create_saml_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateSamlProviderErrorBody](amazon_iam/errors/create_saml_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateSamlProviderErrorBody](amazon_iam/errors/create_saml_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_saml_provider(body: ActionDeleteSamlProviderRequest | ActionDeleteSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSamlProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a SAML provider resource in IAM. Deleting the provider resource from IAM does not update any roles that reference the SAML provider resource's ARN as a principal in their trust policies. Any attempt to assume a role that references a non-existent provider resource ARN fails. This operation requires Signature Version 4.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.saml_provider.with_raw_response.delete_saml_provider(
    ActionDeleteSamlProviderRequest(saml_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSamlProviderErrorBody
```

**Async**

```python
result = await async_client.saml_provider.with_raw_response.delete_saml_provider(
    ActionDeleteSamlProviderRequest(saml_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSamlProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteSamlProviderRequest](amazon_iam/models/action_delete_saml_provider_request.py) \| [ActionDeleteSamlProviderRequestDict](amazon_iam/models/action_delete_saml_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteSamlProviderErrorBody](amazon_iam/errors/delete_saml_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSamlProviderErrorBody](amazon_iam/errors/delete_saml_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_saml_provider(body: ActionGetSamlProviderRequest | ActionGetSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSamlProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the SAML provider metadocument that was uploaded when the IAM SAML provider resource object was created or updated. This operation requires Signature Version 4.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.saml_provider.with_raw_response.get_saml_provider(
    ActionGetSamlProviderRequest(saml_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSamlProviderErrorBody
```

**Async**

```python
result = await async_client.saml_provider.with_raw_response.get_saml_provider(
    ActionGetSamlProviderRequest(saml_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSamlProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetSamlProviderRequest](amazon_iam/models/action_get_saml_provider_request.py) \| [ActionGetSamlProviderRequestDict](amazon_iam/models/action_get_saml_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetSamlProviderErrorBody](amazon_iam/errors/get_saml_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSamlProviderErrorBody](amazon_iam/errors/get_saml_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_saml_providers(body: ActionListSamlProvidersRequest | ActionListSamlProvidersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSamlProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the SAML provider resource objects defined in IAM in the account. IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for a SAML provider, see GetSAMLProvider. This operation requires Signature Version 4.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.saml_provider.with_raw_response.list_saml_providers(ActionListSamlProvidersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSamlProvidersErrorBody
```

**Async**

```python
result = await async_client.saml_provider.with_raw_response.list_saml_providers(ActionListSamlProvidersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSamlProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListSamlProvidersRequest](amazon_iam/models/action_list_saml_providers_request.py) \| [ActionListSamlProvidersRequestDict](amazon_iam/models/action_list_saml_providers_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListSamlProvidersErrorBody](amazon_iam/errors/list_saml_providers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSamlProvidersErrorBody](amazon_iam/errors/list_saml_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_saml_provider(body: ActionTagSamlProviderRequest | ActionTagSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagSamlProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to a Security Assertion Markup Language (SAML) identity provider. For more information about these providers, see About SAML 2.0-based federation . If a tag with the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only a SAML identity provider that has a specified tag attached. For examples of policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. For more information about tagging, see Tagging IAM resources in the IA

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.saml_provider.with_raw_response.tag_saml_provider(
    ActionTagSamlProviderRequest(
        saml_provider_arn="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagSamlProviderErrorBody
```

**Async**

```python
result = await async_client.saml_provider.with_raw_response.tag_saml_provider(
    ActionTagSamlProviderRequest(
        saml_provider_arn="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagSamlProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTagSamlProviderRequest](amazon_iam/models/action_tag_saml_provider_request.py) \| [ActionTagSamlProviderRequestDict](amazon_iam/models/action_tag_saml_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [TagSamlProviderErrorBody](amazon_iam/errors/tag_saml_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagSamlProviderErrorBody](amazon_iam/errors/tag_saml_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_saml_provider(body: ActionUntagSamlProviderRequest | ActionUntagSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagSamlProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the specified Security Assertion Markup Language (SAML) identity provider in IAM. For more information about these providers, see About web identity federation. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.saml_provider.with_raw_response.untag_saml_provider(
    ActionUntagSamlProviderRequest(saml_provider_arn="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagSamlProviderErrorBody
```

**Async**

```python
result = await async_client.saml_provider.with_raw_response.untag_saml_provider(
    ActionUntagSamlProviderRequest(saml_provider_arn="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagSamlProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUntagSamlProviderRequest](amazon_iam/models/action_untag_saml_provider_request.py) \| [ActionUntagSamlProviderRequestDict](amazon_iam/models/action_untag_saml_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UntagSamlProviderErrorBody](amazon_iam/errors/untag_saml_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagSamlProviderErrorBody](amazon_iam/errors/untag_saml_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_saml_provider(body: ActionUpdateSamlProviderRequest | ActionUpdateSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSamlProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the metadata document, SAML encryption settings, and private keys for an existing SAML provider. To rotate private keys, add your new private key and then remove the old key in a separate request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.saml_provider.with_raw_response.update_saml_provider(
    ActionUpdateSamlProviderRequest(saml_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSamlProviderErrorBody
```

**Async**

```python
result = await async_client.saml_provider.with_raw_response.update_saml_provider(
    ActionUpdateSamlProviderRequest(saml_provider_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSamlProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateSamlProviderRequest](amazon_iam/models/action_update_saml_provider_request.py) \| [ActionUpdateSamlProviderRequestDict](amazon_iam/models/action_update_saml_provider_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateSamlProviderErrorBody](amazon_iam/errors/update_saml_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSamlProviderErrorBody](amazon_iam/errors/update_saml_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ServerCertificateApi

> Source: [ServerCertificateApi](amazon_iam/apis/server_certificate_api.py)

<details>
<summary><code>def delete_server_certificate(body: ActionDeleteServerCertificateRequest | ActionDeleteServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServerCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified server certificate. For more information about working with server certificates, see Working with server certificates in the IAM User Guide. This topic also includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM. If you are using a server certificate with Elastic Load Balancing, deleting the certificate could have implications for your application. If Elastic Load Balancing doesn't detect the deletion of bound certificates, it may continue to use the certificates. This could cause Elastic Load Balancing to stop accepting traffic. We recommend that you remove the reference to the certificate from Elastic Load Balancing before using this command to delete the certificate. For more information, see DeleteLoadBalancerListeners in the Elastic Load Balancing API Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_certificate_api.with_raw_response.delete_server_certificate(
    ActionDeleteServerCertificateRequest(server_certificate_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServerCertificateErrorBody
```

**Async**

```python
result = await async_client.server_certificate_api.with_raw_response.delete_server_certificate(
    ActionDeleteServerCertificateRequest(server_certificate_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServerCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteServerCertificateRequest](amazon_iam/models/action_delete_server_certificate_request.py) \| [ActionDeleteServerCertificateRequestDict](amazon_iam/models/action_delete_server_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteServerCertificateErrorBody](amazon_iam/errors/delete_server_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServerCertificateErrorBody](amazon_iam/errors/delete_server_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_server_certificate(body: ActionGetServerCertificateRequest | ActionGetServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetServerCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified server certificate stored in IAM. For more information about working with server certificates, see Working with server certificates in the IAM User Guide. This topic includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_certificate_api.with_raw_response.get_server_certificate(
    ActionGetServerCertificateRequest(server_certificate_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServerCertificateErrorBody
```

**Async**

```python
result = await async_client.server_certificate_api.with_raw_response.get_server_certificate(
    ActionGetServerCertificateRequest(server_certificate_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServerCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetServerCertificateRequest](amazon_iam/models/action_get_server_certificate_request.py) \| [ActionGetServerCertificateRequestDict](amazon_iam/models/action_get_server_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetServerCertificateErrorBody](amazon_iam/errors/get_server_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetServerCertificateErrorBody](amazon_iam/errors/get_server_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_server_certificates(body: ActionListServerCertificatesRequest | ActionListServerCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListServerCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the server certificates stored in IAM that have the specified path prefix. If none exist, the operation returns an empty list. You can paginate the results using the MaxItems and Marker parameters. For more information about working with server certificates, see Working with server certificates in the IAM User Guide. This topic also includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM. IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for a servercertificate, see GetServerCertificate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_certificate_api.with_raw_response.list_server_certificates(ActionListServerCertificatesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServerCertificatesErrorBody
```

**Async**

```python
result = await async_client.server_certificate_api.with_raw_response.list_server_certificates(
    ActionListServerCertificatesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServerCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListServerCertificatesRequest](amazon_iam/models/action_list_server_certificates_request.py) \| [ActionListServerCertificatesRequestDict](amazon_iam/models/action_list_server_certificates_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListServerCertificatesErrorBody](amazon_iam/errors/list_server_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListServerCertificatesErrorBody](amazon_iam/errors/list_server_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_server_certificate(body: ActionTagServerCertificateRequest | ActionTagServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagServerCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an IAM server certificate. If a tag with the same key name already exists, then that tag is overwritten with the new value. For certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information about IAM server certificates, Working with server certificates in the IAM User Guide. A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to restrict access to only a server certificate that has a specified tag attached. For examples of policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to hel

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_certificate_api.with_raw_response.tag_server_certificate(
    ActionTagServerCertificateRequest(
        server_certificate_name="some example string",
        tags=[TagModel(key="some example string", value="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagServerCertificateErrorBody
```

**Async**

```python
result = await async_client.server_certificate_api.with_raw_response.tag_server_certificate(
    ActionTagServerCertificateRequest(
        server_certificate_name="some example string",
        tags=[TagModel(key="some example string", value="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagServerCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTagServerCertificateRequest](amazon_iam/models/action_tag_server_certificate_request.py) \| [ActionTagServerCertificateRequestDict](amazon_iam/models/action_tag_server_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [TagServerCertificateErrorBody](amazon_iam/errors/tag_server_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagServerCertificateErrorBody](amazon_iam/errors/tag_server_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_server_certificate(body: ActionUntagServerCertificateRequest | ActionUntagServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagServerCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the IAM server certificate. For more information about tagging, see Tagging IAM resources in the IAM User Guide. For certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information about IAM server certificates, Working with server certificates in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_certificate_api.with_raw_response.untag_server_certificate(
    ActionUntagServerCertificateRequest(server_certificate_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagServerCertificateErrorBody
```

**Async**

```python
result = await async_client.server_certificate_api.with_raw_response.untag_server_certificate(
    ActionUntagServerCertificateRequest(server_certificate_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagServerCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUntagServerCertificateRequest](amazon_iam/models/action_untag_server_certificate_request.py) \| [ActionUntagServerCertificateRequestDict](amazon_iam/models/action_untag_server_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UntagServerCertificateErrorBody](amazon_iam/errors/untag_server_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagServerCertificateErrorBody](amazon_iam/errors/untag_server_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_server_certificate(body: ActionUpdateServerCertificateRequest | ActionUpdateServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateServerCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name and/or the path of the specified server certificate stored in IAM. For more information about working with server certificates, see Working with server certificates in the IAM User Guide. This topic also includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM. You should understand the implications of changing a server certificate's path or name. For more information, see Renaming a server certificate in the IAM User Guide. The person making the request (the principal), must have permission to change the server certificate with the old name and the new name. For example, to change the certificate named ProductionCert to ProdCert, the principal must have a policy that allows them to update both certificates. If the principal has permission to update the ProductionCert group, but not the ProdCert certificate, then the update fails. For more information about permissions, see Access management in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.server_certificate_api.with_raw_response.update_server_certificate(
    ActionUpdateServerCertificateRequest(server_certificate_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServerCertificateErrorBody
```

**Async**

```python
result = await async_client.server_certificate_api.with_raw_response.update_server_certificate(
    ActionUpdateServerCertificateRequest(server_certificate_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServerCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateServerCertificateRequest](amazon_iam/models/action_update_server_certificate_request.py) \| [ActionUpdateServerCertificateRequestDict](amazon_iam/models/action_update_server_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateServerCertificateErrorBody](amazon_iam/errors/update_server_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateServerCertificateErrorBody](amazon_iam/errors/update_server_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ServiceLastAccessedDetail

> Source: [ServiceLastAccessedDetail](amazon_iam/apis/service_last_accessed_detail.py)

<details>
<summary><code>def generate_service_last_accessed_details(body: ActionGenerateServiceLastAccessedDetailsRequest | ActionGenerateServiceLastAccessedDetailsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateServiceLastAccessedDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last used in an attempt to access Amazon Web Services services. Recent activity usually appears within four hours. IAM reports activity for at least the last 400 days, or less if your Region began supporting this feature within the last year. For more information, see Regions where data is tracked. For more information about services and actions for which action last accessed information is displayed, see IAM action last accessed information services and actions. The service last accessed data includes all attempts to access an Amazon Web Services API, not just the successful ones. This includes all attempts that were made using the Amazon Web Services Management Console, the Amazon Web Services API through any of the SDKs, or any of the command line tools. An unexpected entry in the service last accessed data does not mean that your account has been compromised, because the request might have been denied. Refer to your CloudTrail logs as the authoritative source for information about all API calls and whether they were successful or denied access. For more information, see Loggin

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_last_accessed_detail.with_raw_response.generate_service_last_accessed_details(
    ActionGenerateServiceLastAccessedDetailsRequest(arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateServiceLastAccessedDetailsErrorBody
```

**Async**

```python
result = await async_client.service_last_accessed_detail.with_raw_response.generate_service_last_accessed_details(
    ActionGenerateServiceLastAccessedDetailsRequest(arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateServiceLastAccessedDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGenerateServiceLastAccessedDetailsRequest](amazon_iam/models/action_generate_service_last_accessed_details_request.py) \| [ActionGenerateServiceLastAccessedDetailsRequestDict](amazon_iam/models/action_generate_service_last_accessed_details_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GenerateServiceLastAccessedDetailsErrorBody](amazon_iam/errors/generate_service_last_accessed_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateServiceLastAccessedDetailsErrorBody](amazon_iam/errors/generate_service_last_accessed_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_last_accessed_details(body: ActionGetServiceLastAccessedDetailsRequest | ActionGetServiceLastAccessedDetailsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetServiceLastAccessedDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a service last accessed report that was created using the GenerateServiceLastAccessedDetails operation. You can use the JobId parameter in GetServiceLastAccessedDetails to retrieve the status of your report job. When the report is complete, you can retrieve the generated report. The report includes a list of Amazon Web Services services that the resource (user, group, role, or managed policy) can access. Service last accessed data does not use other policy types when determining whether a resource could access a service. These other policy types include resource-based policies, access control lists, Organizations policies, IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about the evaluation of policy types, see Evaluating policies in the IAM User Guide. For each service that the resource could access using permissions policies, the operation returns details about the most recent access attempt. If there was no attempt, the service is listed without details about the most recent attempt to access the service. If the operation fails, the GetServiceLastAccessedDetails operation returns the reason that it failed. Th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_last_accessed_detail.with_raw_response.get_service_last_accessed_details(
    ActionGetServiceLastAccessedDetailsRequest(job_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceLastAccessedDetailsErrorBody
```

**Async**

```python
result = await async_client.service_last_accessed_detail.with_raw_response.get_service_last_accessed_details(
    ActionGetServiceLastAccessedDetailsRequest(job_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceLastAccessedDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetServiceLastAccessedDetailsRequest](amazon_iam/models/action_get_service_last_accessed_details_request.py) \| [ActionGetServiceLastAccessedDetailsRequestDict](amazon_iam/models/action_get_service_last_accessed_details_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetServiceLastAccessedDetailsErrorBody](amazon_iam/errors/get_service_last_accessed_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetServiceLastAccessedDetailsErrorBody](amazon_iam/errors/get_service_last_accessed_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_last_accessed_details_with_entities(body: ActionGetServiceLastAccessedDetailsWithEntitiesRequest | ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetServiceLastAccessedDetailsWithEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

After you generate a group or policy report using the GenerateServiceLastAccessedDetails operation, you can use the JobId parameter in GetServiceLastAccessedDetailsWithEntities. This operation retrieves the status of your report job and a list of entities that could have used group or policy permissions to access the specified service. Group – For a group report, this operation returns a list of users in the group that could have used the group’s policies in an attempt to access the service. Policy – For a policy report, this operation returns a list of entities (users or roles) that could have used the policy in an attempt to access the service. You can also use this operation for user or role reports to retrieve details about those entities. If the operation fails, the GetServiceLastAccessedDetailsWithEntities operation returns the reason that it failed. By default, the list of associated entities is sorted by date, with the most recent access listed first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_last_accessed_detail.with_raw_response.get_service_last_accessed_details_with_entities(
    ActionGetServiceLastAccessedDetailsWithEntitiesRequest(
        job_id="some example string", service_namespace="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceLastAccessedDetailsWithEntitiesErrorBody
```

**Async**

```python
result = await async_client.service_last_accessed_detail.with_raw_response.get_service_last_accessed_details_with_entities(
    ActionGetServiceLastAccessedDetailsWithEntitiesRequest(
        job_id="some example string", service_namespace="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceLastAccessedDetailsWithEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetServiceLastAccessedDetailsWithEntitiesRequest](amazon_iam/models/action_get_service_last_accessed_details_with_entities_request.py) \| [ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict](amazon_iam/models/action_get_service_last_accessed_details_with_entities_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetServiceLastAccessedDetailsWithEntitiesErrorBody](amazon_iam/errors/get_service_last_accessed_details_with_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetServiceLastAccessedDetailsWithEntitiesErrorBody](amazon_iam/errors/get_service_last_accessed_details_with_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ServiceSpecificCredentialApi

> Source: [ServiceSpecificCredentialApi](amazon_iam/apis/service_specific_credential_api.py)

<details>
<summary><code>def create_service_specific_credential(body: ActionCreateServiceSpecificCredentialRequest | ActionCreateServiceSpecificCredentialRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateServiceSpecificCredentialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a set of credentials consisting of a user name and password that can be used to access the service specified in the request. These credentials are generated by IAM, and can be used only for the specified service. You can have a maximum of two sets of service-specific credentials for each supported service per user. You can reset the password to a new service-generated value by calling ResetServiceSpecificCredential. For more information about using service-specific credentials to authenticate to an Amazon Web Services service, refer to the following docs: For service-specific credentials with CodeCommit, refer to IAM credentials for CodeCommit: Git credentials, SSH keys, and Amazon Web Services access keys in the IAM User Guide. For service-specific credentials with Amazon Keyspaces (for Apache Cassandra), refer to Use IAM with Amazon Keyspaces (for Apache Cassandra) in the IAM User Guide. For services that support long-term API keys, refer to API keys for Amazon Web Services services in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_specific_credential_api.with_raw_response.create_service_specific_credential(
    ActionCreateServiceSpecificCredentialRequest(user_name="some example string", service_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceSpecificCredentialErrorBody
```

**Async**

```python
result = await async_client.service_specific_credential_api.with_raw_response.create_service_specific_credential(
    ActionCreateServiceSpecificCredentialRequest(user_name="some example string", service_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceSpecificCredentialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateServiceSpecificCredentialRequest](amazon_iam/models/action_create_service_specific_credential_request.py) \| [ActionCreateServiceSpecificCredentialRequestDict](amazon_iam/models/action_create_service_specific_credential_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateServiceSpecificCredentialErrorBody](amazon_iam/errors/create_service_specific_credential_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateServiceSpecificCredentialErrorBody](amazon_iam/errors/create_service_specific_credential_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_service_specific_credential(body: ActionDeleteServiceSpecificCredentialRequest | ActionDeleteServiceSpecificCredentialRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServiceSpecificCredentialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified service-specific credential.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_specific_credential_api.with_raw_response.delete_service_specific_credential(
    ActionDeleteServiceSpecificCredentialRequest(service_specific_credential_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceSpecificCredentialErrorBody
```

**Async**

```python
result = await async_client.service_specific_credential_api.with_raw_response.delete_service_specific_credential(
    ActionDeleteServiceSpecificCredentialRequest(service_specific_credential_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceSpecificCredentialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteServiceSpecificCredentialRequest](amazon_iam/models/action_delete_service_specific_credential_request.py) \| [ActionDeleteServiceSpecificCredentialRequestDict](amazon_iam/models/action_delete_service_specific_credential_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteServiceSpecificCredentialErrorBody](amazon_iam/errors/delete_service_specific_credential_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServiceSpecificCredentialErrorBody](amazon_iam/errors/delete_service_specific_credential_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_specific_credentials(body: ActionListServiceSpecificCredentialsRequest | ActionListServiceSpecificCredentialsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListServiceSpecificCredentialsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the service-specific credentials associated with the specified IAM user. If none exists, the operation returns an empty list. The service-specific credentials returned by this operation are used only for authenticating the IAM user to a specific service. For more information about using service-specific credentials to authenticate to an Amazon Web Services service, refer to the following docs: For service-specific credentials with CodeCommit, refer to IAM credentials for CodeCommit: Git credentials, SSH keys, and Amazon Web Services access keys in the IAM User Guide. For service-specific credentials with Amazon Keyspaces (for Apache Cassandra), refer to Use IAM with Amazon Keyspaces (for Apache Cassandra) in the IAM User Guide. For services that support long-term API keys, refer to API keys for Amazon Web Services services in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_specific_credential_api.with_raw_response.list_service_specific_credentials(
    ActionListServiceSpecificCredentialsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceSpecificCredentialsErrorBody
```

**Async**

```python
result = await async_client.service_specific_credential_api.with_raw_response.list_service_specific_credentials(
    ActionListServiceSpecificCredentialsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceSpecificCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListServiceSpecificCredentialsRequest](amazon_iam/models/action_list_service_specific_credentials_request.py) \| [ActionListServiceSpecificCredentialsRequestDict](amazon_iam/models/action_list_service_specific_credentials_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListServiceSpecificCredentialsErrorBody](amazon_iam/errors/list_service_specific_credentials_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListServiceSpecificCredentialsErrorBody](amazon_iam/errors/list_service_specific_credentials_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_service_specific_credential(body: ActionResetServiceSpecificCredentialRequest | ActionResetServiceSpecificCredentialRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResetServiceSpecificCredentialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resets the password for a service-specific credential. The new password is Amazon Web Services generated and cryptographically strong. It cannot be configured by the user. Resetting the password immediately invalidates the previous password associated with this user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_specific_credential_api.with_raw_response.reset_service_specific_credential(
    ActionResetServiceSpecificCredentialRequest(service_specific_credential_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetServiceSpecificCredentialErrorBody
```

**Async**

```python
result = await async_client.service_specific_credential_api.with_raw_response.reset_service_specific_credential(
    ActionResetServiceSpecificCredentialRequest(service_specific_credential_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetServiceSpecificCredentialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionResetServiceSpecificCredentialRequest](amazon_iam/models/action_reset_service_specific_credential_request.py) \| [ActionResetServiceSpecificCredentialRequestDict](amazon_iam/models/action_reset_service_specific_credential_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ResetServiceSpecificCredentialErrorBody](amazon_iam/errors/reset_service_specific_credential_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResetServiceSpecificCredentialErrorBody](amazon_iam/errors/reset_service_specific_credential_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service_specific_credential(body: ActionUpdateServiceSpecificCredentialRequest | ActionUpdateServiceSpecificCredentialRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateServiceSpecificCredentialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the status of a service-specific credential to Active or Inactive. Service-specific credentials that are inactive cannot be used for authentication to the service. This operation can be used to disable a user's service-specific credential as part of a credential rotation work flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_specific_credential_api.with_raw_response.update_service_specific_credential(
    ActionUpdateServiceSpecificCredentialRequest(
        service_specific_credential_id="some example string", status=StatusVariantFsloml.ACTIVE
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceSpecificCredentialErrorBody
```

**Async**

```python
result = await async_client.service_specific_credential_api.with_raw_response.update_service_specific_credential(
    ActionUpdateServiceSpecificCredentialRequest(
        service_specific_credential_id="some example string", status=StatusVariantFsloml.ACTIVE
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceSpecificCredentialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateServiceSpecificCredentialRequest](amazon_iam/models/action_update_service_specific_credential_request.py) \| [ActionUpdateServiceSpecificCredentialRequestDict](amazon_iam/models/action_update_service_specific_credential_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateServiceSpecificCredentialErrorBody](amazon_iam/errors/update_service_specific_credential_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateServiceSpecificCredentialErrorBody](amazon_iam/errors/update_service_specific_credential_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SigningCertificateApi

> Source: [SigningCertificateApi](amazon_iam/apis/signing_certificate_api.py)

<details>
<summary><code>def delete_signing_certificate(body: ActionDeleteSigningCertificateRequest | ActionDeleteSigningCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSigningCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a signing certificate associated with the specified IAM user. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated IAM users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signing_certificate_api.with_raw_response.delete_signing_certificate(
    ActionDeleteSigningCertificateRequest(certificate_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSigningCertificateErrorBody
```

**Async**

```python
result = await async_client.signing_certificate_api.with_raw_response.delete_signing_certificate(
    ActionDeleteSigningCertificateRequest(certificate_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSigningCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteSigningCertificateRequest](amazon_iam/models/action_delete_signing_certificate_request.py) \| [ActionDeleteSigningCertificateRequestDict](amazon_iam/models/action_delete_signing_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteSigningCertificateErrorBody](amazon_iam/errors/delete_signing_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSigningCertificateErrorBody](amazon_iam/errors/delete_signing_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_signing_certificates(body: ActionListSigningCertificatesRequest | ActionListSigningCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSigningCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the signing certificates associated with the specified IAM user. If none exists, the operation returns an empty list. Although each user is limited to a small number of signing certificates, you can still paginate the results using the MaxItems and Marker parameters. If the UserName field is not specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request for this operation. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signing_certificate_api.with_raw_response.list_signing_certificates(
    ActionListSigningCertificatesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSigningCertificatesErrorBody
```

**Async**

```python
result = await async_client.signing_certificate_api.with_raw_response.list_signing_certificates(
    ActionListSigningCertificatesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSigningCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListSigningCertificatesRequest](amazon_iam/models/action_list_signing_certificates_request.py) \| [ActionListSigningCertificatesRequestDict](amazon_iam/models/action_list_signing_certificates_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListSigningCertificatesErrorBody](amazon_iam/errors/list_signing_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSigningCertificatesErrorBody](amazon_iam/errors/list_signing_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_signing_certificate(body: ActionUpdateSigningCertificateRequest | ActionUpdateSigningCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSigningCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the status of the specified user signing certificate from active to disabled, or vice versa. This operation can be used to disable an IAM user's signing certificate as part of a certificate rotation work flow. If the UserName field is not specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signing_certificate_api.with_raw_response.update_signing_certificate(
    ActionUpdateSigningCertificateRequest(certificate_id="some example string", status=StatusVariantTpbctm.ACTIVE)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSigningCertificateErrorBody
```

**Async**

```python
result = await async_client.signing_certificate_api.with_raw_response.update_signing_certificate(
    ActionUpdateSigningCertificateRequest(certificate_id="some example string", status=StatusVariantTpbctm.ACTIVE)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSigningCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateSigningCertificateRequest](amazon_iam/models/action_update_signing_certificate_request.py) \| [ActionUpdateSigningCertificateRequestDict](amazon_iam/models/action_update_signing_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateSigningCertificateErrorBody](amazon_iam/errors/update_signing_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSigningCertificateErrorBody](amazon_iam/errors/update_signing_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SshPublicKeyApi

> Source: [SshPublicKeyApi](amazon_iam/apis/ssh_public_key_api.py)

<details>
<summary><code>def delete_ssh_public_key(body: ActionDeleteSshPublicKeyRequest | ActionDeleteSshPublicKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSshPublicKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified SSH public key. The SSH public key deleted by this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ssh_public_key_api.with_raw_response.delete_ssh_public_key(
    ActionDeleteSshPublicKeyRequest(user_name="some example string", ssh_public_key_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSshPublicKeyErrorBody
```

**Async**

```python
result = await async_client.ssh_public_key_api.with_raw_response.delete_ssh_public_key(
    ActionDeleteSshPublicKeyRequest(user_name="some example string", ssh_public_key_id="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSshPublicKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteSshPublicKeyRequest](amazon_iam/models/action_delete_ssh_public_key_request.py) \| [ActionDeleteSshPublicKeyRequestDict](amazon_iam/models/action_delete_ssh_public_key_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteSshPublicKeyErrorBody](amazon_iam/errors/delete_ssh_public_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSshPublicKeyErrorBody](amazon_iam/errors/delete_ssh_public_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ssh_public_key(body: ActionGetSshPublicKeyRequest | ActionGetSshPublicKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSshPublicKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the specified SSH public key, including metadata about the key. The SSH public key retrieved by this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ssh_public_key_api.with_raw_response.get_ssh_public_key(
    ActionGetSshPublicKeyRequest(
        user_name="some example string", ssh_public_key_id="some example string", encoding=Encoding.SSH
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSshPublicKeyErrorBody
```

**Async**

```python
result = await async_client.ssh_public_key_api.with_raw_response.get_ssh_public_key(
    ActionGetSshPublicKeyRequest(
        user_name="some example string", ssh_public_key_id="some example string", encoding=Encoding.SSH
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSshPublicKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetSshPublicKeyRequest](amazon_iam/models/action_get_ssh_public_key_request.py) \| [ActionGetSshPublicKeyRequestDict](amazon_iam/models/action_get_ssh_public_key_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetSshPublicKeyErrorBody](amazon_iam/errors/get_ssh_public_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSshPublicKeyErrorBody](amazon_iam/errors/get_ssh_public_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ssh_public_keys(body: ActionListSshPublicKeysRequest | ActionListSshPublicKeysRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSshPublicKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the SSH public keys associated with the specified IAM user. If none exists, the operation returns an empty list. The SSH public keys returned by this operation are used only for authenticating the IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide. Although each user is limited to a small number of keys, you can still paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ssh_public_key_api.with_raw_response.list_ssh_public_keys(ActionListSshPublicKeysRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSshPublicKeysErrorBody
```

**Async**

```python
result = await async_client.ssh_public_key_api.with_raw_response.list_ssh_public_keys(ActionListSshPublicKeysRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSshPublicKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListSshPublicKeysRequest](amazon_iam/models/action_list_ssh_public_keys_request.py) \| [ActionListSshPublicKeysRequestDict](amazon_iam/models/action_list_ssh_public_keys_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListSshPublicKeysErrorBody](amazon_iam/errors/list_ssh_public_keys_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSshPublicKeysErrorBody](amazon_iam/errors/list_ssh_public_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ssh_public_key(body: ActionUpdateSshPublicKeyRequest | ActionUpdateSshPublicKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSshPublicKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the status of an IAM user's SSH public key to active or inactive. SSH public keys that are inactive cannot be used for authentication. This operation can be used to disable a user's SSH public key as part of a key rotation work flow. The SSH public key affected by this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ssh_public_key_api.with_raw_response.update_ssh_public_key(
    ActionUpdateSshPublicKeyRequest(
        user_name="some example string", ssh_public_key_id="some example string", status=StatusVariantJnmtou.ACTIVE
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSshPublicKeyErrorBody
```

**Async**

```python
result = await async_client.ssh_public_key_api.with_raw_response.update_ssh_public_key(
    ActionUpdateSshPublicKeyRequest(
        user_name="some example string", ssh_public_key_id="some example string", status=StatusVariantJnmtou.ACTIVE
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSshPublicKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateSshPublicKeyRequest](amazon_iam/models/action_update_ssh_public_key_request.py) \| [ActionUpdateSshPublicKeyRequestDict](amazon_iam/models/action_update_ssh_public_key_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateSshPublicKeyErrorBody](amazon_iam/errors/update_ssh_public_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSshPublicKeyErrorBody](amazon_iam/errors/update_ssh_public_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Trustanchor

> Source: [Trustanchor](amazon_iam/apis/trustanchor.py)

<details>
<summary><code>def create_trust_anchor2(*, body: TrustanchorsRequest | TrustanchorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustAnchorDetailResponse, CreateTrustAnchor2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials. Required permissions: rolesanywhere:CreateTrustAnchor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustanchor.with_raw_response.create_trust_anchor2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustAnchor2ErrorBody
```

**Async**

```python
result = await async_client.trustanchor.with_raw_response.create_trust_anchor2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustAnchor2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TrustanchorsRequest](amazon_iam/models/trustanchors_request.py) \| [TrustanchorsRequestDict](amazon_iam/models/trustanchors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py), [CreateTrustAnchor2ErrorBody](amazon_iam/errors/create_trust_anchor2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTrustAnchor2ErrorBody](amazon_iam/errors/create_trust_anchor2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_trust_anchor(trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustAnchorDetailResponse, DeleteTrustAnchorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a trust anchor. Required permissions: rolesanywhere:DeleteTrustAnchor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustanchor.with_raw_response.delete_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustAnchorErrorBody
```

**Async**

```python
result = await async_client.trustanchor.with_raw_response.delete_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustAnchorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>trust_anchor_id</code> | <code>str</code> | The unique identifier of the trust anchor. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py), [DeleteTrustAnchorErrorBody](amazon_iam/errors/delete_trust_anchor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteTrustAnchorErrorBody](amazon_iam/errors/delete_trust_anchor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trust_anchor(trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustAnchorDetailResponse, GetTrustAnchorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a trust anchor. Required permissions: rolesanywhere:GetTrustAnchor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustanchor.with_raw_response.get_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustAnchorErrorBody
```

**Async**

```python
result = await async_client.trustanchor.with_raw_response.get_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustAnchorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>trust_anchor_id</code> | <code>str</code> | The unique identifier of the trust anchor. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py), [GetTrustAnchorErrorBody](amazon_iam/errors/get_trust_anchor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTrustAnchorErrorBody](amazon_iam/errors/get_trust_anchor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_trust_anchors2(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTrustAnchorsResponse, ListTrustAnchors2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions: rolesanywhere:ListTrustAnchors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustanchor.with_raw_response.list_trust_anchors2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrustAnchorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrustAnchors2ErrorBody
```

**Async**

```python
result = await async_client.trustanchor.with_raw_response.list_trust_anchors2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrustAnchorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrustAnchors2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of resources in the paginated list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[ListTrustAnchorsResponse](amazon_iam/models/list_trust_anchors_response.py), [ListTrustAnchors2ErrorBody](amazon_iam/errors/list_trust_anchors2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTrustAnchorsResponse](amazon_iam/models/list_trust_anchors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTrustAnchors2ErrorBody](amazon_iam/errors/list_trust_anchors2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_trust_anchor(trust_anchor_id: str, *, body: TrustanchorRequest | TrustanchorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrustAnchorDetailResponse, UpdateTrustAnchorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a trust anchor. You establish trust between IAM Roles Anywhere and your certificate authority (CA) by configuring a trust anchor. You can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials. Required permissions: rolesanywhere:UpdateTrustAnchor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustanchor.with_raw_response.update_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrustAnchorErrorBody
```

**Async**

```python
result = await async_client.trustanchor.with_raw_response.update_trust_anchor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrustAnchorDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrustAnchorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>trust_anchor_id</code> | <code>str</code> | The unique identifier of the trust anchor. |
| <code>body</code> | <code>[TrustanchorRequest](amazon_iam/models/trustanchor_request.py) \| [TrustanchorRequestDict](amazon_iam/models/trustanchor_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py), [UpdateTrustAnchorErrorBody](amazon_iam/errors/update_trust_anchor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrustAnchorDetailResponse](amazon_iam/models/trust_anchor_detail_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateTrustAnchorErrorBody](amazon_iam/errors/update_trust_anchor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iam/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iam/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam/models/resource_not_found_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_iam/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UserPolicy

> Source: [UserPolicy](amazon_iam/apis/user_policy.py)

<details>
<summary><code>def attach_user_policy2(body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachUserPolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified managed policy to the specified user. You use this operation to attach a managed policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_policy.with_raw_response.attach_user_policy2(
    ActionAttachUserPolicyRequest(user_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachUserPolicy2ErrorBody
```

**Async**

```python
result = await async_client.user_policy.with_raw_response.attach_user_policy2(
    ActionAttachUserPolicyRequest(user_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachUserPolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachUserPolicyRequest](amazon_iam/models/action_attach_user_policy_request.py) \| [ActionAttachUserPolicyRequestDict](amazon_iam/models/action_attach_user_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AttachUserPolicy2ErrorBody](amazon_iam/errors/attach_user_policy2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachUserPolicy2ErrorBody](amazon_iam/errors/attach_user_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_policy(body: ActionDeleteUserPolicyRequest | ActionDeleteUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified inline policy that is embedded in the specified IAM user. A user can also have managed policies attached to it. To detach a managed policy from a user, use DetachUserPolicy. For more information about policies, refer to Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_policy.with_raw_response.delete_user_policy(
    ActionDeleteUserPolicyRequest(user_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPolicyErrorBody
```

**Async**

```python
result = await async_client.user_policy.with_raw_response.delete_user_policy(
    ActionDeleteUserPolicyRequest(user_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteUserPolicyRequest](amazon_iam/models/action_delete_user_policy_request.py) \| [ActionDeleteUserPolicyRequestDict](amazon_iam/models/action_delete_user_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteUserPolicyErrorBody](amazon_iam/errors/delete_user_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserPolicyErrorBody](amazon_iam/errors/delete_user_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_user_policy2(body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachUserPolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified managed policy from the specified user. A user can also have inline policies embedded with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_policy.with_raw_response.detach_user_policy2(
    ActionDetachUserPolicyRequest(user_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachUserPolicy2ErrorBody
```

**Async**

```python
result = await async_client.user_policy.with_raw_response.detach_user_policy2(
    ActionDetachUserPolicyRequest(user_name="some example string", policy_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachUserPolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachUserPolicyRequest](amazon_iam/models/action_detach_user_policy_request.py) \| [ActionDetachUserPolicyRequestDict](amazon_iam/models/action_detach_user_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DetachUserPolicy2ErrorBody](amazon_iam/errors/detach_user_policy2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachUserPolicy2ErrorBody](amazon_iam/errors/detach_user_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_policy(body: ActionGetUserPolicyRequest | ActionGetUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUserPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the specified inline policy document that is embedded in the specified IAM user. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and some SDKs do this decoding automatically. An IAM user can also have managed policies attached to it. To retrieve a managed policy document that is attached to a user, use GetPolicy to determine the policy's default version. Then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed policies and inline policies in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_policy.with_raw_response.get_user_policy(
    ActionGetUserPolicyRequest(user_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserPolicyErrorBody
```

**Async**

```python
result = await async_client.user_policy.with_raw_response.get_user_policy(
    ActionGetUserPolicyRequest(user_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetUserPolicyRequest](amazon_iam/models/action_get_user_policy_request.py) \| [ActionGetUserPolicyRequestDict](amazon_iam/models/action_get_user_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetUserPolicyErrorBody](amazon_iam/errors/get_user_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUserPolicyErrorBody](amazon_iam/errors/get_user_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_policies(body: ActionListUserPoliciesRequest | ActionListUserPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUserPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the names of the inline policies embedded in the specified IAM user. An IAM user can also have managed policies attached to it. To list the managed policies that are attached to a user, use ListAttachedUserPolicies. For more information about policies, see Managed policies and inline policies in the IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline policies embedded with the specified user, the operation returns an empty list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_policy.with_raw_response.list_user_policies(
    ActionListUserPoliciesRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoliciesErrorBody
```

**Async**

```python
result = await async_client.user_policy.with_raw_response.list_user_policies(
    ActionListUserPoliciesRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListUserPoliciesRequest](amazon_iam/models/action_list_user_policies_request.py) \| [ActionListUserPoliciesRequestDict](amazon_iam/models/action_list_user_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListUserPoliciesErrorBody](amazon_iam/errors/list_user_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUserPoliciesErrorBody](amazon_iam/errors/list_user_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_user_policy(body: ActionPutUserPolicyRequest | ActionPutUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutUserPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates an inline policy document that is embedded in the specified IAM user. An IAM user can also have a managed policy attached to it. To attach a managed policy to a user, use AttachUserPolicy . To create a new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies in the IAM User Guide. For information about the maximum number of inline policies that you can embed in a user, see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather than GET when calling PutUserPolicy. For general information about using the Query API with IAM, see Making query requests in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_policy.with_raw_response.put_user_policy(
    ActionPutUserPolicyRequest(
        user_name="some example string", policy_name="some example string", policy_document="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutUserPolicyErrorBody
```

**Async**

```python
result = await async_client.user_policy.with_raw_response.put_user_policy(
    ActionPutUserPolicyRequest(
        user_name="some example string", policy_name="some example string", policy_document="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutUserPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutUserPolicyRequest](amazon_iam/models/action_put_user_policy_request.py) \| [ActionPutUserPolicyRequestDict](amazon_iam/models/action_put_user_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [PutUserPolicyErrorBody](amazon_iam/errors/put_user_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutUserPolicyErrorBody](amazon_iam/errors/put_user_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Users

> Source: [Users](amazon_iam/apis/users.py)

<details>
<summary><code>def add_user_to_group2(body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddUserToGroup2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified user to the specified group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.add_user_to_group2(
    ActionAddUserToGroupRequest(group_name="some example string", user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddUserToGroup2ErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.add_user_to_group2(
    ActionAddUserToGroupRequest(group_name="some example string", user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddUserToGroup2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddUserToGroupRequest](amazon_iam/models/action_add_user_to_group_request.py) \| [ActionAddUserToGroupRequestDict](amazon_iam/models/action_add_user_to_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [AddUserToGroup2ErrorBody](amazon_iam/errors/add_user_to_group2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddUserToGroup2ErrorBody](amazon_iam/errors/add_user_to_group2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_user(body: ActionCreateUserRequest | ActionCreateUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new IAM user for your Amazon Web Services account. For information about quotas for the number of IAM users you can create, see IAM and STS quotas in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.create_user(ActionCreateUserRequest(user_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.create_user(
    ActionCreateUserRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateUserRequest](amazon_iam/models/action_create_user_request.py) \| [ActionCreateUserRequestDict](amazon_iam/models/action_create_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateUserErrorBody](amazon_iam/errors/create_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUserErrorBody](amazon_iam/errors/create_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user(body: ActionDeleteUserRequest | ActionDeleteUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified IAM user. Unlike the Amazon Web Services Management Console, when you delete a user programmatically, you must delete the items attached to the user manually, or the deletion fails. For more information, see Deleting an IAM user. Before attempting to delete a user, remove the following items: Password (DeleteLoginProfile) Access keys (DeleteAccessKey) Signing certificate (DeleteSigningCertificate) SSH public key (DeleteSSHPublicKey) Git credentials (DeleteServiceSpecificCredential) Multi-factor authentication (MFA) device (DeactivateMFADevice, DeleteVirtualMFADevice) Inline policies (DeleteUserPolicy) Attached managed policies (DetachUserPolicy) Group memberships (RemoveUserFromGroup)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.delete_user(ActionDeleteUserRequest(user_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.delete_user(
    ActionDeleteUserRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteUserRequest](amazon_iam/models/action_delete_user_request.py) \| [ActionDeleteUserRequestDict](amazon_iam/models/action_delete_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteUserErrorBody](amazon_iam/errors/delete_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserErrorBody](amazon_iam/errors/delete_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user(body: ActionGetUserRequest | ActionGetUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified IAM user, including the user's creation date, path, unique ID, and ARN. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID used to sign the request to this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.get_user(ActionGetUserRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.get_user(ActionGetUserRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetUserRequest](amazon_iam/models/action_get_user_request.py) \| [ActionGetUserRequestDict](amazon_iam/models/action_get_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [GetUserErrorBody](amazon_iam/errors/get_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUserErrorBody](amazon_iam/errors/get_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_users(body: ActionListUsersRequest | ActionListUsersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the IAM users that have the specified path prefix. If no path prefix is specified, the operation returns all users in the Amazon Web Services account. If there are none, the operation returns an empty list. IAM resource-listing operations return a subset of the available attributes for the resource. This operation does not return the following attributes, even though they are an attribute of the returned object: PermissionsBoundary Tags To view all of the information for a user, see GetUser. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.list_users(ActionListUsersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsersErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.list_users(ActionListUsersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListUsersRequest](amazon_iam/models/action_list_users_request.py) \| [ActionListUsersRequestDict](amazon_iam/models/action_list_users_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [ListUsersErrorBody](amazon_iam/errors/list_users_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUsersErrorBody](amazon_iam/errors/list_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_user_from_group2(body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveUserFromGroup2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified user from the specified group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.remove_user_from_group2(
    ActionRemoveUserFromGroupRequest(group_name="some example string", user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveUserFromGroup2ErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.remove_user_from_group2(
    ActionRemoveUserFromGroupRequest(group_name="some example string", user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveUserFromGroup2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveUserFromGroupRequest](amazon_iam/models/action_remove_user_from_group_request.py) \| [ActionRemoveUserFromGroupRequestDict](amazon_iam/models/action_remove_user_from_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RemoveUserFromGroup2ErrorBody](amazon_iam/errors/remove_user_from_group2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveUserFromGroup2ErrorBody](amazon_iam/errors/remove_user_from_group2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_user(body: ActionTagUserRequest | ActionTagUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an IAM user. If a tag with the same key name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to aid in organization and search. For example, you could search for all resources with the key name Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200. Access control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict access to only an IAM requesting user that has a specified tag attached. You can also restrict access to only those resources that have a certain tag attached. For examples of policies that show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. Cost allocation - Use tags to help track which individuals and teams are using which Amazon Web Services resources. If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.tag_user(
    ActionTagUserRequest(
        user_name="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.tag_user(
    ActionTagUserRequest(
        user_name="some example string", tags=[TagModel(key="some example string", value="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTagUserRequest](amazon_iam/models/action_tag_user_request.py) \| [ActionTagUserRequestDict](amazon_iam/models/action_tag_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [TagUserErrorBody](amazon_iam/errors/tag_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagUserErrorBody](amazon_iam/errors/tag_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_user(body: ActionUntagUserRequest | ActionUntagUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the user. For more information about tagging, see Tagging IAM resources in the IAM User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.untag_user(
    ActionUntagUserRequest(user_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.untag_user(
    ActionUntagUserRequest(user_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUntagUserRequest](amazon_iam/models/action_untag_user_request.py) \| [ActionUntagUserRequestDict](amazon_iam/models/action_untag_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UntagUserErrorBody](amazon_iam/errors/untag_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagUserErrorBody](amazon_iam/errors/untag_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user(body: ActionUpdateUserRequest | ActionUpdateUserRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name and/or the path of the specified IAM user. You should understand the implications of changing an IAM user's path or name. For more information, see Renaming an IAM user and Renaming an IAM group in the IAM User Guide. To change a user name, the requester must have appropriate permissions on both the source object and the target object. For example, to change Bob to Robert, the entity making the request must have permission on Bob and Robert, or must have permission on all (*). For more information about permissions, see Permissions and policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.update_user(ActionUpdateUserRequest(user_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.update_user(
    ActionUpdateUserRequest(user_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateUserRequest](amazon_iam/models/action_update_user_request.py) \| [ActionUpdateUserRequestDict](amazon_iam/models/action_update_user_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [UpdateUserErrorBody](amazon_iam/errors/update_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateUserErrorBody](amazon_iam/errors/update_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VirtualMfaDeviceApi

> Source: [VirtualMfaDeviceApi](amazon_iam/apis/virtual_mfa_device_api.py)

<details>
<summary><code>def create_virtual_mfa_device(body: ActionCreateVirtualMfaDeviceRequest | ActionCreateVirtualMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateVirtualMfaDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new virtual MFA device for the Amazon Web Services account. After creating the virtual MFA, use EnableMFADevice to attach the MFA device to an IAM user. For more information about creating and working with virtual MFA devices, see Using a virtual MFA device in the IAM User Guide. For information about the maximum number of MFA devices you can create, see IAM and STS quotas in the IAM User Guide. The seed information contained in the QR code and the Base32 string should be treated like any other secret access information. In other words, protect the seed information as you would your Amazon Web Services access keys or your passwords. After you provision your virtual device, you should ensure that the information is destroyed following secure procedures.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.virtual_mfa_device_api.with_raw_response.create_virtual_mfa_device(
    ActionCreateVirtualMfaDeviceRequest(virtual_mfa_device_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVirtualMfaDeviceErrorBody
```

**Async**

```python
result = await async_client.virtual_mfa_device_api.with_raw_response.create_virtual_mfa_device(
    ActionCreateVirtualMfaDeviceRequest(virtual_mfa_device_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVirtualMfaDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateVirtualMfaDeviceRequest](amazon_iam/models/action_create_virtual_mfa_device_request.py) \| [ActionCreateVirtualMfaDeviceRequestDict](amazon_iam/models/action_create_virtual_mfa_device_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [CreateVirtualMfaDeviceErrorBody](amazon_iam/errors/create_virtual_mfa_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateVirtualMfaDeviceErrorBody](amazon_iam/errors/create_virtual_mfa_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_virtual_mfa_device(body: ActionDeleteVirtualMfaDeviceRequest | ActionDeleteVirtualMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteVirtualMfaDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a virtual MFA device. You must deactivate a user's virtual MFA device before you can delete it. For information about deactivating MFA devices, see DeactivateMFADevice.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.virtual_mfa_device_api.with_raw_response.delete_virtual_mfa_device(
    ActionDeleteVirtualMfaDeviceRequest(serial_number="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVirtualMfaDeviceErrorBody
```

**Async**

```python
result = await async_client.virtual_mfa_device_api.with_raw_response.delete_virtual_mfa_device(
    ActionDeleteVirtualMfaDeviceRequest(serial_number="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVirtualMfaDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteVirtualMfaDeviceRequest](amazon_iam/models/action_delete_virtual_mfa_device_request.py) \| [ActionDeleteVirtualMfaDeviceRequestDict](amazon_iam/models/action_delete_virtual_mfa_device_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [DeleteVirtualMfaDeviceErrorBody](amazon_iam/errors/delete_virtual_mfa_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteVirtualMfaDeviceErrorBody](amazon_iam/errors/delete_virtual_mfa_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500 | <code>[RawError](amazon_iam/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_virtual_mfa_devices(body: ActionListVirtualMfaDevicesRequest | ActionListVirtualMfaDevicesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the virtual MFA devices defined in the Amazon Web Services account by assignment status. If you do not specify an assignment status, the operation returns a list of all virtual MFA devices. Assignment status can be Assigned, Unassigned, or Any. IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view tag information for a virtual MFA device, see ListMFADeviceTags. You can paginate the results using the MaxItems and Marker parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.virtual_mfa_device_api.with_raw_response.list_virtual_mfa_devices(ActionListVirtualMfaDevicesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.virtual_mfa_device_api.with_raw_response.list_virtual_mfa_devices(
    ActionListVirtualMfaDevicesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListVirtualMfaDevicesRequest](amazon_iam/models/action_list_virtual_mfa_devices_request.py) \| [ActionListVirtualMfaDevicesRequestDict](amazon_iam/models/action_list_virtual_mfa_devices_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iam/core/results.py)&#91;None, [RawError](amazon_iam/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_iam/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

