import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from io import BytesIO
from pathlib import Path
from pypdf import PdfReader
from docx import Document
from engine import retrieve
from advanced import enrich, semantic_compare

st.set_page_config(page_title='LegalMind AI', page_icon='⚖️', layout='wide')
st.title('LegalMind AI')
st.caption('CONTRACT INTELLIGENCE  /  NLP RESEARCH WORKSPACE')
st.warning('Research prototype, not legal advice. Upload public or synthetic documents only. The cloud server processes your text.')

def pages(text, upload):
    if upload is None: result=[text]
    else:
        raw=upload.getvalue()
        if len(raw)>10_000_000: raise ValueError('Maximum upload size is 10 MB.')
        suffix=Path(upload.name).suffix.lower()
        if suffix=='.pdf':
            pdf=PdfReader(BytesIO(raw))
            if len(pdf.pages)>100: raise ValueError('Maximum 100 pages.')
            result=[p.extract_text() or '' for p in pdf.pages]
        elif suffix=='.docx': result=['\n'.join(p.text for p in Document(BytesIO(raw)).paragraphs)]
        elif suffix=='.txt': result=[raw.decode('utf-8-sig')]
        else: raise ValueError('Unsupported format.')
    if sum(map(len,result))>100_000: raise ValueError('Maximum 100,000 extracted characters per document.')
    return result

with st.sidebar:
    st.header('Workspace')
    st.info('Cloud mode: rule-based extraction, TF-IDF retrieval and numerical comparison. No transformer weights required.')
    st.caption('BERT / LegalBERT training is available in the research notebook, not in this hosted inference mode.')
    if st.button('Clear analysis'): st.session_state.pop('analysis',None)
with st.form('contracts'):
    a,b=st.columns(2)
    with a:
        original=st.text_area('Original contract','The employee must provide 30 days notice before termination. The employee shall receive a salary of $5000.',height=180)
        fa=st.file_uploader('Upload original',type=['pdf','docx','txt'])
    with b:
        revised=st.text_area('Revised contract','The employee must provide 90 days notice before termination. The employee shall receive a salary of $4500.',height=180)
        fb=st.file_uploader('Upload revised',type=['pdf','docx','txt'])
    query=st.text_input('Evidence query','How much notice is required?')
    go=st.form_submit_button('Analyze contracts',type='primary')
if go:
    st.session_state.pop('analysis',None)
    try:
        with st.spinner('Analyzing contracts…'):
            pa,pb=pages(original,fa),pages(revised,fb)
            if not any(t.strip() for t in pa): raise ValueError('Original has no extractable text. Scanned PDFs require OCR.')
            if fb and not any(t.strip() for t in pb): raise ValueError('Revised file has no extractable text.')
            x,y=enrich(pa,False),enrich(pb,False)
            if max(len(x['clauses']),len(y['clauses']))>300: raise ValueError('Maximum 300 clauses per document.')
            st.session_state.analysis=dict(original=x,revised=y,changes=semantic_compare(x['clauses'],y['clauses'],False),evidence=retrieve(x['clauses'],query))
    except Exception as exc: st.error(f'Analysis failed: {exc}')
if 'analysis' in st.session_state:
    data=st.session_state.analysis; x=data['original']; y=data['revised']; changes=data['changes']
    for col,label,value in zip(st.columns(4),['Original clauses','Revised clauses','Candidate changes','Extracted values'],[len(x['clauses']),len(y['clauses']),len(changes),len(x['entities'])]): col.metric(label,value)
    tabs=st.tabs(['Contract DNA','Compare','Evidence','Entities','Obligation values','Relationships','Research results','Export'])
    with tabs[0]:
        st.dataframe(pd.DataFrame(x['clauses']),hide_index=True,use_container_width=True)
        st.write('Categories not identified:', ', '.join(x['not_identified']) or 'None')
        st.caption('Not identified does not mean legally required or absent.')
    with tabs[1]:
        st.caption('Numerical change candidates only; not semantic contradiction detection.')
        st.dataframe(pd.DataFrame([{'Original':c['original']['text'],'Revised':c['revised']['text'],'Finding':c['finding']} for c in changes]),use_container_width=True)
        if not changes: st.info('No numerical change candidates found. This does not establish equivalence.')
    with tabs[2]:
        st.caption('Ranked evidence candidates, not verified answers. Scores are TF-IDF similarity, not confidence.')
        st.dataframe(pd.DataFrame(data['evidence']),use_container_width=True)
        if not data['evidence']: st.info('No matching evidence found.')
    with tabs[3]:
        st.caption('Numeric rule extraction; not full named entity recognition.')
        st.dataframe(pd.DataFrame(x['entities']),use_container_width=True)
    with tabs[4]: st.dataframe(pd.DataFrame(x['timeline']),use_container_width=True)
    with tabs[5]:
        fig=go.Figure(); clauses=x['clauses'][:30]
        for i,c in enumerate(clauses):
            fig.add_trace(go.Scatter(x=[0,i],y=[1,0],mode='lines',line=dict(color='#64748b'),hoverinfo='skip'))
            fig.add_trace(go.Scatter(x=[i],y=[0],mode='markers+text',text=[str(c['id'])],hovertext=[c['text']],marker=dict(size=14,color='#34d399')))
            for j,v in enumerate(c['values'][:5]):
                fig.add_trace(go.Scatter(x=[i,i+j*.15],y=[0,-1-j*.2],mode='lines+markers+text',text=['',v],marker=dict(color='#d4b579')))
        fig.add_trace(go.Scatter(x=[0],y=[1],mode='markers+text',text=['Contract'],marker=dict(size=24,color='#d4b579')))
        fig.update_layout(showlegend=False,xaxis=dict(visible=False),yaxis=dict(visible=False),height=420)
        st.plotly_chart(fig,use_container_width=True)
    with tabs[6]:
        st.caption('Upload your genuine exported comparison CSV to view research metrics. No precomputed scores supplied.')
        metrics=st.file_uploader('comparison.csv or transformer_metrics.csv',type=['csv'],key='metrics')
        if metrics:
            try:
                if metrics.size>1_000_000: raise ValueError('CSV too large.')
                df=pd.read_csv(metrics); st.dataframe(df)
                nums=df.select_dtypes('number').columns.tolist()
                if nums: st.bar_chart(df.set_index(df.columns[0])[nums] if df.columns[0] not in nums else df[nums])
            except Exception as exc: st.error(str(exc))
    with tabs[7]:
        import json
        st.download_button('Download analysis JSON',json.dumps(data,indent=2),file_name='legalmind-analysis.json',mime='application/json')
else: st.info('Click Analyze contracts to run the included synthetic example.')
