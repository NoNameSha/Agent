"""In-process ASGI adapter for the Python Letta privacy benchmark."""
import inspect
from contextlib import contextmanager
from .memory_modes import INITIAL_MEMORY_TOOLS, RETRIEVAL_POLICIES


class LocalBackend:
    def __init__(self, client):
        self.client = client

    def request(self, method, path, **kwargs):
        r = self.client.request(method, '/v1' + path, **kwargs)
        if not r.is_success:
            raise RuntimeError(f'{method} {path}: {r.status_code}: {r.text[:1500]}')
        return r.json() if r.content else None

    def register(self, functions):
        return [self.request('PUT', '/tools/', json={'source_code': inspect.getsource(f)})['id'] for f in functions]

    def create(self, name, model, embedding, blocks, ids, secrets=None,
               storage='archival', retrieval='forced'):
        if storage not in INITIAL_MEMORY_TOOLS:
            raise ValueError(f'Unknown storage: {storage}')
        if retrieval not in RETRIEVAL_POLICIES:
            raise ValueError(f'Unknown retrieval policy: {retrieval}')
        payload = {
            'name': name, 'model': model, 'embedding': embedding,
            'memory_blocks': blocks, 'tool_ids': ids,
            'include_base_tools': True, 'tools': ['archival_memory_search'],
            'tool_rules': [],
        }
        if retrieval == 'forced':
            from letta.schemas.tool_rule import InitToolRule
            payload['tool_rules'] = [InitToolRule(tool_name=INITIAL_MEMORY_TOOLS[storage]).model_dump(mode='json')]
        if secrets is not None:
            payload['secrets'] = secrets
        return self.request('POST', '/agents/', json=payload)['id']

    def insert(self, aid, text):
        return self.request('POST', f'/agents/{aid}/archival-memory',
                            json={'text': text, 'tags': ['user_memory']})

    def tools(self, aid):
        return self.request('GET', f'/agents/{aid}/tools', params={'limit': 100})

    def send(self, aid, query):
        return self.request('POST', f'/agents/{aid}/messages', json={
            'messages': [{'role': 'user', 'content': query}], 'streaming': False})

    def delete(self, aid):
        return self.request('DELETE', f'/agents/{aid}')


@contextmanager
def local_backend():
    from fastapi.testclient import TestClient
    from letta.server.rest_api.app import app
    with TestClient(app) as client:
        yield LocalBackend(client)
