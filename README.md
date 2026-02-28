# Crons Check-in Fix

The crons check-in feature was incorrectly handling `monitor_config` values when creating check-in events.  

## Issue

The `_create_check_in_event` helper always added a `monitor_config` key to the event payload, defaulting to an empty dictionary when no configuration was provided.  Back-end validation rejects check-ins that include an empty `monitor_config` object, leading to failures for:

* checks with no configuration (`monitor_config=None`)
* checks with an explicitly empty configuration (`monitor_config={}`)

Two of the unit tests in `test_checkin_config.py` were failing as a result.

## Fix

Updated `_create_check_in_event` in `sentry_sdk/crons/api.py`:

* Removed the unconditional insert of `"monitor_config": monitor_config or {}`.
* Added logic to only include the `monitor_config` key when a truthy (non-empty) value is provided.

This ensures the payload omits the field entirely when no configuration is available, matching the backend's expectations.

## Result

All three existing tests now pass:

```text
PASS: test_checkin_without_monitor_config
PASS: test_checkin_with_monitor_config
PASS: test_checkin_with_empty_monitor_config
```

No behavioral changes were made to the `capture_checkin` function aside from the underlying event construction.

Feel free to add additional tests or review backend docs if more edge cases arise.