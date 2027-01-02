"""Explicit device selection, separate from placement and execution."""
from .device import resolve_device

__all__ = ["resolve_device"]
