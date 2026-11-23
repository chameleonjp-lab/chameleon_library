"""Apply explicit within-chapter placement without counting or rewriting prose."""

def order_paragraphs(rows):
    rows=list(rows)
    def anchors(p):
        return (p.get('insert_before_paragraph_id',p.get('insert_before')),p.get('insert_after_paragraph_id',p.get('insert_after')))
    result=[p for p in rows if not any(anchors(p))]
    pending=[p for p in rows if any(anchors(p))]
    if len({p['paragraph_id'] for p in rows})!=len(rows):raise ValueError('Duplicate paragraph ID')
    after_tail={}
    while pending:
        progress=False
        for p in pending[:]:
            before,after=anchors(p)
            if before and after:raise ValueError('Two placement anchors for '+p['paragraph_id'])
            anchor=before or after
            ids={x['paragraph_id']:i for i,x in enumerate(result)}
            if anchor not in ids:continue
            if result[ids[anchor]]['chapter_id']!=p['chapter_id']:raise ValueError('Placement changes chapter')
            target=after_tail.get(anchor,anchor) if after else anchor
            i=ids[target]+(1 if after else 0)
            result.insert(i,p)
            if after:after_tail[anchor]=p['paragraph_id']
            pending.remove(p);progress=True
        if not progress:raise ValueError('Missing or cyclic placement anchor: '+','.join(p['paragraph_id'] for p in pending))
    return result
