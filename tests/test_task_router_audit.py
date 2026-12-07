"""Pytest wrappers for the Week 3 TaskRouter audit scenarios."""

from routing.mesh_execution_test import (
    audit_cpu_based_assignment,
    audit_task_assignment,
    audit_task_assignment_verification,
    audit_duplicate_task_assignment,
    audit_offline_node_handling,
)


def test_cpu_based_assignment():
    assert audit_cpu_based_assignment() is True


def test_task_assignment():
    assert audit_task_assignment() is True


def test_task_assignment_verification():
    assert audit_task_assignment_verification() is True


def test_duplicate_task_assignment():
    assert audit_duplicate_task_assignment() is True


def test_offline_node_handling():
    assert audit_offline_node_handling() is True
