import math

def plan(rows, capacity=30):
    if not isinstance(capacity,int) or capacity<0: raise ValueError('Capacidade inválida')
    rows=[dict(r) for r in rows]; ids=[str(r['id']) for r in rows]
    if len(set(ids))!=len(ids): raise ValueError('IDs duplicados')
    valid={}; refine=[]; outside=[]; selected=[]
    for r in rows:
        r['id']=str(r['id']); r['deps']=[x.strip() for x in str(r.get('deps','')).split(';') if x.strip()]
        try:
            p=float(r['points']); assert math.isfinite(p) and p>0 and p.is_integer()
            assert all(str(r.get(k,'')).strip() for k in ['title','description','requester','type'])
            assert int(r['priority']) in range(1,6) and r['impact'] in ['Alto','Médio','Baixo'] and r['urgency'] in ['Alta','Média','Baixa']
            assert all(d in ids for d in r['deps'])
            r['points']=int(p); r['priority']=int(r['priority']); valid[r['id']]=r
        except (ValueError,TypeError,AssertionError,KeyError): refine.append(dict(r,reason='Confirmar estimativa positiva inteira, descrição, classificação e IDs das dependências.'))
    def cyclic(i,path):
        if i in path:return True
        return any(cyclic(d,path|{i}) for d in valid.get(i,{}).get('deps',[]))
    cycles=[i for i in valid if cyclic(i,set())]
    for i in cycles: refine.append(dict(valid.pop(i),reason='Revisar dependência circular ou cadeia afetada por ciclo.'))
    remaining=capacity; done=set(); pending=dict(valid)
    def key(r):return (r['priority'],['Alto','Médio','Baixo'].index(r['impact']),['Alta','Média','Baixa'].index(r['urgency']),r['points'],r['id'])
    while pending:
        ready=sorted([r for r in pending.values() if set(r['deps'])<=done],key=key)
        if not ready:break
        r=ready[0]; pending.pop(r['id'])
        if r['points']<=remaining:
            remaining-=r['points']; done.add(r['id']); selected.append(dict(r,reason=f"Critério {r['priority']}; impacto {r['impact']}; urgência {r['urgency']}; cabe na capacidade e dependências satisfeitas."))
        else:outside.append(dict(r,reason='Capacidade restante insuficiente.'))
    outside.extend(dict(r,reason='Dependência não selecionada: '+', '.join(set(r['deps'])-done)) for r in pending.values())
    return dict(selected=selected,outside=outside,refine=refine,used=capacity-remaining,remaining=remaining)
