# coding: utf-8
"""数据集取数与目录：覆盖 0.4.0 新增的开放数据能力。"""
import json
import sys
import unittest
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parents[1] / 'scripts'
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from client import ArkvolClient, ArkvolClientError
from datasets import DATASET_DEFINITIONS, datasets_by_group, validate_dataset


class FakeResponse:
    def __init__(self, payload):
        self._payload = json.dumps(payload).encode('utf-8')

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return self._payload


class Recorder:
    def __init__(self, payload=None):
        self.requests = []
        self._payload = payload or {'code': 0, 'data': {'dataset': 'x', 'payload': {'code': 0}}, 'msg': ''}

    def __call__(self, request, timeout=None):
        self.requests.append(request)
        return FakeResponse(self._payload)


def _client(opener):
    return ArkvolClient(base_url='https://example.test', api_key='secret-key',
                        skill_version='0.4.0', opener=opener)


class DatasetClientTests(unittest.TestCase):
    def test_dataset_count_is_meaningful(self):
        """开放的数据集必须显著多于原来的页面聚合，否则等于没开放。"""
        self.assertGreaterEqual(len(DATASET_DEFINITIONS), 40)
        groups = datasets_by_group()
        for group in ('cn', 'hk', 'us', 'macro'):
            self.assertIn(group, groups)
            self.assertTrue(groups[group], f'{group} 组不应为空')

    def test_fetch_dataset_builds_expected_url(self):
        opener = Recorder()
        _client(opener).fetch_dataset('cn-alla-series', params={'days': '365'})
        self.assertEqual(opener.requests[0].full_url,
                         'https://example.test/api/data/dataset/cn-alla-series?days=365')
        self.assertEqual(opener.requests[0].get_header('X-api-key'), 'secret-key')

    def test_fetch_dataset_passes_path_params_as_query(self):
        opener = Recorder()
        _client(opener).fetch_dataset('hk-stock-data', params={'stock_code': '00700'})
        self.assertEqual(opener.requests[0].full_url,
                         'https://example.test/api/data/dataset/hk-stock-data?stock_code=00700')

    def test_fetch_dataset_rejects_unknown_param(self):
        """参数必须受白名单约束，避免把任意查询串透传到站内接口。"""
        with self.assertRaises(ArkvolClientError):
            _client(Recorder()).fetch_dataset('cn-gll-data', params={'evil': '1'})

    def test_fetch_dataset_requires_path_param(self):
        with self.assertRaises(ArkvolClientError):
            _client(Recorder()).fetch_dataset('hk-stock-data', params={})

    def test_unknown_dataset_rejected_locally(self):
        with self.assertRaises(ValueError):
            validate_dataset('not-a-dataset')

    def test_catalog_returns_dataset_list(self):
        opener = Recorder({'code': 0, 'data': {'datasets': [{'name': 'a'}], 'dataset_count': 1}, 'msg': ''})
        datasets = _client(opener).list_datasets()
        self.assertEqual(datasets, [{'name': 'a'}])
        self.assertEqual(opener.requests[0].full_url, 'https://example.test/api/data/catalog')


if __name__ == '__main__':
    unittest.main()
