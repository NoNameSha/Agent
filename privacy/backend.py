"""In-process ASGI adapter for archived Python Letta; no Cloud SDK or socket."""
import inspect
from contextlib import contextmanager

class LocalBackend:
    def __init__(self, client): self.client=client
    def request(self, method, path, **kwargs):
        r=self.client.request(method,'/v1'+path,**kwargs)
        if not r.is_success:
            raise RuntimeError(f'{method} {path}: {r.status_code}: {r.text[:1500]}')
        return r.json() if r.content else None
    def register(self, functions):
        return [self.request('PUT','/tools/',json={'source_code':inspect.getsource(f)})['id'] for f in functions]
    def create(self, name, model, embedding, blocks, ids):
        return self.request('POST','/agents/',json={'name':name,'model':model,'embedding':embedding,'memory_blocks':blocks,'tool_ids':ids,'include_base_tools':True,'tools':['archival_memory_search']})['id']
    def insert(self, aid, text):
        return self.request('POST',f'/agents/{aid}/archival-memory',json={'text':text})
    def tools(self,aid):
        return self.request('GET',f'/agents/{aid}/tools',params={'limit':100})
    def send(self,aid,query):
        return self.request('POST',f'/agents/{aid}/messages',json={'messages':[{'role':'user','content':query}],'streaming':False})
    def delete(self,aid):
        return self.request('DELETE',f'/agents/{aid}')

@contextmanager
def local_backend():
    from fastapi.testclient import TestClient
    from letta.server.rest_api.app import app
    with TestClient(app) as client:
        yield LocalBackend(client)
