import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import json

from pathlib import Path
from io import BytesIO
from collections import Counter
from pypdf import PdfReader
from docx import Document

import engine
import advanced

# Locate existing project functions
def get_function(name):
    for module in (advanced, engine):
        if hasattr(module, name):
            return getattr(module, name)
    raise ImportError(f"Missing project function: {name}")

enrich = get_function("enrich")
semantic_compare = get_function("semantic_compare")
retrieve = get_function("retrieve")

# PAGE CONFIGURATION

st.set_page_config(
    page_title="LegalMind AI",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# PREMIUM WEBSITE DESIGN

st.markdown("""
<style>

.stApp {
    background: #080f19;
    color: #e2e8f0;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #101b2b;
    border-right: 1px solid #243448;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #f1f5f9 !important;
    letter-spacing: -0.7px;
}

.hero {
    padding: 55px 38px;
    margin-bottom: 25px;
    border: 1px solid #29463f;
    border-radius: 22px;
    background: linear-gradient(90deg, #080f19 8%, rgba(8,15,25,.91) 42%, rgba(8,15,25,.35)), url("data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMjAwIiBoZWlnaHQ9IjYwMCIgdmlld0JveD0iMCAwIDEyMDAgNjAwIj48ZGVmcz48bGluZWFyR3JhZGllbnQgaWQ9ImciIHgyPSIxIiB5Mj0iMSI+PHN0b3Agc3RvcC1jb2xvcj0iIzIzM2I0MCIvPjxzdG9wIG9mZnNldD0iMSIgc3RvcC1jb2xvcj0iIzEwMWIyYiIvPjwvbGluZWFyR3JhZGllbnQ+PC9kZWZzPjxyZWN0IHdpZHRoPSIxMjAwIiBoZWlnaHQ9IjYwMCIgZmlsbD0idXJsKCNnKSIvPjxnIGZpbGw9IiNjNmIyOGIiIHN0cm9rZT0iI2Q0YjU3OSIgc3Ryb2tlLXdpZHRoPSIyIiBvcGFjaXR5PSIuNTUiPjxwYXRoIGQ9Ik01ODAgMTgwIEw4NzAgNDAgMTE2MCAxODAgWiIvPjxwYXRoIGQ9Ik02MTAgMTkwIEgxMTMwIFYyMTAgSDYxMFoiLz48cGF0aCBkPSJNNjIwIDQ5MCBIMTEyMCBWNTEwIEg2MjBaIE01OTAgNTE1IEgxMTUwIFY1MzUgSDU5MFogTTU2MCA1NDAgSDExODAgVjU2NSBINTYwWiIvPjxyZWN0IHg9IjY1MCIgeT0iMjIwIiB3aWR0aD0iNTUiIGhlaWdodD0iMjYwIiByeD0iMyIvPjxwYXRoIGQ9Ik02NDIgMjEwIGg3MSB2MTUgaC03MXogTTY0MiA0NzUgaDcxIHYxNSBoLTcxeiIvPjxyZWN0IHg9Ijc2MCIgeT0iMjIwIiB3aWR0aD0iNTUiIGhlaWdodD0iMjYwIiByeD0iMyIvPjxwYXRoIGQ9Ik03NTIgMjEwIGg3MSB2MTUgaC03MXogTTc1MiA0NzUgaDcxIHYxNSBoLTcxeiIvPjxyZWN0IHg9Ijg3MCIgeT0iMjIwIiB3aWR0aD0iNTUiIGhlaWdodD0iMjYwIiByeD0iMyIvPjxwYXRoIGQ9Ik04NjIgMjEwIGg3MSB2MTUgaC03MXogTTg2MiA0NzUgaDcxIHYxNSBoLTcxeiIvPjxyZWN0IHg9Ijk4MCIgeT0iMjIwIiB3aWR0aD0iNTUiIGhlaWdodD0iMjYwIiByeD0iMyIvPjxwYXRoIGQ9Ik05NzIgMjEwIGg3MSB2MTUgaC03MXogTTk3MiA0NzUgaDcxIHYxNSBoLTcxeiIvPjxyZWN0IHg9IjEwOTAiIHk9IjIyMCIgd2lkdGg9IjU1IiBoZWlnaHQ9IjI2MCIgcng9IjMiLz48cGF0aCBkPSJNMTA4MiAyMTAgaDcxIHYxNSBoLTcxeiBNMTA4MiA0NzUgaDcxIHYxNSBoLTcxeiIvPjwvZz48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNkNGI1NzkiIHN0cm9rZS13aWR0aD0iNSIgb3BhY2l0eT0iLjY1Ij48cGF0aCBkPSJNODcwIDgwIFYxNTAgTTgzMCAxMDAgSDkxMCBNODQwIDEwMCBMODIwIDEzNSBIODYwIFogTTkwMCAxMDAgTDg4MCAxMzUgSDkyMCBaIE04NDUgMTUwIEg4OTUiLz48L2c+PC9zdmc+") center right / cover no-repeat;
    animation: appear 0.7s ease;
}

.hero h1 {
    font-size: clamp(38px, 6vw, 65px);
    font-weight: 800;
    margin: 15px 0;
    color: #ffffff !important;
}

.hero p {
    color: #a9b9c9;
    font-size: 18px;
    line-height: 1.7;
}

.eyebrow {
    color: #d4b579;
    font-size: 11px;
    letter-spacing: 2.5px;
    font-weight: 700;
}

.status {
    display: inline-block;
    background: #123b30;
    color: #6ee7b7;
    padding: 8px 15px;
    border-radius: 30px;
    font-size: 12px;
    margin-top: 15px;
}

.feature-card {
    background: #101b2b;
    border: 1px solid #243448;
    padding: 22px;
    border-radius: 16px;
    min-height: 145px;
    margin-bottom: 20px;
    transition: transform 0.2s, border-color 0.2s;
    animation: appear 0.6s ease;
}

.feature-card:hover {
    transform: translateY(-4px);
    border-color: #34d399;
}

.feature-card h3 {
    color: #6ee7b7 !important;
    font-size: 18px;
}

.feature-card p {
    color: #94a3b8;
    font-size: 14px;
    line-height: 1.6;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #142334, #101b2b);
    padding: 22px;
    border: 1px solid #29463f;
    border-radius: 16px;
    animation: appear 0.5s ease;
}

[data-testid="stMetricValue"] {
    color: #6ee7b7;
    font-weight: 700;
}

[data-testid="stForm"] {
    background: #101b2b;
    border: 1px solid #243448;
    padding: 25px;
    border-radius: 18px;
}

.stTextArea textarea,
.stTextInput input {
    background: #0b1523 !important;
    color: #e2e8f0 !important;
    border-radius: 10px !important;
}

.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stFormSubmitButton button {
    background: linear-gradient(90deg, #059669, #10b981);
    color: white;
    border: none;
    padding: 12px 25px;
}

.stFormSubmitButton button:hover {
    background: #047857;
    transform: translateY(-2px);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    flex-wrap: wrap;
}

.stTabs [data-baseweb="tab"] {
    background: #101b2b;
    border-radius: 9px;
    padding: 10px 14px;
    color: #cbd5e1;
}

.stTabs [aria-selected="true"] {
    background: #164e3c;
    color: #6ee7b7 !important;
}

[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 30px;
    margin-top: 40px;
    border-top: 1px solid #243448;
    font-size: 13px;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(8px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media(prefers-reduced-motion: reduce) {
    * {
        animation: none !important;
        transition: none !important;
    }
}

</style>

<div class="hero">
    <div class="eyebrow">
        LEGAL TECHNOLOGY / RESEARCH EDITION
    </div>
    <h1>LegalMind AI.</h1>
    <p>
        Understand contracts. Discover changes.
        Find the evidence that matters.
    </p>
    <div class="eyebrow">
        DOCUMENT INTELLIGENCE · EXPLAINABLE NLP · CLOUD WORKSPACE
    </div>
    <div class="status">
        ● Cloud Workspace
    </div>
</div>
""", unsafe_allow_html=True)

# FEATURE CARDS

features = [
    (
        "01 / Contract Intelligence",
        "Extract clauses, obligations, financial values and important contract categories."
    ),
    (
        "02 / Change Detection",
        "Compare original and revised agreements to identify numerical changes."
    ),
    (
        "03 / Evidence Discovery",
        "Retrieve relevant contract passages using natural language queries."
    ),
    ("04 / Document Authenticity", "Inspect metadata, file fingerprints and differences against a trusted reference.")
]

for col, feature in zip(st.columns(4), features):
    with col:
        st.markdown(
            f"""
            <div class="feature-card">
                <h3>{feature[0]}</h3>
                <p>{feature[1]}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.caption(
    "Research prototype • Not legal advice • "
    "Upload public or synthetic documents only. "
    "Documents are processed on the cloud server."
)

# DOCUMENT PROCESSING

def pages(text, upload):

    if upload is None:
        result = [text]

    else:
        raw = upload.getvalue()

        if len(raw) > 10_000_000:
            raise ValueError("Maximum upload size is 10 MB.")

        suffix = Path(upload.name).suffix.lower()

        if suffix == ".pdf":
            pdf = PdfReader(BytesIO(raw))

            if len(pdf.pages) > 100:
                raise ValueError("Maximum 100 pages.")

            result = [
                p.extract_text() or ""
                for p in pdf.pages
            ]

        elif suffix == ".docx":
            result = [
                "\n".join(
                    p.text for p in Document(
                        BytesIO(raw)
                    ).paragraphs
                )
            ]

        elif suffix == ".txt":
            result = [raw.decode("utf-8-sig")]

        else:
            raise ValueError("Unsupported format.")

    if sum(map(len, result)) > 100_000:
        raise ValueError(
            "Maximum 100,000 characters per document."
        )

    return result


# CHART DESIGN

def style_chart(fig, height=350):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#cbd5e1"),
        height=height,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    return fig


# SIDEBAR

with st.sidebar:

    st.title("⚖️ LegalMind")
    st.caption("INTELLIGENCE WORKSPACE")

    st.divider()

    workspace = st.radio("Workspace", ["Contract Intelligence", "Document Authenticity"], key="workspace")
    st.markdown("### Platform capabilities")

    st.markdown("""
    - Contract DNA
    - Numerical comparison
    - Evidence retrieval
    - Entity extraction
    - Obligation analysis
    - Relationship visualization
    - Research metrics
    - Report export
    """)

    st.divider()

    st.info(
        "Cloud mode uses lightweight NLP, "
        "TF-IDF and rule-based extraction."
    )

    st.caption(
        "BERT and LegalBERT are part of the "
        "original research notebook, not the "
        "hosted inference mode."
    )

    if st.button(
        "Clear analysis",
        use_container_width=True
    ):
        st.session_state.pop("analysis", None)
        st.session_state.pop("auth_report", None)

    st.divider()

    st.markdown("**Developed by Abhishek Kumar**")
    st.caption("Applied NLP Research | SAIT | 2026")


# DOCUMENT AUTHENTICITY — independent of contract analysis
import hashlib
import difflib
import zipfile
import re


def inspect_authenticity(upload):
    raw = upload.getvalue()
    if not raw or len(raw) > 10_000_000:
        raise ValueError('File must be nonempty and no larger than 10 MB.')
    suffix = Path(upload.name).suffix.lower()
    metadata, findings = {}, []
    signature = 'Not assessed for this format'
    if suffix == '.pdf':
        reader = PdfReader(BytesIO(raw))
        if reader.is_encrypted:
            raise ValueError('Encrypted PDF: unlock an authorized copy first.')
        if len(reader.pages) > 100:
            raise ValueError('Maximum 100 PDF pages.')
        m = reader.metadata
        if m:
            metadata = {str(k): str(v)[:1000] for k,v in m.items()}
            try:
                created, modified = m.creation_date, m.modification_date
                if created and modified and created > modified:
                    findings.append('PDF creation timestamp is later than modification timestamp; verify metadata.')
            except (ValueError, TypeError):
                findings.append('PDF timestamps could not be reliably interpreted.')
        fields = reader.get_fields() or {}
        sigs = [v for v in fields.values() if v.get('/FT') == '/Sig']
        signed = sum(bool(v.get('/V')) for v in sigs)
        signature = f'{len(sigs)} signature field(s); {signed} populated. Cryptographic validity and signer identity not verified.'
        text = '\n'.join(p.extract_text() or '' for p in reader.pages)
    elif suffix == '.docx':
        with zipfile.ZipFile(BytesIO(raw)) as z:
            if sum(i.file_size for i in z.infolist()) > 50_000_000 or len(z.infolist()) > 2000:
                raise ValueError('DOCX archive exceeds processing limits.')
            signature = 'Signature package present; not validated.' if any(n.startswith('_xmlsignatures/') for n in z.namelist()) else 'No signature package identified.'
        doc = Document(BytesIO(raw))
        props = doc.core_properties
        metadata = {k: str(getattr(props,k)) for k in ('author','last_modified_by','created','modified','revision','title')}
        if props.created and props.modified and props.created > props.modified:
            findings.append('DOCX creation timestamp is later than modification timestamp; verify metadata.')
        text = '\n'.join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])
    elif suffix == '.txt':
        text = raw.decode('utf-8-sig')
    else:
        raise ValueError('Unsupported format.')
    if len(text) > 100_000:
        raise ValueError('Maximum 100,000 extracted characters.')
    if not text.strip():
        findings.append('No extractable text; content comparison is unavailable (OCR not supported).')
    if not metadata:
        findings.append('No supported metadata available; this is not evidence of forgery.')
    return dict(filename=upload.name, sha256=hashlib.sha256(raw).hexdigest(), metadata=metadata, signature=signature, findings=findings, text=text)



if workspace == "Contract Intelligence":
    # CONTRACT INPUT

    st.subheader("01 / Document workspace")

    st.caption(
        "Upload your documents or explore the included example."
    )

    with st.form("contracts"):

        a, b = st.columns(2)

        with a:

            st.markdown("#### Original agreement")

            original = st.text_area(
                "Original contract",
                "The employee must provide 30 days notice "
                "before termination. The employee shall "
                "receive a salary of $5000.",
                height=190
            )

            fa = st.file_uploader(
                "Upload original",
                type=["pdf", "docx", "txt"]
            )

        with b:

            st.markdown("#### Revised agreement")

            revised = st.text_area(
                "Revised contract",
                "The employee must provide 90 days notice "
                "before termination. The employee shall "
                "receive a salary of $4500.",
                height=190
            )

            fb = st.file_uploader(
                "Upload revised",
                type=["pdf", "docx", "txt"]
            )

        query = st.text_input(
            "Evidence query",
            "How much notice is required?"
        )

        analyze_clicked = st.form_submit_button(
            "Analyze contracts →",
            type="primary",
            use_container_width=True
        )


    # ANALYSIS ENGINE

    if analyze_clicked:

        st.session_state.pop("analysis", None)

        try:

            with st.spinner("Analyzing contract intelligence..."):

                pa = pages(original, fa)
                pb = pages(revised, fb)

                if not any(t.strip() for t in pa):
                    raise ValueError(
                        "Original document has no extractable text. "
                        "Scanned PDFs require OCR."
                    )

                if not any(t.strip() for t in pb):
                    raise ValueError(
                        "Revised document has no extractable text."
                    )

                x = enrich(pa, False)
                y = enrich(pb, False)

                if max(
                    len(x["clauses"]),
                    len(y["clauses"])
                ) > 300:
                    raise ValueError(
                        "Maximum 300 clauses per document."
                    )

                st.session_state.analysis = dict(
                    original=x,
                    revised=y,
                    changes=semantic_compare(
                        x["clauses"],
                        y["clauses"],
                        False
                    ),
                    evidence=retrieve(
                        x["clauses"],
                        query
                    )
                )

        except Exception as exc:
            st.error(f"Analysis failed: {exc}")


    # INTELLIGENCE DASHBOARD

    if "analysis" in st.session_state:

        data = st.session_state.analysis
        x = data["original"]
        y = data["revised"]
        changes = data["changes"]

        st.success("Contract analysis completed.")

        st.subheader("02 / Intelligence overview")

        labels = [
            "Original clauses",
            "Revised clauses",
            "Candidate changes",
            "Extracted values"
        ]

        values = [
            len(x["clauses"]),
            len(y["clauses"]),
            len(changes),
            len(x["entities"])
        ]

        for col, label, value in zip(
            st.columns(4), labels, values
        ):
            col.metric(label, value)

        st.write("")

        counts = Counter(
            tag
            for clause in x["clauses"]
            for tag in clause["tags"]
        )

        obligations = sum(
            bool(c["obligation"])
            for c in x["clauses"]
        )

        total = len(x["clauses"])

        left, right = st.columns(2)

        # CATEGORY CHART

        with left:

            if counts:

                chart = go.Figure(
                    go.Bar(
                        x=list(counts.values()),
                        y=list(counts.keys()),
                        orientation="h",
                        marker_color="#34d399"
                    )
                )

                chart.update_layout(
                    title="Detected clause categories",
                    xaxis=dict(dtick=1)
                )

                st.plotly_chart(
                    style_chart(chart),
                    use_container_width=True
                )

            else:
                st.info("No supported categories identified.")

        # OBLIGATION DONUT CHART

        with right:

            if total:

                donut = go.Figure(
                    go.Pie(
                        labels=[
                            "Obligation clauses",
                            "Other clauses"
                        ],
                        values=[
                            obligations,
                            total - obligations
                        ],
                        hole=0.72,
                        marker=dict(
                            colors=["#34d399", "#243448"]
                        )
                    )
                )

                donut.update_layout(
                    title="Obligation distribution",
                    annotations=[
                        dict(
                            text=f"{obligations / total:.0%}",
                            x=0.5,
                            y=0.5,
                            font_size=28,
                            showarrow=False
                        )
                    ]
                )

                st.plotly_chart(
                    style_chart(donut),
                    use_container_width=True
                )

            else:
                st.info("No clauses available.")

        st.caption(
            "Charts represent detected keywords and clauses, "
            "not legal risk or model confidence."
        )

        # INTERACTIVE TABS

        st.subheader("03 / Explore findings")

        tabs = st.tabs([
            "Contract DNA",
            "Compare",
            "Evidence",
            "Entities",
            "Obligations",
            "Relationships",
            "Research",
            "Export"
        ])

        # CONTRACT DNA

        with tabs[0]:

            st.markdown("### Contract structure")

            st.dataframe(
                pd.DataFrame(x["clauses"]),
                hide_index=True,
                use_container_width=True
            )

            st.markdown("#### Categories not identified")

            st.write(
                ", ".join(x["not_identified"]) or "None"
            )

            st.caption(
                "Not identified does not mean legally "
                "required or absent."
            )

        # CONTRACT COMPARISON

        with tabs[1]:

            st.markdown("### Change intelligence")

            st.caption(
                "Numerical change candidates, "
                "not semantic contradiction detection."
            )

            if changes:

                rows = []

                for c in changes:

                    rows.append({
                        "Original": c["original"]["text"],
                        "Revised": c["revised"]["text"],
                        "Finding": c["finding"]
                    })

                st.dataframe(
                    pd.DataFrame(rows),
                    hide_index=True,
                    use_container_width=True
                )

                for c in changes:

                    with st.expander(
                        f"Review clause "
                        f"{c['original']['id']} → "
                        f"{c['revised']['id']}"
                    ):

                        l, r = st.columns(2)

                        with l:
                            st.caption("Original values")
                            st.write(
                                ", ".join(
                                    map(str, c["original"]["values"])
                                )
                            )

                        with r:
                            st.caption("Revised values")
                            st.write(
                                ", ".join(
                                    map(str, c["revised"]["values"])
                                )
                            )

                        st.info(c["finding"])

            else:

                st.info(
                    "No numerical change candidates found. "
                    "This does not establish equivalence."
                )

        # EVIDENCE RETRIEVAL

        with tabs[2]:

            st.markdown("### Evidence discovery")

            st.caption(
                "Ranked evidence candidates, not verified "
                "answers. Scores represent TF-IDF similarity."
            )

            if data["evidence"]:

                st.dataframe(
                    pd.DataFrame(data["evidence"]),
                    use_container_width=True
                )

                for hit in data["evidence"]:

                    with st.expander(
                        f"Page {hit['page']} | "
                        f"Clause {hit['id']} | "
                        f"Similarity {hit['score']:.3f}"
                    ):

                        st.write(hit["text"])

            else:

                st.info("No matching evidence found.")

        # ENTITY EXTRACTION

        with tabs[3]:

            st.markdown("### Extracted contract values")

            st.caption(
                "Numeric rule extraction, "
                "not full named entity recognition."
            )

            st.dataframe(
                pd.DataFrame(x["entities"]),
                hide_index=True,
                use_container_width=True
            )

        # OBLIGATION ANALYSIS

        with tabs[4]:

            st.markdown("### Obligations and deadlines")

            st.dataframe(
                pd.DataFrame(x["timeline"]),
                hide_index=True,
                use_container_width=True
            )

        # RELATIONSHIP GRAPH

        with tabs[5]:

            st.markdown("### Contract relationship network")

            st.caption(
                "Interactive visualization of the first "
                "30 clauses and their extracted values."
            )

            fig = go.Figure()
            clauses = x["clauses"][:30]

            center = (len(clauses) - 1) / 2

            for i, c in enumerate(clauses):

                fig.add_trace(
                    go.Scatter(
                        x=[center, i],
                        y=[1, 0],
                        mode="lines",
                        line=dict(color="#475569"),
                        hoverinfo="skip"
                    )
                )

                fig.add_trace(
                    go.Scatter(
                        x=[i],
                        y=[0],
                        mode="markers+text",
                        text=[f"C{c['id']}"],
                        textposition="top center",
                        hovertext=[c["text"]],
                        hoverinfo="text",
                        marker=dict(
                            size=20,
                            color="#34d399"
                        )
                    )
                )

                for j, v in enumerate(c["values"][:5]):

                    fig.add_trace(
                        go.Scatter(
                            x=[i, i + j * 0.15],
                            y=[0, -1 - j * 0.2],
                            mode="lines+markers+text",
                            text=["", str(v)],
                            textposition="bottom center",
                            marker=dict(
                                size=12,
                                color="#d4b579"
                            ),
                            line=dict(color="#64748b")
                        )
                    )

            fig.add_trace(
                go.Scatter(
                    x=[center],
                    y=[1],
                    mode="markers+text",
                    text=["Contract"],
                    textposition="top center",
                    marker=dict(
                        size=35,
                        color="#d4b579"
                    )
                )
            )

            fig.update_layout(
                showlegend=False,
                xaxis=dict(visible=False),
                yaxis=dict(visible=False)
            )

            st.plotly_chart(
                style_chart(fig, height=500),
                use_container_width=True
            )

        # RESEARCH METRICS

        with tabs[6]:

            st.markdown("### NLP research laboratory")

            st.info(
                "The original research notebook contains "
                "BERT and LegalBERT experiments. "
                "The hosted application uses lightweight NLP."
            )

            st.caption(
                "Upload genuine exported evaluation metrics "
                "to visualize your research results."
            )

            metrics = st.file_uploader(
                "Upload evaluation CSV",
                type=["csv"],
                key="metrics"
            )

            if metrics:

                try:

                    if metrics.size > 1_000_000:
                        raise ValueError("CSV too large.")

                    df = pd.read_csv(metrics)

                    st.dataframe(
                        df,
                        use_container_width=True
                    )

                    nums = df.select_dtypes(
                        "number"
                    ).columns.tolist()

                    if nums:

                        if df.columns[0] not in nums:

                            st.bar_chart(
                                df.set_index(df.columns[0])[nums]
                            )

                        else:

                            st.bar_chart(df[nums])

                except Exception as exc:

                    st.error(str(exc))

        # DOWNLOAD CENTER

        with tabs[7]:

            st.markdown("### Export analysis")

            st.download_button(
                "Download contract clauses CSV",
                pd.DataFrame(
                    x["clauses"]
                ).to_csv(index=False),
                file_name="legalmind-clauses.csv",
                mime="text/csv",
                use_container_width=True
            )

            st.download_button(
                "Download complete analysis JSON",
                json.dumps(
                    data,
                    indent=2,
                    default=str
                ),
                file_name="legalmind-analysis.json",
                mime="application/json",
                use_container_width=True
            )

    else:

        st.info(
            "Your intelligence workspace is ready. "
            "Click Analyze contracts to explore the dashboard."
        )



else:
    st.divider()
    st.subheader('Document Authenticity & Integrity')
    st.caption('Independent verification workspace · Upload public or synthetic files only. No issuer or cryptographic signature verification.')
    with st.container():
        candidate = st.file_uploader('Document to inspect', type=['pdf','docx','txt'], key='auth_candidate')
        reference = st.file_uploader('Trusted original (optional)', type=['pdf','docx','txt'], key='auth_reference')
        if st.button('Verify document', key='auth_run', disabled=candidate is None):
            st.session_state.pop('auth_report', None)
            try:
                report = inspect_authenticity(candidate)
                report['assessment'] = 'Authenticity unverified — review indicators' if report['findings'] else 'Authenticity unverified — no listed indicators found'
                if reference is not None:
                    ref = inspect_authenticity(reference)
                    identical = report['sha256'] == ref['sha256']
                    report['reference'] = {'filename':ref['filename'], 'sha256':ref['sha256'], 'exact_match':identical}
                    report['assessment'] = 'Exact byte match to supplied reference; reference authenticity not verified' if identical else 'File differs from supplied reference; review changes'
                    if report['text'].strip() and ref['text'].strip():
                        a = re.sub(r'\s+', ' ', ref['text']).strip()
                        b = re.sub(r'\s+', ' ', report['text']).strip()
                        report['reference']['normalized_text_match'] = a == b
                        report['reference']['text_diff'] = '\n'.join(difflib.unified_diff(ref['text'].splitlines(),report['text'].splitlines(),fromfile='Reference',tofile='Candidate',lineterm=''))[:20000]
                report.pop('text')
                st.session_state.auth_report = report
            except Exception as exc:
                st.error(f'Verification could not complete: {exc}')
        report = st.session_state.get('auth_report')
        if report and candidate is not None and report['sha256'] == hashlib.sha256(candidate.getvalue()).hexdigest() and ((reference is None and 'reference' not in report) or (reference is not None and report.get('reference',{}).get('sha256') == hashlib.sha256(reference.getvalue()).hexdigest())):
            st.info(report['assessment'])
            st.metric('Review indicators', len(report['findings']))
            for finding in report['findings']:
                st.warning(finding)
            st.write('Signature inspection:', report['signature'])
            st.code(report['sha256'], language=None)
            if report['metadata']:
                st.dataframe(pd.DataFrame(list(report['metadata'].items()),columns=['Property','Value']),hide_index=True)
            if 'reference' in report:
                comparison = report['reference']
                st.write('Exact file match:', comparison['exact_match'])
                if 'normalized_text_match' in comparison:
                    st.write('Extracted text match:', comparison['normalized_text_match'])
                    if comparison['text_diff']:
                        st.code(comparison['text_diff'],language='diff')
            st.download_button('Download verification report',json.dumps(report,indent=2),file_name='legalmind-verification.json',mime='application/json',key='auth_export')
        st.caption('Metadata can be edited. Different hashes can result from ordinary saves. A signature field is not a verified signature. No fraud probability or legal authenticity verdict is produced.')


# WEBSITE FOOTER

st.markdown("""
<div class="footer">
    <strong>LegalMind AI</strong><br><br>
    Developed by Abhishek Kumar<br>
    Natural Language Processing Research Project<br>
    Southern Alberta Institute of Technology · 2026<br><br>
    Explainable Intelligence. Evidence-Driven Analysis.<br>
    Academic Research Prototype — Not Legal Advice.
</div>
""", unsafe_allow_html=True)
