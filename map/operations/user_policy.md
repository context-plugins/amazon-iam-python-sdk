<!-- Generated file — do not edit; regenerated with the SDK. -->

# UserPolicy — operations

Accessor: `client.user_policy` · Source: `amazon_iam/apis/user_policy.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user_policy.attach_user_policy2

- **Route**: `POST /?Action=AttachUserPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_user_policy2(body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachUserPolicy2ErrorBody]`
- **Error**: `AttachUserPolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachUserPolicyRequest` | `amazon_iam/models/action_attach_user_policy_request.py` |
| `ActionAttachUserPolicyRequestDict` | `amazon_iam/models/action_attach_user_policy_request.py` |
| `AttachUserPolicy2ErrorBody` | `amazon_iam/errors/attach_user_policy2_error.py` |

### client.user_policy.delete_user_policy

- **Route**: `POST /?Action=DeleteUserPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_user_policy(body: ActionDeleteUserPolicyRequest | ActionDeleteUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserPolicyErrorBody]`
- **Error**: `DeleteUserPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteUserPolicyRequest` | `amazon_iam/models/action_delete_user_policy_request.py` |
| `ActionDeleteUserPolicyRequestDict` | `amazon_iam/models/action_delete_user_policy_request.py` |
| `DeleteUserPolicyErrorBody` | `amazon_iam/errors/delete_user_policy_error.py` |

### client.user_policy.detach_user_policy2

- **Route**: `POST /?Action=DetachUserPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_user_policy2(body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachUserPolicy2ErrorBody]`
- **Error**: `DetachUserPolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachUserPolicyRequest` | `amazon_iam/models/action_detach_user_policy_request.py` |
| `ActionDetachUserPolicyRequestDict` | `amazon_iam/models/action_detach_user_policy_request.py` |
| `DetachUserPolicy2ErrorBody` | `amazon_iam/errors/detach_user_policy2_error.py` |

### client.user_policy.get_user_policy

- **Route**: `POST /?Action=GetUserPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_user_policy(body: ActionGetUserPolicyRequest | ActionGetUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserPolicyErrorBody]`
- **Error**: `GetUserPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetUserPolicyRequest` | `amazon_iam/models/action_get_user_policy_request.py` |
| `ActionGetUserPolicyRequestDict` | `amazon_iam/models/action_get_user_policy_request.py` |
| `GetUserPolicyErrorBody` | `amazon_iam/errors/get_user_policy_error.py` |

### client.user_policy.list_user_policies

- **Route**: `POST /?Action=ListUserPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_user_policies(body: ActionListUserPoliciesRequest | ActionListUserPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUserPoliciesErrorBody]`
- **Error**: `ListUserPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListUserPoliciesRequest` | `amazon_iam/models/action_list_user_policies_request.py` |
| `ActionListUserPoliciesRequestDict` | `amazon_iam/models/action_list_user_policies_request.py` |
| `ListUserPoliciesErrorBody` | `amazon_iam/errors/list_user_policies_error.py` |

### client.user_policy.put_user_policy

- **Route**: `POST /?Action=PutUserPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_user_policy(body: ActionPutUserPolicyRequest | ActionPutUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutUserPolicyErrorBody]`
- **Error**: `PutUserPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutUserPolicyRequest` | `amazon_iam/models/action_put_user_policy_request.py` |
| `ActionPutUserPolicyRequestDict` | `amazon_iam/models/action_put_user_policy_request.py` |
| `PutUserPolicyErrorBody` | `amazon_iam/errors/put_user_policy_error.py` |

