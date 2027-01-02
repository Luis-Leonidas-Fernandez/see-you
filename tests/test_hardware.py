"""Public device-selection contracts; no real accelerator queries or tensors."""
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import Mock

import pytest
import torch

from see_you.hardware import resolve_device


@pytest.fixture(autouse=True)
def boundaries(monkeypatch):
    """Forbid probes unless explicitly enabled and reject configuration writes."""
    paths = [(torch.cuda, 'is_available'), (torch.cuda, 'device_count'),
             (torch.backends.mps, 'is_built'), (torch.backends.mps, 'is_available')]
    for owner, name in paths:
        monkeypatch.setattr(owner, name, Mock(side_effect=AssertionError(name)))
    for owner, names in [(torch, ['set_default_device', 'get_default_device',
                                  'set_default_dtype', 'set_num_threads',
                                  'set_num_interop_threads', 'manual_seed',
                                  'use_deterministic_algorithms', 'set_float32_matmul_precision',
                                  'tensor', 'empty', 'zeros', 'ones', 'rand', 'randn']),
                         (torch.cuda, ['current_device', 'set_device', 'manual_seed_all'])]:
        for name in names:
            monkeypatch.setattr(owner, name, Mock(side_effect=AssertionError(name)))
    sentinels = [(torch.backends.cuda.matmul, 'allow_tf32', False),
                 (torch.backends.cudnn, 'allow_tf32', False),
                 (torch.backends.cudnn, 'benchmark', False),
                 (torch.backends.cudnn, 'deterministic', True)]
    for owner, name, value in sentinels:
        monkeypatch.setattr(owner, name, value)
    before = {k: os.environ.get(k) for k in ['PYTORCH_ENABLE_MPS_FALLBACK',
              'CUDA_VISIBLE_DEVICES', 'PYTORCH_NVML_BASED_CUDA_CHECK']}
    yield
    assert before == {k: os.environ.get(k) for k in before}
    for owner, name, value in sentinels:
        assert getattr(owner, name) == value


def test_root_import():
    env = dict(os.environ, PYTHONPATH=str(Path('src').resolve()))
    result = subprocess.run([sys.executable, '-c',
        "import sys; import see_you; assert 'torch' not in sys.modules"],
        env=env, capture_output=True, text=True)
    assert (result.returncode, result.stdout, result.stderr) == (0, '', '')


@pytest.mark.parametrize('value', [None, 'cpu'])
def test_cpu(value):
    assert resolve_device(value) == torch.device('cpu')


@pytest.mark.parametrize('value', [False, True, 0, [], torch.device('cpu')])
def test_types(value):
    with pytest.raises(TypeError) as error:
        resolve_device(value)
    assert str(error.value) == 'device request must be str or None'


@pytest.mark.parametrize('value', ['', 'auto', 'xpu', 'CPU', ' cpu', 'cpu ',
    'cpu:0', 'mps:0', 'cuda:', 'cuda:-1', 'cuda:+1', 'cuda:00', 'cuda:01',
    'cuda:١', 'cuda:１', 'CUDA', 'cuda: 1', 'cuda:1\n'])
def test_syntax(value):
    with pytest.raises(ValueError) as error:
        resolve_device(value)
    assert str(error.value) == (
        f'invalid device request: {value!r}; expected cpu, mps, cuda, or cuda:N '
        '(N = 0 or [1-9][0-9]*)')


@pytest.mark.parametrize('value,index,count', [('cuda', 0, 2), ('cuda:0', 0, 2),
    ('cuda:1', 1, 2), ('cuda:2', 2, 2), ('cuda:9', 9, 2), ('cuda', 0, 0)])
def test_cuda(monkeypatch, value, index, count):
    calls = []
    monkeypatch.setattr(torch.cuda, 'is_available', lambda: calls.append('available') or True)
    monkeypatch.setattr(torch.cuda, 'device_count', lambda: calls.append('count') or count)
    if index >= count:
        with pytest.raises(ValueError) as error:
            resolve_device(value)
        assert str(error.value) == f'CUDA index {index} is out of range for {count} visible devices'
    else:
        assert resolve_device(value) == torch.device('cuda', index)
    assert calls == ['available', 'count']


@pytest.mark.parametrize('value', ['cuda', 'cuda:1'])
def test_cuda_unavailable(monkeypatch, value):
    monkeypatch.setattr(torch.cuda, 'is_available', lambda: False)
    with pytest.raises(RuntimeError) as error:
        resolve_device(value)
    assert str(error.value) == 'requested CUDA backend is unavailable'


@pytest.mark.parametrize('built,available', [(False, False), (True, False), (True, True)])
@pytest.mark.parametrize('flag', [None, '0', '1', '', 'false', 'other'])
def test_mps(monkeypatch, built, available, flag):
    with monkeypatch.context() as local:
        if flag is None:
            local.delenv('PYTORCH_ENABLE_MPS_FALLBACK', raising=False)
        else:
            local.setenv('PYTORCH_ENABLE_MPS_FALLBACK', flag)
        calls = []
        local.setattr(torch.backends.mps, 'is_built', lambda: calls.append('built') or built)
        local.setattr(torch.backends.mps, 'is_available', lambda: calls.append('available') or available)
        if flag not in (None, '0'):
            message = ('MPS request rejected: observed PYTORCH_ENABLE_MPS_FALLBACK '
                       'is active; effective load-time state is unknown')
        elif not built or not available:
            message = 'requested MPS backend is unavailable'
        else:
            message = None
        if message:
            with pytest.raises(RuntimeError) as error:
                resolve_device('mps')
            assert str(error.value) == message
        else:
            assert resolve_device('mps') == torch.device('mps')
        assert calls == ([] if flag not in (None, '0') else
                         ['built', 'available'] if built else ['built'])
        assert os.environ.get('PYTORCH_ENABLE_MPS_FALLBACK') == flag


@pytest.mark.parametrize('flag', [None, '0', '1', '', 'false', 'other'])
@pytest.mark.parametrize('value', [None, 'cpu', 'cuda'])
def test_flag_irrelevant(monkeypatch, flag, value):
    with monkeypatch.context() as local:
        if flag is None:
            local.delenv('PYTORCH_ENABLE_MPS_FALLBACK', raising=False)
        else:
            local.setenv('PYTORCH_ENABLE_MPS_FALLBACK', flag)
        local.setattr(torch.cuda, 'is_available', lambda: True)
        local.setattr(torch.cuda, 'device_count', lambda: 1)
        assert resolve_device(value) == torch.device('cuda:0' if value == 'cuda' else 'cpu')
        assert os.environ.get('PYTORCH_ENABLE_MPS_FALLBACK') == flag


@pytest.mark.parametrize('backend,query', [('cuda', 'is_available'), ('cuda', 'device_count'),
    ('mps', 'is_built'), ('mps', 'is_available')])
def test_query_error(monkeypatch, backend, query):
    with monkeypatch.context() as local:
        local.delenv('PYTORCH_ENABLE_MPS_FALLBACK', raising=False)
        owner = torch.cuda if backend == 'cuda' else torch.backends.mps
        local.setattr(owner, 'is_available', lambda: True)
        if backend == 'mps':
            local.setattr(owner, 'is_built', lambda: True)
        failure = RuntimeError('query failed')
        local.setattr(owner, query, Mock(side_effect=failure))
        with pytest.raises(RuntimeError) as error:
            resolve_device(backend)
        assert error.value is failure


def test_exports():
    import see_you.hardware as hardware
    assert hardware.__all__ == ['resolve_device']
    assert hardware.resolve_device is resolve_device
