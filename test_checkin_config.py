"""
Test script for crons check-in functionality.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'basecode'))

from sentry_sdk.crons.api import _create_check_in_event


def test_checkin_without_monitor_config():
    """Test check-in event when monitor_config is not provided."""
    check_in = _create_check_in_event(
        monitor_slug="test-monitor",
        check_in_id="abc123",
        status="ok",
        duration_s=10.5,
        monitor_config=None,
    )
    
    assert check_in["monitor_slug"] == "test-monitor"
    assert check_in["check_in_id"] == "abc123"
    assert check_in["status"] == "ok"
    assert check_in["duration"] == 10.5
    assert "monitor_config" not in check_in
    
    print("PASS: test_checkin_without_monitor_config")


def test_checkin_with_monitor_config():
    """Test check-in event when monitor_config is provided."""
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
    
    assert check_in["monitor_slug"] == "scheduled-task"
    assert check_in["check_in_id"] == "def456"
    assert check_in["status"] == "in_progress"
    assert "monitor_config" in check_in
    assert check_in["monitor_config"] == config
    
    print("PASS: test_checkin_with_monitor_config")


def test_checkin_with_empty_monitor_config():
    """Test check-in event when monitor_config is an empty dict."""
    check_in = _create_check_in_event(
        monitor_slug="test-monitor",
        check_in_id="ghi789",
        status="ok",
        monitor_config={},
    )
    
    assert "monitor_config" not in check_in
    
    print("PASS: test_checkin_with_empty_monitor_config")


def run_tests():
    """Run all tests."""
    tests = [
        test_checkin_without_monitor_config,
        test_checkin_with_monitor_config,
        test_checkin_with_empty_monitor_config,
    ]
    
    passed = 0
    failed = 0
    
    print("=" * 50)
    print("Running tests...")
    print("=" * 50)
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__}")
            failed += 1
        except Exception as e:
            print(f"ERROR: {test.__name__}: {e}")
            failed += 1
    
    print("=" * 50)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 50)
    print("=" * 60)
    
    if failed > 0:
        sys.exit(1)
    else:
        print("\nAll tests passed!")
        sys.exit(0)


if __name__ == "__main__":
    run_tests()
