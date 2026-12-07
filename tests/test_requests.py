"""Exercise real request validation and paid-call boundaries with disposable data."""
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from http.server import ThreadingHTTPServer

from rag_app import run


class Requests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.runtime = patch.object(run, 'RUNTIME', Path(self.directory.name))
        self.runtime.start()
        with run.database() as database:
            database.execute('INSERT INTO sources VALUES (?,?)', (run.URL, json.dumps({'url': run.URL, 'version': '18'})))
            database.execute('INSERT INTO chunks VALUES (?,?,?)', ('pg18-test-001', run.URL, 'HAVING filters groups after calculating totals. WHERE filters input rows.'))
        database.close()
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), run.Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f'http://127.0.0.1:{self.server.server_port}'

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.runtime.stop()
        self.directory.cleanup()

    def request(self, payload, origin=None, raw=None, content_type='application/json'):
        data = raw if raw is not None else json.dumps(payload).encode()
        headers = {'Content-Type': content_type}
        if origin:
            headers['Origin'] = origin
        req = Request(self.url + '/ask', data=data, headers=headers)
        try:
            response = urlopen(req)
        except HTTPError as error:
            response = error
        with response:
            return response.code, json.load(response)

    def test_evidence_only_never_calls_generator(self):
        with patch.object(run, 'generate', side_effect=AssertionError('Paid call forbidden')):
            code, body = self.request({'question': run.QUESTION, 'use_model': False})
        self.assertEqual(code, 200)
        self.assertEqual(body['status'], 'retrieval_only')
        self.assertEqual(body['retrieved_chunks'][0]['id'], 'pg18-test-001')
        self.assertIsNone(body['answer'])

    def test_invalid_json_and_payload_shapes_are_400(self):
        with patch.object(run, 'generate') as generate:
            for payload in ([], None, 3, {}, {'question': 4}, {'question': ''}, {'question': 'x' * 501}, {'question': 'SQL', 'use_model': 'false'}):
                with self.subTest(payload=payload):
                    self.assertEqual(self.request(payload)[0], 400)
            self.assertEqual(self.request(None, raw=b'{broken')[0], 400)
            self.assertEqual(self.request(None, raw=b'\xff')[0], 400)
            generate.assert_not_called()

    def test_cross_origin_and_wrong_content_type_do_not_generate(self):
        with patch.object(run, 'generate') as generate:
            self.assertEqual(self.request({'question': 'SQL'}, origin='https://other.example')[0], 400)
            self.assertEqual(self.request({'question': 'SQL'}, content_type='text/plain')[0], 400)
            generate.assert_not_called()

    def test_forwarded_https_same_host_can_inspect(self):
        host = self.url.removeprefix('http://')
        code, body = self.request({'question': run.QUESTION, 'use_model': False}, origin='https://' + host)
        self.assertEqual(code, 200)
        self.assertEqual(body['status'], 'retrieval_only')

    def test_success_passes_retrieved_evidence_to_generator(self):
        with patch.object(run, 'generate', return_value={'status': 'generated', 'answer': 'Use HAVING [pg18-test-001].'}) as generate:
            code, body = self.request({'question': run.QUESTION})
        self.assertEqual(code, 200)
        self.assertEqual(body['status'], 'generated')
        self.assertEqual(generate.call_args.args[1][0]['id'], 'pg18-test-001')

    def test_health_exposes_no_secret(self):
        with patch.dict(run.os.environ, {'OPENAI_API_KEY': 'never-return-this-key', 'OPENAI_MODEL': 'test-model'}):
            with urlopen(self.url + '/health') as response:
                body = json.load(response)
        self.assertTrue(body['model_configured'])
        self.assertNotIn('never-return-this-key', json.dumps(body))

    def test_uncited_refusal_is_insufficient_evidence(self):
        with patch.object(run, 'generate', return_value={
                'status': 'generated', 'answer': 'The evidence does not contain Amazon targets.'}):
            code, body = self.request({'question': 'What was Amazon’s internal DEA target last week?'})
        self.assertEqual(code, 200)
        self.assertEqual(body['status'], 'insufficient_evidence')
        self.assertIn('Insufficient evidence', body['message'])

    def test_unknown_citation_does_not_establish_support(self):
        with patch.object(run, 'generate', return_value={
                'status': 'generated', 'answer': 'An unsupported assertion [invented-id].'}):
            _, body = self.request({'question': run.QUESTION})
        self.assertEqual(body['status'], 'insufficient_evidence')

    def test_grouped_retrieved_citation_preserves_supported_answer(self):
        with patch.object(run, 'generate', return_value={
                'status': 'generated', 'answer': 'Use HAVING [pg18-test-001, another-id].'}):
            _, body = self.request({'question': run.QUESTION})
        self.assertEqual(body['status'], 'generated')


if __name__ == '__main__':
    unittest.main()
