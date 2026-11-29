import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

PATTERNS={'termination':r'terminat|notice period','confidentiality':r'confidential|disclos','payment':r'payment|salary|rent|compensation','renewal':r'renew|expir','liability':r'liabil|indemnif','governing law':r'governing law|jurisdiction'}

def analyze(pages):
    clauses=[]
    for page,text in enumerate(pages,1):
        for s in re.split(r'(?<=[.!?])\s+|\n+',text):
            s=s.strip()
            if not s: continue
            tags=[k for k,p in PATTERNS.items() if re.search(p,s,re.I)]
            clauses.append({'id':len(clauses)+1,'page':page,'text':s,'tags':tags,'obligation':bool(re.search(r'\b(must|shall|required to)\b',s,re.I)), 'values':re.findall(r'\b\d+(?:\.\d+)?\s*(?:days?|months?|years?|weeks?)\b|\$\s*[\d,.]+',s,re.I)})
    return {'clauses':clauses,'not_identified':[k for k in PATTERNS if not any(k in c['tags'] for c in clauses)],'method':'Rule-based baseline; not legal advice'}

def retrieve(clauses,query,k=5):
    if not clauses or not query.strip(): return []
    try:
        x=TfidfVectorizer(ngram_range=(1,2)).fit_transform([c['text'] for c in clauses]+[query])
    except ValueError: return []
    scores=cosine_similarity(x[-1],x[:-1]).ravel()
    return [dict(clauses[i],score=round(float(scores[i]),4)) for i in scores.argsort()[::-1][:k] if scores[i]>0]

def compare(a,b):
    results=[]
    for c in a:
        hits=retrieve(b,c['text'],1)
        if not hits: continue
        d=hits[0]
        if d['score']>=.25 and c['tags'] and set(c['tags'])&set(d['tags']) and c['values']!=d['values'] and c['values'] and d['values']:
            results.append({'original':c,'revised':d,'finding':'Potential numerical change; verify scope and applicability'})
    return results
