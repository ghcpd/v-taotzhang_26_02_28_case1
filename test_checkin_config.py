"""
Test script for crons check-in functionality.	
Verifies that check-in events are correctly formed based on parameters provided.
"""

import sys
import os

# Add the basecode path to import sentry_sdk
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'basecode'))

from sentry_sdk.crons.api import _create_check_in_event


def test_checkin_without_monitor_config():
    """
    When no monitor_config is provided, the check-in event should NOT contain
    the monitor_config field at all. Including an empty config can cause issues
    with the backend processing.
    """
    check_in = _create_check_in_event(
        monitor_slug="test-monitor",
        check_in_id="abc123",
        status="ok",
        duration_s=10.5,
        monitor_config=None,
    )
    
    # Basic fields should be present
    assert check_in["monitor_slug"] == "test-monitor", "monitor_slug should match"
    assert check_in["check_in_id"] == "abc123", "check_in_id should match"
    assert check_in["status"] == "ok", "status should match"
    assert check_in["duration"] == 10.5, "duration should match"
    
    # monitor_config should NOT be in the event when not provided
    assert "monitor_config" not in check_in, \
        "monitor_config should NOT be present in check-in when not provided"
    
    print("PASS: Check-in without monitor_config is correctly formed")


def test_checkin_with_monitor_config():
    """
    When monitor_config IS provided, it should be included in the check-in event.
    """
    config = {
        "schedule": {"type": "crontab", "value": "0 0 * * *"},
        "checkin_margin": 5,
    }
    
    check_in = _create_check_in_event(
        monitor_slug="scheduled-task",
        check_in_id="def456",
        status="in_progress",
        monitor_config=config,
    )
    
    # Basic fields should be present
    assert check_in["monitor_slug"] == "scheduled-task", "monitor_slug should match"
    assert check_in["check_in_id"] == "def456", "check_in_id should match"
    assert check_in["status"] == "in_progress", "status should match"
    
    # monitor_config SHOULD be present and match what was provided
    assert "monitor_config" in check_in, \
        "monitor_config should be present when provided"
    assert check_in["monitor_config"] == config, \
        "monitor_config should match the provided config"
    
    print("PASS: Check-in with monitor_config is correctly formed")


def test_checkin_with_empty_monitor_config():
    """
    An explicitly provided empty config should still be treated as 'not provided'
    and should NOT be included in the check-in event.
    """
    check_in = _create_check_in_event(
        monitor_slug="test-monitor",
        check_in_id="ghi789",
        status="ok",
        monitor_config={},
    )
    
    # monitor_config should NOT be in the event when an empty dict is passed
    assert "monitor_config" not in check_in, \
        "Empty monitor_config should NOT be present in check-in"
    
    print("PASS: Check-in with empty monitor_config is correctly handled")


def run_tests():
    """Run all tests and report results."""
    tests = [
        test_checkin_without_monitor_config,
        test_checkin_with_monitor_config,
        test_checkin_with_empty_monitor_config,
    ]
    
    passed = 0
    failed = 0
    
    print("=" * 60)
    print("Running crons check-in tests...")
    print("=" * 60)
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__}")
            print(f"  Error: {e}")
            failed += 1
        except Exception as e:
            print(f"ERROR: {test.__name__}")
            print(f"  Exception: {e}")
            failed += 1
    
    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    if failed > 0:
        sys.exit(1)
    else:
        print("\nAll tests passed!")
        sys.exit(0)


if __name__ == "__main__":
    run_tests()
