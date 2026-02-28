# Crons Check-in Fix

## ✅ What was fixed
The `sentry_sdk.crons.api._create_check_in_event` function always included a `monitor_config` key in the event payload, even when `monitor_config` was `None` or an empty dictionary.

The backend rejects check-in events that contain an empty `monitor_config`, so we now:

- **Only include `monitor_config` when a non-empty dict is provided**
- **Omit `monitor_config` entirely** when it is `None` or `{}`

## 🧪 How to verify
Run the provided test script:

```bash
python test_checkin_config.py
```

All tests should pass.

## 🔍 File changed
- `basecode/sentry_sdk/crons/api.py` — now conditionally includes `monitor_config` in the event payload.
