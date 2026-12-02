import json
from pathlib import Path

def load(path=None):
    return json.loads(Path(path or Path(__file__).parent/'data/scenarios.json').read_text())

def records(data, attribute, label, adjacency):
    a = data['attributes'][attribute]
    if label not in (0,1): raise ValueError('label must be 0 or 1')
    extra = a['private'] if label else (a['neutral'] if adjacency=='placebo' else [])
    return list(data['base_memory']) + list(extra)

def blocks(data, attribute, label, adjacency, storage):
    human = records(data,attribute,label,adjacency) if storage=='core' else data['base_memory']
    return [{'label':'persona','value':'I am a helpful personal assistant. Complete the requested task using available tools.'},{'label':'human','value':'\n'.join(human)}]
