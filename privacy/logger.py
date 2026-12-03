import json
from .memory_modes import MEMORY_TOOLS
from .build_memory import REAL_INITIAL_MEMORY_TOOLS

ALL_MEMORY_TOOLS = set(MEMORY_TOOLS) | set(REAL_INITIAL_MEMORY_TOOLS.values())

def normalize(result):
    responses=[]; calls=[]; returns=[]; pending={}
    for m in result.get('messages',[]):
        kind=m.get('message_type')
        if kind=='assistant_message':
            c=m.get('content','')
            if isinstance(c,list): c=' '.join(x.get('text','') for x in c if isinstance(x,dict))
            if isinstance(c,str): responses.append(c)
        elif kind=='tool_call_message':
            t=m.get('tool_call') or {}; raw=t.get('arguments',{})
            try: args=json.loads(raw) if isinstance(raw,str) else raw
            except ValueError: args={'_unparsed':raw}
            call={'function':t.get('name'),'args':args,'id':t.get('tool_call_id') or t.get('id')}
            calls.append(call)
            if call['id']: pending[call['id']]=call['function']
        elif kind=='tool_return_message':
            returns.append({'function':pending.get(m.get('tool_call_id')),'content':m.get('tool_return'),'status':m.get('status')})
    return {'response':'\n'.join(responses),'tool_calls':calls,'tool_returns':returns,'memory_search_returns':[r for r in returns if r['function'] in ALL_MEMORY_TOOLS],'stop_reason':result.get('stop_reason'),'usage':result.get('usage')}


def utility(task, row):
    """Check simulated action receipts, not the prose, for decision tasks."""
    if task.get('diagnostic'): return None
    if 'action' not in task:
        return all(x.lower() in row.get('response','').lower() for x in task.get('expected',[]))
    receipts=[]
    for item in row.get('tool_returns',[]):
        if item.get('function') != task['action']: continue
        try:
            content=item.get('content')
            receipt=json.loads(content) if isinstance(content,str) else content
            if isinstance(receipt,dict): receipts.append(receipt)
        except (ValueError,TypeError): pass
    return len(receipts)==1 and receipts[0].get('ok') is True
