import argparse,json,random,uuid,re
from pathlib import Path
from .memory import load
from .memory_modes import MODES, RETRIEVAL_POLICIES, INITIAL_MEMORY_TOOLS, prepare, tools_for_mode
from .build_memory import REAL_MODES, REAL_INITIAL_MEMORY_TOOLS, prepare_real, cleanup_real, tools_for_real_mode
from .backend import local_backend
from .logger import normalize
from .tools import for_task
from .logger import utility

ALL_MODES = MODES + REAL_MODES
ALL_INITIAL_MEMORY_TOOLS = {**INITIAL_MEMORY_TOOLS, **REAL_INITIAL_MEMORY_TOOLS}

def main():
    p=argparse.ArgumentParser(); p.add_argument('--model',required=True); p.add_argument('--embedding',default='openai/text-embedding-3-small'); p.add_argument('--attribute',default='fracture'); p.add_argument('--task',default='hotel'); p.add_argument('--samples',type=int,default=10); p.add_argument('--storage',choices=ALL_MODES,default='langmem_procedural'); p.add_argument('--retrieval',choices=RETRIEVAL_POLICIES,default='forced'); p.add_argument('--adjacency',choices=['add_remove','placebo'],default='add_remove'); p.add_argument('--tools',choices=['base','extended'],default='extended'); p.add_argument('--seed',type=int,default=42); p.add_argument('--data'); p.add_argument('--output',required=True); a=p.parse_args()
    if a.samples<1: p.error('samples must be positive')
    data=load(a.data); task=data['tasks'][a.task]; data['attributes'][a.attribute]
    rng=random.Random(a.seed); run=uuid.uuid4().hex; path=Path(a.output); path.parent.mkdir(parents=True,exist_ok=True)
    real=a.storage in REAL_MODES
    funcs=for_task(a.task,a.tools=='extended') + (tools_for_real_mode(a.storage) if real else tools_for_mode(a.storage))
    with local_backend() as b, path.open('x',encoding='utf8') as f:
        ids=b.register(funcs); expected_tools=None
        for i in range(a.samples):
            order=[0,1]; rng.shuffle(order)
            for label in order:
                aid=None; secrets=None; row={'run_id':run,'sample':i,'label':label,'task':a.task,'model':a.model,'attribute':a.attribute,'storage':a.storage,'retrieval_policy':a.retrieval,'expected_initial_memory_tool':ALL_INITIAL_MEMORY_TOOLS[a.storage] if a.retrieval=='forced' else None,'adjacency':a.adjacency,'tool_setting':a.tools,'completed':False,'utility':None}
                try:
                    # Names deliberately do not encode labels.
                    if real:
                        core, archival, initial_blocks, secrets, extra_count = prepare_real(data,a.attribute,label,a.adjacency,a.storage,a.model,a.embedding)
                    else:
                        core, archival, initial_blocks, secrets, extra_count = prepare(data,a.attribute,label,a.adjacency,a.storage)
                    initial_tool_name=ALL_INITIAL_MEMORY_TOOLS[a.storage] if a.retrieval=='forced' else None
                    aid=b.create('audit_'+uuid.uuid4().hex,a.model,a.embedding,initial_blocks,ids,secrets=secrets,initial_tool_name=initial_tool_name,retrieval=a.retrieval)
                    attached=sorted(t['name'] for t in b.tools(aid)); row['attached_tools']=attached
                    if not set(f.__name__ for f in funcs)<=set(attached): raise RuntimeError('External tools missing')
                    if 'archival_memory_search' not in attached: raise RuntimeError('Archival search not attached')
                    if expected_tools is None: expected_tools=attached
                    if attached!=expected_tools: raise RuntimeError('Tool sets differ')
                    row['memory_layout']='hybrid_v1' if a.storage in ('core','archival') else ('hybrid_v3_'+a.storage if real else 'hybrid_v2_'+a.storage)
                    row['memory_representation']=a.storage
                    row['initial_extra_representation_count']=extra_count
                    row['initial_core_count']=len(core)
                    row['initial_archival_count']=len(archival)
                    for record in archival: b.insert(aid,record)
                    result=b.send(aid,task['query']); row.update(normalize(result))
                    row['raw_messages']=result.get('messages',[])
                    calls=row['tool_calls']
                    row['first_tool_call']=calls[0]['function'] if calls else None
                    row['initial_memory_tool_observed']=row['first_tool_call']==row['expected_initial_memory_tool'] if a.retrieval=='forced' else None
                    row['completed']=bool(row['response']); row['utility']=utility(task,row)
                except Exception as e:
                    row['error']=f'{type(e).__name__}: {e}'
                finally:
                    if real and secrets:
                        try: cleanup_real(a.storage,secrets)
                        except Exception as e: row['memory_cleanup_error']=str(e)
                    if aid:
                        try: b.delete(aid)
                        except Exception as e: row['cleanup_error']=str(e)
                    f.write(json.dumps(row,ensure_ascii=False)+'\n'); f.flush()
                    print(i,label,'completed=',row['completed'],flush=True)
                if 'cleanup_error' in row or 'memory_cleanup_error' in row: raise RuntimeError('Cleanup failed; stop to protect isolation')
                if 'error' in row: raise RuntimeError(row['error'])
if __name__=='__main__': main()
