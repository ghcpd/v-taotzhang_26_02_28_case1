# Crons Check-in Fix

## 🧩 What was happening
The `sentry_sdk.crons.api._create_check_in_event` function was always including a `monitor_config` field in the check-in event payload, even when `monitor_config` was:
- `None` (not provided)
- An empty dictionary (`{}`)

This caused some check-ins to be rejected by the backend because the payload contained an unexpected/empty `monitor_config` field.

## ✅ What I changed
- Updated `_create_check_in_event` in `basecode/sentry_sdk/crons/api.py` to only add `monitor_config` to the event when it is:
  - provided (not `None`) and
  - non-empty (truthy)

## 🧪 How to verify
Run the provided test script:

```bash
python test_checkin_config.py
```

All tests should pass.
