"""Local, optional neural models; no remote inference API."""
import re, os
from functools import lru_cache
from pathlib import Path
from engine import retrieve, compare, analyze
import numpy as np

@lru_cache(maxsize=1)
def encoder():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2',device='cpu')
@lru_cache(maxsize=1)
def nli():
    from transformers import pipeline
    return pipeline('text-classification',model='cross-encoder/nli-deberta-v3-small',device=-1)
@lru_cache(maxsize=1)
def reranker():
    from sentence_transformers import CrossEncoder
    return CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2',device='cpu')
@lru_cache(maxsize=1)
def ner():
    import spacy
    return spacy.load('en_core_web_sm')

def hybrid(clauses,query,k=5):
    if not clauses or not query.strip(): return []
    import faiss
    from rank_bm25 import BM25Okapi
    texts=[c['text'] for c in clauses]; tokens=lambda s:re.findall(r'\w+',s.lower())
    sparse=BM25Okapi([tokens(t) or ['_'] for t in texts]).get_scores(tokens(query))
    vec=np.asarray(encoder().encode(texts,normalize_embeddings=True),dtype='float32'); q=np.asarray(encoder().encode([query],normalize_embeddings=True),dtype='float32')
    index=faiss.IndexFlatIP(vec.shape[1]); index.add(vec); _, ids=index.search(q,len(texts))
    scores=np.zeros(len(texts))
    for order in [np.argsort(-sparse),ids[0]]:
        for rank,i in enumerate(order): scores[i]+=1/(60+rank+1)
    candidates=np.argsort(-scores)[:min(20,len(texts))]; ranks=reranker().predict([(query,texts[i]) for i in candidates]); order=np.argsort(-np.asarray(ranks))[:k]
    return [dict(clauses[int(candidates[j])],score=float(ranks[j]),method='BM25 + FAISS + RRF + cross-encoder (raw score)') for j in order]

def infer(premise,hypothesis):
    result = nli()({'text':premise,'text_pair':hypothesis},truncation=True,max_length=512)
    return result[0] if isinstance(result,list) else result

def enrich(pages,neural=False):
    result=analyze(pages); entities=[]; edges=[]; timeline=[]; summary=[]
    for c in result['clauses']:
        if neural:
            doc=ner()(c['text']); found=[{'text':e.text,'type':e.label_} for e in doc.ents if e.label_ in ('PERSON','ORG','DATE','MONEY','GPE','TIME')]
        else: found=[{'text':v,'type':'VALUE'} for v in c['values']]
        for e in found:
            entities.append(dict(e,clause=c['id'],page=c['page'])); edges.append({'source':f"Clause {c['id']}",'target':e['text'],'relation':'mentions'})
        if c['obligation']:
            summary.append(c); timeline.extend(dict(value=v,clause=c['id'],page=c['page'],evidence=c['text']) for v in c['values'])
        for name in ('logistic','svm'):
            path=Path(__file__).parent/'models'/f'{name}.joblib'
            if path.exists():
                import joblib
                c[name]=str(joblib.load(path).predict([c['text']])[0])
    return dict(result,entities=entities,graph=edges,timeline=timeline,summary=summary[:8],entity_method='spaCy' if neural else 'numeric rules')

def semantic_compare(a,b,neural=False):
    if not neural:return compare(a,b)
    out=[]
    if not a or not b:return out
    av=encoder().encode([c['text'] for c in a],normalize_embeddings=True); bv=encoder().encode([c['text'] for c in b],normalize_embeddings=True); sim=av@bv.T
    for i,c in enumerate(a):
        j=int(np.argmax(sim[i])); d=b[j]
        if sim[i,j]<.55 or c['text']==d['text']:continue
        out.append({'original':c,'revised':d,'similarity':float(sim[i,j]),'nli':infer(c['text'],d['text']),'reverse_nli':infer(d['text'],c['text']),'finding':'Candidate semantic change; verify parties, scope and effective dates'})
    return out
