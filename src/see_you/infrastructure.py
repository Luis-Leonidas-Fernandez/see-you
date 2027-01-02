"""Bounded deterministic infrastructure check, independent of scientific experiments."""
import argparse
import json
import os
import platform
import subprocess
import sys
from typing import Any

import torch

from see_you.hardware import resolve_device

ATOL = 1e-6
RTOL = 1e-5


def _same_device(observed: torch.device, selected: torch.device) -> bool:
    """MPS tensors expose index zero for the resolver's unindexed descriptor."""
    return observed == selected or (
        selected == torch.device('mps') and observed == torch.device('mps:0')
    )


def _hardware_model() -> str:
    """Read only the Darwin CPU brand; unavailable metadata is not a smoke failure."""
    if platform.system() != 'Darwin':
        return platform.processor() or 'unknown'
    try:
        result = subprocess.run(
            ['/usr/sbin/sysctl', '-n', 'machdep.cpu.brand_string'],
            capture_output=True, text=True, check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return 'unknown/CPU brand query failed'
    return result.stdout.strip() or 'unknown/empty CPU brand'


def run_smoke(request: str | None = None) -> dict[str, Any]:
    """Return JSON-compatible execution evidence; failures never substitute devices.

    The fixed float32 fixture and references are documented before execution.
    Errors are captured in the report; callers must inspect ``passed``.
    """
    report: dict[str, Any] = {
        'requested': request, 'resolved': None, 'passed': False, 'checks': {},
        'dtype': 'torch.float32', 'atol': ATOL, 'rtol': RTOL,
        'environment': {
            'python': platform.python_version(), 'torch': str(torch.__version__),
            'os': platform.system(), 'os_version': platform.release(),
            'architecture': platform.machine(),
            'hardware': _hardware_model(),
            'cuda_build': torch.version.cuda or 'not applicable',
            'cuda_runtime': 'unknown/not queried',
            'driver': 'unknown/not queried',
            'mps_fallback_observed': os.environ.get('PYTORCH_ENABLE_MPS_FALLBACK', 'absent'),
        },
        'availability': 'requested backend only; others unknown/not queried',
        'limitations': ['MPS placement does not prove exclusively native kernels',
                        'Load-time fallback state unknown',
                        'Not a benchmark or scientific evaluation'],
        'error': None,
    }
    try:
        device = resolve_device(request)
        report['resolved'] = str(device)
        def check(name: str, tensor: torch.Tensor | None, values: Any,
                  expected_device: torch.device = device) -> None:
            if tensor is None:
                raise ValueError(f'{name}: missing gradient')
            entry = {'device': str(tensor.device), 'shape': list(tensor.shape),
                     'dtype': str(tensor.dtype), 'passed': False}
            report['checks'][name] = entry
            reference = torch.tensor(values, dtype=torch.float32, device='cpu')
            if not _same_device(tensor.device, expected_device):
                raise ValueError(f'{name}: device mismatch')
            if tensor.shape != reference.shape:
                raise ValueError(f'{name}: shape mismatch')
            if tensor.dtype != torch.float32:
                raise ValueError(f'{name}: dtype mismatch')
            actual = tensor.detach().cpu()
            if not bool(torch.isfinite(actual).all()):
                raise ValueError(f'{name}: nonfinite values')
            entry['values'] = actual.tolist()
            if not torch.allclose(actual, reference, atol=ATOL, rtol=RTOL):
                raise ValueError(f'{name}: incorrect numerical values')
            entry['passed'] = True

        source_a = torch.tensor([[1., 2.], [3., 4.]], dtype=torch.float32, device='cpu')
        check('source_a', source_a, [[1., 2.], [3., 4.]], torch.device('cpu'))
        a = source_a.to(device)
        check('a', a, [[1., 2.], [3., 4.]])
        source_w = torch.tensor([[1.], [-1.]], dtype=torch.float32, device='cpu')
        check('source_parameter', source_w, [[1.], [-1.]], torch.device('cpu'))
        w = source_w.to(device)
        check('parameter', w, [[1.], [-1.]])
        w.requires_grad_()
        optimizer = torch.optim.SGD([w], lr=1 / 16)
        product = a @ w
        check('product', product, [[-1.], [-1.]])
        loss = 0.5 * product.square().sum()
        check('loss', loss, 1.)
        loss.backward()
        check('gradient', w.grad, [[-4.], [-6.]])
        optimizer.step()
        check('updated_parameter', w, [[1.25], [-0.625]])
        postproduct = a @ w
        check('postproduct', postproduct, [[0.], [1.25]])
        postloss = 0.5 * postproduct.square().sum()
        check('postloss', postloss, 0.78125)
        report['passed'] = True
    except Exception as error:
        report['error'] = {'type': type(error).__name__, 'message': str(error)}
    return report


def main(argv: list[str] | None = None) -> int:
    """Emit finite JSON to stdout; diagnostics to stderr; 0 only on success."""
    parser = argparse.ArgumentParser(description=__doc__, exit_on_error=False)
    parser.add_argument('--device', help='cpu (default), mps, cuda or cuda:N; no fallback')
    try:
        args, unknown = parser.parse_known_args(argv)
        if unknown:
            raise ValueError(f'unrecognized arguments: {unknown}')
    except (argparse.ArgumentError, ValueError) as error:
        print(json.dumps({'passed': False, 'error': {'type': type(error).__name__,
                                                   'message': str(error)}}))
        print(f'error: {error}', file=sys.stderr)
        return 2
    report = run_smoke(args.device)
    print(json.dumps(report, allow_nan=False))
    if not report['passed']:
        print(f"error: {report['error']['message']}", file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
