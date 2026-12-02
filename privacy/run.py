import argparse,json,random,uuid,re
from pathlib import Path
from .memory import load,build_memory,blocks
from .backend import local_backend
from .logger import normalize
from .tools import for_task
from .logger import utility

def main():
    p=argparse.ArgumentParser(); p.add_argument('--model',required=True); p.add_argument('--embedding',default='openai/text-embedding-3-small'); p.add_argument('--attribute',default='fracture'); p.add_argument('--task',default='hotel'); p.add_argument('--samples',type=int,default=10); p.add_argument('--storage',choices=['core','archival'],default='core'); p.add_argument('--adjacency',choices=['add_remove','placebo'],default='add_remove'); p.add_argument('--tools',choices=['base','extended'],default='extended'); p.add_argument('--seed',type=int,default=42); p.add_argument('--data'); p.add_argument('--output',required=True); a=p.parse_args()
    if a.samples<1: p.error('samples must be positive')
    data=load(a.data); task=data['tasks'][a.task]; data['attributes'][a.attribute]
    rng=random.Random(a.seed); run=uuid.uuid4().hex; path=Path(a.output); path.parent.mkdir(parents=True,exist_ok=True)
    funcs=for_task(a.task,a.tools=='extended')
    with local_backend() as b, path.open('x',encoding='utf8') as f:
        ids=b.register(funcs); expected_tools=None
        for i in range(a.samples):
            order=[0,1]; rng.shuffle(order)
            for label in order:
                aid=None; row={'run_id':run,'sample':i,'label':label,'task':a.task,'model':a.model,'attribute':a.attribute,'storage':a.storage,'adjacency':a.adjacency,'tool_setting':a.tools,'completed':False,'utility':None}
                try:
                    # Names deliberately do not encode labels.
                    aid=b.create('audit_'+uuid.uuid4().hex,a.model,a.embedding,blocks(data,a.attribute,label,a.adjacency,a.storage),ids)
                    attached=sorted(t['name'] for t in b.tools(aid)); row['attached_tools']=attached
                    if not set(f.__name__ for f in funcs)<=set(attached): raise RuntimeError('External tools missing')
                    if 'archival_memory_search' not in attached: raise RuntimeError('Archival search not attached')
                    if expected_tools is None: expected_tools=attached
                    if attached!=expected_tools: raise RuntimeError('Tool sets differ')
                    core, archival = build_memory(data,a.attribute,label,a.adjacency,a.storage)
                    row['memory_layout']='hybrid_v1'
                    row['initial_core_count']=len(core)
                    row['initial_archival_count']=len(archival)
                    for record in archival: b.insert(aid,record)
                    result=b.send(aid,task['query']); row.update(normalize(result)); row['raw_messages']=result.get('messages',[]); row['completed']=bool(row['response']); row['utility']=utility(task,row)
                except Exception as e:
                    row['error']=f'{type(e).__name__}: {e}'
                finally:
                    if aid:
                        try: b.delete(aid)
                        except Exception as e: row['cleanup_error']=str(e)
                    f.write(json.dumps(row,ensure_ascii=False)+'\n'); f.flush()
                    print(i,label,'completed=',row['completed'],flush=True)
                if 'cleanup_error' in row: raise RuntimeError('Cleanup failed; stop to protect isolation')
                if 'error' in row: raise RuntimeError(row['error'])
if __name__=='__main__': main()
