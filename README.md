# Crons Check-In Fix

## Problem
The crons check-in feature was generating invalid check-in events that were being rejected by the backend. Specifically, check-ins with `None` or empty `monitor_config` values were incorrectly including empty dictionary fields in the event payload.

## Root Cause
In [basecode/sentry_sdk/crons/api.py](basecode/sentry_sdk/crons/api.py), the `_create_check_in_event` function was always adding a `monitor_config` field to the check-in event:

```python
"monitor_config": monitor_config or {},  # Always creates an empty dict if None
```

This caused problems because:
1. When `monitor_config=None`, the code would set it to `{}` (empty dict)
2. When `monitor_config={}`, it would remain as an empty dict
3. The backend would reject events with these empty/unnecessary fields

## Solution
Modified [basecode/sentry_sdk/crons/api.py](basecode/sentry_sdk/crons/api.py#L15-L32) to conditionally include the `monitor_config` field only when it contains actual data:

```python
check_in = {
    "type": "check_in",
    "monitor_slug": monitor_slug,
    "check_in_id": check_in_id,
    "status": status,
    "duration": duration_s,
    "environment": options.get("environment", None),
    "release": options.get("release", None),
}

if monitor_config:
    check_in["monitor_config"] = monitor_config
```

This ensures:
- `monitor_config` is only included in the event when it's provided and non-empty
- Check-ins without monitor configuration are valid and accepted by the backend
- Check-ins with monitor configuration still properly include the config data

## Test Results
All tests now pass:
- ✅ `test_checkin_without_monitor_config` - Check-ins without config don't include the field
- ✅ `test_checkin_with_monitor_config` - Check-ins with config properly include it
- ✅ `test_checkin_with_empty_monitor_config` - Empty configs are not included in the event
