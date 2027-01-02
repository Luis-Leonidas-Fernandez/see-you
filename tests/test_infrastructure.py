"""Infrastructure public-boundary and numerical acceptance tests."""
import json
import os
import subprocess
import sys

import pytest
import torch
import see_you.infrastructure as infrastructure
from see_you.infrastructure import run_smoke


def test_mps_descriptor_placement():
    assert infrastructure._same_device(torch.device('mps:0'), torch.device('mps'))
    assert not infrastructure._same_device(torch.device('cpu'), torch.device('mps'))
    assert not infrastructure._same_device(torch.device('cuda:1'), torch.device('cuda:0'))


def test_cpu_smoke_independent_of_default_device():
    previous = torch.get_default_device()
    try:
        torch.set_default_device('meta')
        report = run_smoke('cpu')
        assert torch.get_default_device() == torch.device('meta')
        assert report['passed'] is True, report['error']
        assert report['resolved'] == 'cpu'
        assert len(report['checks']) == 10
        assert all(check['passed'] and check['device'] == 'cpu'
                   for check in report['checks'].values())
    finally:
        torch.set_default_device(previous)
    assert torch.get_default_device() == previous


@pytest.mark.parametrize('compiled', [None, '12.8'])
def test_cuda_build_is_not_runtime(monkeypatch, compiled):
    previous = torch.version.cuda
    with monkeypatch.context() as patch:
        patch.setattr(torch.version, 'cuda', compiled)
        report = run_smoke('cpu')
        assert report['passed'] is True
        assert report['environment']['cuda_runtime'] == 'unknown/not queried'
        assert report['environment']['cuda_build'] == (compiled or 'not applicable')
        assert report['environment']['driver'] == 'unknown/not queried'
    assert torch.version.cuda == previous


def test_cpu_chain():
    report = run_smoke()
    assert report['passed'] is True
    assert report['resolved'] == 'cpu'
    assert report['checks']['gradient']['values'] == [[-4.0], [-6.0]]
    assert report['checks']['updated_parameter']['values'] == [[1.25], [-0.625]]
    assert report['checks']['postloss']['values'] == 0.78125


@pytest.mark.parametrize('fault', ['value', 'nan', '+inf', '-inf', 'shape', 'dtype'])
def test_product_rejection(monkeypatch, fault):
    original = torch.Tensor.__matmul__
    def broken(a, b):
        result = original(a, b)
        if fault == 'value':
            return result + 1
        if fault == 'nan':
            return result * float('nan')
        if fault in ('+inf', '-inf'):
            return result * float(fault)
        if fault == 'shape':
            return result.flatten()
        return result.double()
    monkeypatch.setattr(torch.Tensor, '__matmul__', broken)
    report = run_smoke()
    assert report['passed'] is False
    assert report['error']['message'].startswith('product:')
    json.dumps(report, allow_nan=False)


@pytest.mark.parametrize('fault', ['none', 'value', 'nan'])
def test_gradient_rejection(monkeypatch, fault):
    original = torch.Tensor.backward
    def broken(loss, *args, **kwargs):
        if fault == 'none':
            return
        original(loss, *args, **kwargs)
        # Alter the leaf gradient through its public autograd graph.
        leaf = loss.grad_fn.next_functions[0][0].next_functions[0][0].next_functions[0][0].next_functions[1][0].variable
        leaf.grad.fill_(float('nan') if fault == 'nan' else 0)
    monkeypatch.setattr(torch.Tensor, 'backward', broken)
    report = run_smoke()
    assert report['passed'] is False
    assert report['error']['message'].startswith('gradient:')
    json.dumps(report, allow_nan=False)


@pytest.mark.parametrize('fault', ['shape', 'dtype'])
def test_gradient_metadata_rejection(monkeypatch, fault):
    descriptor = torch.Tensor.grad

    def read_gradient(tensor):
        gradient = descriptor.__get__(tensor, type(tensor))
        if gradient is None:
            return None
        return gradient.flatten() if fault == 'shape' else gradient.double()

    monkeypatch.setattr(torch.Tensor, 'grad', property(read_gradient))
    report = run_smoke()
    assert report['passed'] is False
    assert report['error'] == {'type': 'ValueError',
                               'message': f'gradient: {fault} mismatch'}
    assert 'updated_parameter' not in report['checks']
    json.dumps(report, allow_nan=False)


@pytest.mark.parametrize('outcome,expected', [
    ('Apple M4 Pro\n', 'Apple M4 Pro'),
    ('', 'unknown/empty CPU brand'),
    ('error', 'unknown/CPU brand query failed'),
])
def test_darwin_hardware_record(monkeypatch, outcome, expected):
    monkeypatch.setattr(infrastructure.platform, 'system', lambda: 'Darwin')
    calls = []

    def query(argv, **kwargs):
        calls.append((argv, kwargs))
        if outcome == 'error':
            raise OSError('controlled unavailable query')
        return subprocess.CompletedProcess(argv, 0, outcome, '')

    monkeypatch.setattr(subprocess, 'run', query)
    report = run_smoke()
    assert report['passed'] is True
    assert report['environment']['hardware'] == expected
    assert calls == [(['/usr/sbin/sysctl', '-n', 'machdep.cpu.brand_string'],
                      {'capture_output': True, 'text': True, 'check': True})]
    json.dumps(report, allow_nan=False)


def test_non_darwin_hardware_does_not_query_sysctl(monkeypatch):
    monkeypatch.setattr(infrastructure.platform, 'system', lambda: 'Linux')
    monkeypatch.setattr(infrastructure.platform, 'processor', lambda: 'example CPU')

    def unexpected(*args, **kwargs):
        pytest.fail('sysctl must be Darwin-only')

    monkeypatch.setattr(subprocess, 'run', unexpected)
    assert run_smoke()['environment']['hardware'] == 'example CPU'


def test_update_rejection(monkeypatch):
    monkeypatch.setattr(torch.optim.SGD, 'step', lambda self: None)
    report = run_smoke()
    assert report['passed'] is False
    assert 'updated_parameter' in report['error']['message']


def test_observed_device_rejection(monkeypatch):
    monkeypatch.setattr(infrastructure, 'resolve_device', lambda value: torch.device('cpu:0'))
    report = run_smoke()
    assert report['passed'] is False
    assert 'device' in report['error']['message']


@pytest.mark.parametrize('args,code', [([], 0), (['--device', 'auto'], 1), (['--device'], 2)])
def test_cli(args, code):
    result = subprocess.run([sys.executable, '-m', 'see_you.infrastructure', *args],
                            env={**os.environ, 'PYTHONPATH': 'src'}, capture_output=True, text=True)
    assert result.returncode == code
    report = json.loads(result.stdout)
    assert report['passed'] == (code == 0)
    assert ('error:' in result.stderr) == (code != 0)
    if code:
        assert result.stderr.endswith('error: ' + report['error']['message'] + '\n')
    else:
        assert set(report['environment']) == {'python', 'torch', 'os', 'os_version',
                                             'architecture', 'hardware', 'cuda_build', 'cuda_runtime', 'driver',
                                             'mps_fallback_observed'}
        assert all(check['passed'] for check in report['checks'].values())


@pytest.mark.parametrize('value', ['mps', 'cuda', 'cuda:1'])
def test_unavailable(monkeypatch, value):
    monkeypatch.setattr(torch.backends.mps, 'is_built', lambda: False)
    monkeypatch.setattr(torch.cuda, 'is_available', lambda: False)
    report = run_smoke(value)
    assert report['passed'] is False
    assert report['resolved'] is None
    assert report['checks'] == {}
    assert report['error']['type'] == 'RuntimeError'


@pytest.mark.parametrize('value', [None, 'cpu', 'auto'])
def test_configuration_preserved(value):
    before = (dict(os.environ), torch.get_default_dtype(), torch.get_default_device(),
              torch.get_num_threads(), torch.get_float32_matmul_precision(),
              torch.are_deterministic_algorithms_enabled())
    report = run_smoke(value)
    after = (dict(os.environ), torch.get_default_dtype(), torch.get_default_device(),
             torch.get_num_threads(), torch.get_float32_matmul_precision(),
             torch.are_deterministic_algorithms_enabled())
    assert before == after
    assert report['passed'] == (value != 'auto')


def test_cuda_descriptor_does_not_imply_execution(monkeypatch):
    monkeypatch.setattr(torch.cuda, 'is_available', lambda: True)
    monkeypatch.setattr(torch.cuda, 'device_count', lambda: 1)
    def reject_transfer(self, device):
        raise RuntimeError('mocked CUDA transfer unavailable')
    monkeypatch.setattr(torch.Tensor, 'to', reject_transfer)
    report = run_smoke('cuda')
    assert report['resolved'] == 'cuda:0'
    assert report['passed'] is False
    assert report['error']['message'] == 'mocked CUDA transfer unavailable'
