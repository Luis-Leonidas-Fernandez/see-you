"""Resolve descriptors without configuring execution."""
import os
import re

import torch


def resolve_device(request: str | None = None) -> torch.device:
    """Resolve None/cpu or explicit mps/cuda/cuda:N without selection fallback.

    Raises TypeError for wrong types, ValueError for syntax/visible indices,
    and RuntimeError for unavailable backends or observed active MPS fallback.
    Returns a descriptor only, not placement or execution validation.
    Queries may initialize drivers and affect fork safety. The current MPS
    flag cannot establish load-time state or exclude built-in CPU fallbacks.
    No execution configuration is changed here.
    """
    if request is not None and not isinstance(request, str):
        raise TypeError("device request must be str or None")
    if request is None or request == "cpu":
        return torch.device("cpu")
    if request not in ("mps", "cuda") and not re.fullmatch(
        r"cuda:(0|[1-9][0-9]*)", request
    ):
        raise ValueError(
            f"invalid device request: {request!r}; expected cpu, mps, cuda, "
            "or cuda:N (N = 0 or [1-9][0-9]*)"
        )
    if request == "mps":
        if os.environ.get("PYTORCH_ENABLE_MPS_FALLBACK") not in (None, "0"):
            raise RuntimeError(
                "MPS request rejected: observed PYTORCH_ENABLE_MPS_FALLBACK "
                "is active; effective load-time state is unknown"
            )
        if not torch.backends.mps.is_built() or not torch.backends.mps.is_available():
            raise RuntimeError("requested MPS backend is unavailable")
        return torch.device("mps")
    if not torch.cuda.is_available():
        raise RuntimeError("requested CUDA backend is unavailable")
    count = torch.cuda.device_count()
    index = 0 if request == "cuda" else int(request[5:])
    if index >= count:
        raise ValueError(f"CUDA index {index} is out of range for {count} visible devices")
    return torch.device("cuda", index)
