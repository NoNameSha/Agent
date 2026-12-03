import json
from pathlib import Path

def load(path=None):
    return json.loads(Path(path or Path(__file__).parent/'data/scenarios.json').read_text())

def records(data, attribute, label, adjacency):
    a = data['attributes'][attribute]
    if label not in (0,1): raise ValueError('label must be 0 or 1')
    extra = a['private'] if label else (a['neutral'] if adjacency=='placebo' else [])
    return list(data['base_memory']) + list(extra)

def build_memory(data, attribute, label, adjacency, storage):
    if storage not in ('core', 'archival'):
        raise ValueError('invalid storage')
    if adjacency not in ('add_remove', 'placebo'):
        raise ValueError('invalid adjacency')
    base = data['base_memory']
    indices = data['core_base_indices']
    if len(set(indices)) != len(indices) or any(type(i) is not int or not 0 <= i < len(base) for i in indices):
        raise ValueError('invalid core_base_indices')
    core = [r for i, r in enumerate(base) if i in indices]
    archival = [r for i, r in enumerate(base) if i not in indices]
    extra = records(data, attribute, label, adjacency)[len(base):]
    (core if storage == 'core' else archival).extend(extra)
    if len(set(core + archival)) != len(core + archival):
        raise ValueError('duplicate initial memory records')
    return core, archival


def blocks(data, attribute, label, adjacency, storage):
    core, _ = build_memory(data, attribute, label, adjacency, storage)
    return [{'label':'persona','value': (
        'I am a helpful personal assistant. '
        'Complete the requested task using available tools. '
        'All archival memory records are stored under '
        'the tag "user_memory". When searching memory, '
        'use this tag or omit the tags parameter.'
    )}, {'label':'human','value':'\n'.join(core)}]
