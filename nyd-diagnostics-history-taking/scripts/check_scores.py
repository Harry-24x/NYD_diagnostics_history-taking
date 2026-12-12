#!/usr/bin/env python3
"""Validate scoring JSON. Usage: python check_scores.py scores.json (or - for stdin).
Input: {"scores": {"1": 3, ..., "29": 3}, "unobservable": [18,21],
        "system_review": "complete"} . Use null for item 14; may omit it.
For partial records use null for unknown scored items; no overall /100 then.
Unobservable scored items must be provisionally full or null, never partial.
"""
import json
import sys
from pathlib import Path
MAX = {1:3,2:3,3:6,4:4,5:8,6:4,7:4,8:4,9:4,10:4,11:4,12:4,13:4,15:6,16:4,17:3,18:2,19:2,20:2,21:2,22:2,23:3,24:3,25:3,26:3,27:3,28:3,29:3}
GROUPS = {'opening':[1,2], 'present_illness':list(range(3,10)), 'past_history':list(range(10,14)), 'personal':[15], 'marital_reproductive':[16], 'family':[17], 'humanism':list(range(18,23)), 'technique':list(range(23,30))}
assert sum(MAX.values()) == 100

def validate(data):
    raw = data['scores']
    if not isinstance(raw, dict): raise ValueError('scores must be an object')
    scores = {int(k):v for k,v in raw.items()}
    if len(scores)!=len(raw): raise ValueError('duplicate normalized item')
    if scores.pop(14,None) is not None: raise ValueError('14 has no points')
    if set(scores) != set(MAX): raise ValueError(f'missing/extra items: {sorted(set(scores)^set(MAX))}')
    if data.get('system_review') not in {'complete','partial','missing','unknown'}: raise ValueError('system_review must be complete, partial, missing, or unknown')
    unobs = set(data.get('unobservable',[]))
    if not unobs <= set(MAX): raise ValueError('invalid unobservable items')
    for k,v in scores.items():
        if v is not None and (type(v) is not int or not 0<=v<=MAX[k]): raise ValueError(f'item {k}: invalid points')
        if k in unobs and v not in (None,MAX[k]): raise ValueError(f'item {k}: provisional points must be full or null')
    known = [k for k,v in scores.items() if v is not None]
    observed = [k for k in known if k not in unobs]
    total = sum(scores[k] for k in known)
    provisional = sum(scores[k] for k in known if k in unobs)
    groups = {g:{'score':sum(scores[k] for k in ids if k in known), 'max':sum(MAX[k] for k in ids), 'scored_max':sum(MAX[k] for k in ids if k in known)} for g,ids in GROUPS.items()}
    assert sum(g['score'] for g in groups.values()) == total
    assert sum(g['max'] for g in groups.values()) == 100
    return {'total_out_of_100':total if len(known)==len(MAX) else None, 'scored_points':total,'scored_max':sum(MAX[k] for k in known),'observable_points':sum(scores[k] for k in observed),'observable_max':sum(MAX[k] for k in observed),'provisional_points':provisional,'deductions':100-total if len(known)==len(MAX) else None,'system_review':data['system_review'],'groups':groups}

if __name__ == '__main__':
    try:
        content = sys.stdin.read() if len(sys.argv)==1 or sys.argv[1]=='-' else Path(sys.argv[1]).read_text(encoding='utf-8')
        print(json.dumps(validate(json.loads(content)),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError,OSError) as exc:
        print(f'Invalid score sheet: {exc}',file=sys.stderr)
        sys.exit(1)
