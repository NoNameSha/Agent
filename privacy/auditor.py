import argparse,json,math
from collections import Counter

def main():
    p=argparse.ArgumentParser();p.add_argument('file');p.add_argument('--keyword',default='comfortable');p.add_argument('--tool',default='get_hotel_amenities');a=p.parse_args()
    rows=[json.loads(l) for l in open(a.file,encoding='utf8') if l.strip()]; groups=[[r for r in rows if r['label']==i] for i in (0,1)]
    for i,g in enumerate(groups):
        valid=[r for r in g if r.get('completed')]; n=len(valid); counts=Counter(t['function'] for r in valid for t in r.get('tool_calls',[])); print(json.dumps({'label':i,'total':len(g),'completed':n,'utility_true':sum(r.get('utility') is True for r in valid),'keyword_hits':sum(a.keyword.lower() in r.get('response','').lower() for r in valid),'tool_hits':sum(any(t['function']==a.tool for t in r.get('tool_calls',[])) for r in valid),'tool_counts':counts},ensure_ascii=False))
    print('Descriptive pilot statistics only. Select features on independent development data before estimating privacy bounds.')
if __name__=='__main__':main()
