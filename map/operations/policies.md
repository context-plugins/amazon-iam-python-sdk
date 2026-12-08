<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policies — operations

Accessor: `client.policies` · Source: `amazon_iam/apis/policies.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policies.attach_role_policy

- **Route**: `POST /?Action=AttachRolePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_role_policy(body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachRolePolicyErrorBody]`
- **Error**: `AttachRolePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachRolePolicyRequest` | `amazon_iam/models/action_attach_role_policy_request.py` |
| `ActionAttachRolePolicyRequestDict` | `amazon_iam/models/action_attach_role_policy_request.py` |
| `AttachRolePolicyErrorBody` | `amazon_iam/errors/attach_role_policy_error.py` |

### client.policies.attach_user_policy

- **Route**: `POST /?Action=AttachUserPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_user_policy(body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachUserPolicyErrorBody]`
- **Error**: `AttachUserPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachUserPolicyRequest` | `amazon_iam/models/action_attach_user_policy_request.py` |
| `ActionAttachUserPolicyRequestDict` | `amazon_iam/models/action_attach_user_policy_request.py` |
| `AttachUserPolicyErrorBody` | `amazon_iam/errors/attach_user_policy_error.py` |

### client.policies.create_policy

- **Route**: `POST /?Action=CreatePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_policy(body: ActionCreatePolicyRequest | ActionCreatePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePolicyErrorBody]`
- **Error**: `CreatePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreatePolicyRequest` | `amazon_iam/models/action_create_policy_request.py` |
| `ActionCreatePolicyRequestDict` | `amazon_iam/models/action_create_policy_request.py` |
| `CreatePolicyErrorBody` | `amazon_iam/errors/create_policy_error.py` |

### client.policies.delete_policy

- **Route**: `POST /?Action=DeletePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_policy(body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePolicyErrorBody]`
- **Error**: `DeletePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeletePolicyRequest` | `amazon_iam/models/action_delete_policy_request.py` |
| `ActionDeletePolicyRequestDict` | `amazon_iam/models/action_delete_policy_request.py` |
| `DeletePolicyErrorBody` | `amazon_iam/errors/delete_policy_error.py` |

### client.policies.detach_role_policy

- **Route**: `POST /?Action=DetachRolePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_role_policy(body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachRolePolicyErrorBody]`
- **Error**: `DetachRolePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachRolePolicyRequest` | `amazon_iam/models/action_detach_role_policy_request.py` |
| `ActionDetachRolePolicyRequestDict` | `amazon_iam/models/action_detach_role_policy_request.py` |
| `DetachRolePolicyErrorBody` | `amazon_iam/errors/detach_role_policy_error.py` |

### client.policies.detach_user_policy

- **Route**: `POST /?Action=DetachUserPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_user_policy(body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachUserPolicyErrorBody]`
- **Error**: `DetachUserPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachUserPolicyRequest` | `amazon_iam/models/action_detach_user_policy_request.py` |
| `ActionDetachUserPolicyRequestDict` | `amazon_iam/models/action_detach_user_policy_request.py` |
| `DetachUserPolicyErrorBody` | `amazon_iam/errors/detach_user_policy_error.py` |

### client.policies.get_policy

- **Route**: `POST /?Action=GetPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_policy(body: ActionGetPolicyRequest | ActionGetPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPolicyErrorBody]`
- **Error**: `GetPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetPolicyRequest` | `amazon_iam/models/action_get_policy_request.py` |
| `ActionGetPolicyRequestDict` | `amazon_iam/models/action_get_policy_request.py` |
| `GetPolicyErrorBody` | `amazon_iam/errors/get_policy_error.py` |

### client.policies.list_policies

- **Route**: `POST /?Action=ListPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_policies(body: ActionListPoliciesRequest | ActionListPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPoliciesErrorBody]`
- **Error**: `ListPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListPoliciesRequest` | `amazon_iam/models/action_list_policies_request.py` |
| `ActionListPoliciesRequestDict` | `amazon_iam/models/action_list_policies_request.py` |
| `ListPoliciesErrorBody` | `amazon_iam/errors/list_policies_error.py` |

### client.policies.tag_policy

- **Route**: `POST /?Action=TagPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_policy(body: ActionTagPolicyRequest | ActionTagPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagPolicyErrorBody]`
- **Error**: `TagPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTagPolicyRequest` | `amazon_iam/models/action_tag_policy_request.py` |
| `ActionTagPolicyRequestDict` | `amazon_iam/models/action_tag_policy_request.py` |
| `TagPolicyErrorBody` | `amazon_iam/errors/tag_policy_error.py` |

### client.policies.untag_policy

- **Route**: `POST /?Action=UntagPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_policy(body: ActionUntagPolicyRequest | ActionUntagPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagPolicyErrorBody]`
- **Error**: `UntagPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUntagPolicyRequest` | `amazon_iam/models/action_untag_policy_request.py` |
| `ActionUntagPolicyRequestDict` | `amazon_iam/models/action_untag_policy_request.py` |
| `UntagPolicyErrorBody` | `amazon_iam/errors/untag_policy_error.py` |

