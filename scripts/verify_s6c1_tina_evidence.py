"""Replay the owner-supplied S6c.1 NET/AUT archive without G2 or TINA.

This is a finite developer integrity and conformance check, not a new
solver execution or independent scientific replication. No files extracted.
"""
import tarfile, json, hashlib, re
from collections import defaultdict, deque
from pathlib import Path

def verify(path):
    if not __debug__:
        raise RuntimeError("Run without -O: verification uses assertions")
    with tarfile.open(path, 'r:gz') as tar:
        members=tar.getmembers()
        assert len({m.name for m in members}) == len(members)
        assert all(m.name=='results' and m.isdir() or m.isfile() and re.fullmatch(r'results/[a-zA-Z0-9_.-]+',m.name) for m in members)
        files={m.name.removeprefix('results/'):tar.extractfile(m).read() for m in members if m.isfile()}
    r=json.loads(files['report.json']); assert r['status']=='PASS_SCOPED_CONFORMANCE' and r['external_solver_executed'] is True
    assert r['H1_confirmatory_samples']==r['field_labels']==0 and r['sealed_families_accessed'] is False
    assert len(r['cases'])==11 and len({c['case']['name'] for c in r['cases']})==11
    expected_files={'report.json'}; results=[]
    for row in r['cases']:
        c=row['case']; H=c['horizon']; goals=c['goals']; acts=c['actions']; caps=sorted(set(c['initial'])|set(goals)|{a['produces'] for a in acts}|{p for a in acts for p in a['requires']})
        assert set(row['arms'])=={'ordinary','constructive'}
        for arm,a in row['arms'].items():
            prefix=c['name']+'-'+arm; expected_files.update(prefix+s for s in ('.net','.aut','.stdout','.stderr'))
            for ext in ('net','aut'):
                assert hashlib.sha256(files[prefix+'.'+ext]).hexdigest()==a[ext+'_sha256']
            assert not files[prefix+'.stderr']
            net=files[prefix+'.net'].decode().splitlines(); initial={}; transitions={}
            assert net.pop(0)=='net bounded_profile'
            def arcs(s):
                d={}
                for token in s.split():
                    p,_,w=token.partition('*'); assert p in initial and p not in d; d[p]=int(w or 1); assert d[p]>0
                return d
            for line in net:
                if line.startswith('pl '):
                    p,v=re.fullmatch(r'pl (\w+) \((\d+)\)',line).groups(); assert p not in initial; initial[p]=int(v)
                else:
                    name,left,right=re.fullmatch(r'tr (\w+) (.*?) -> (.*)',line).groups(); assert name not in transitions; transitions[name]=(arcs(left),arcs(right))
            places=tuple(sorted(initial)); m0=tuple(initial[p] for p in places)
            def decode(m):
                d=dict(zip(places,m)); held=frozenset(g for i,g in enumerate(caps) if d[f'p{i}']==1)
                assert all(d[f'p{i}'] in (0,1) and d[f'p{i}']+d[f'n{i}']==1 for i in range(len(caps)))
                ticks=[t for t in range(H+1) if d[f't{t}']==1]; assert len(ticks)==1 and sum(d[f't{t}'] for t in range(H+1))==1
                return ticks[0],held,tuple(d[f'r{i}'] for i in range(len(c['stock'])))
            assert decode(m0)==(0,frozenset(c['initial']),tuple(c['stock']))
            aut=files[prefix+'.aut'].decode().splitlines(); start,n_edges,n_states=map(int,re.fullmatch(r'des\((\d+),(\d+),(\d+)\)',aut.pop(0)).groups()); adj=defaultdict(dict)
            assert len(aut)==n_edges==a['edges'] and n_states==a['states']
            for line in aut:
                x,l,y=re.fullmatch(r'\((\d+),"(\w+)",(\d+)\)',line).groups(); x,y=int(x),int(y); assert 0<=x<n_states and 0<=y<n_states and l not in adj[x]; adj[x][l]=y
            markings={start:m0}; queue=deque([start]); observed=defaultdict(set)
            while queue:
                x=queue.popleft(); m=markings[x]; d=dict(zip(places,m)); tick,held,stock=decode(m)
                # derive enabled labels and successors independently from domain declarations
                domain={f'probe_{tick}_{i}':(tick,held,stock) for i,g in enumerate(goals) if g in held}
                if tick<H:
                    domain[f'wait_{tick}']=(tick+1,held,stock)
                    for i,act in enumerate(acts):
                        if act['generative'] and arm=='ordinary': continue
                        if set(act['requires'])<=held and all(v>=k for v,k in zip(stock,act['consumes'])):
                            out=act['produces']; domain[f'act_{tick}_{i}_{int(out in held)}']=(tick+1,held|{out},tuple(v-k+y for v,k,y in zip(stock,act['consumes'],act['yields'])))
                enabled={l:(inp,out) for l,(inp,out) in transitions.items() if all(d[p]>=w for p,w in inp.items())}
                assert set(enabled)==set(adj[x])==set(domain), (prefix,x,'enabled')
                for l,y in adj[x].items():
                    inp,out=enabled[l]; new=tuple(d[p]-inp.get(p,0)+out.get(p,0) for p in places)
                    assert decode(new)==domain[l],(prefix,x,l,'successor')
                    if l.startswith('probe_'):
                        observed[goals[int(l.rsplit('_',1)[1])]].add(tick); assert x==y
                    if y in markings: assert markings[y]==new
                    else: markings[y]=new; queue.append(y)
            assert set(markings)==set(range(n_states)) and len(set(markings.values()))==n_states
            ticks={g:sorted(ts) for g,ts in observed.items()}; earliest={g:ts[0] for g,ts in ticks.items()}
            assert earliest==a['G2']==a['hand_expected']==a['TINA']==c[arm] and ticks==a['TINA_goal_ticks']
            results.append({'case':c['name'],'arm':arm,'states':n_states,'edges':n_edges,'earliest':earliest,'goal_ticks':ticks,'net_sha256':a['net_sha256'],'aut_sha256':a['aut_sha256']})
        assert row['GOG']==len(set(c['constructive'])-set(c['ordinary']))
    assert set(files)==expected_files
    return {'archive_sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest(),'files':len(files),'report_sha256':hashlib.sha256(files['report.json']).hexdigest(),'arms':len(results),'states':sum(x['states'] for x in results),'edges':sum(x['edges'] for x in results),'raw_hashes_match':44,'empty_stderr':22,'complete_marking_graphs_checked':22,'status':'PASS_RAW_GRAPH_REPLAY','results':results,'file_sha256':{k:hashlib.sha256(v).hexdigest() for k,v in sorted(files.items())}}

if __name__=='__main__':
    import sys
    print(json.dumps(verify(sys.argv[1]),indent=2))
