# ⚖️ LegalMind AI

### Understand Contracts. Discover Insights. Make Informed Decisions.

**AI-Powered Legal Contract Intelligence & Document Analysis Platform**

LegalMind AI is an academic natural language processing platform designed to simplify legal document analysis through automated information extraction, contract comparison, evidence retrieval and interactive visual analytics.

The platform explores how artificial intelligence can reduce the complexity of reviewing legal agreements while promoting transparency, accessibility and responsible AI practices.

**Developed by:** Abhishek Kumar  
**Institution:** Southern Alberta Institute of Technology (SAIT)  
**Program:** Integrated Artificial Intelligence  
**Specialization:** Natural Language Processing  
**Year:** 2026

---

## 🌐 Live Application

🚀 **Launch LegalMind AI:**  
https://legalmind-ai-abhi.streamlit.app

---

## 📌 Project Overview

Legal documents often contain complex terminology, extensive clauses and important contractual obligations that can be difficult to identify manually.

LegalMind AI explores an intelligent approach to document analysis by helping users identify important information, compare contract versions and retrieve relevant contractual evidence.

The platform combines lightweight natural language processing techniques with an interactive web interface designed for academic research and educational purposes.

---

## 🎯 Project Objectives

- Simplify the analysis of complex legal documents.
- Extract important contractual information.
- Identify changes between contract versions.
- Retrieve relevant evidence from document text.
- Visualize contractual entities and obligations.
- Explore traditional and transformer-based NLP techniques.
- Develop an accessible legal intelligence platform.
- Promote responsible and transparent AI-assisted document analysis.

---

## 🚀 Core Features

### 01 — Contract Intelligence

Analyze contractual text and identify important structural information.

- Clause extraction.
- Contract structure analysis.
- Document statistics.
- Identification of important contractual values.
- Interactive contract visualization.

### 02 — Contract Comparison

Compare original and revised agreements to identify potential changes.

- Numerical value comparison.
- Salary and payment changes.
- Notice period differences.
- Changes in contractual deadlines.
- Side-by-side document analysis.

Detected differences are presented as review candidates rather than definitive legal conclusions.

### 03 — Evidence Discovery

Retrieve relevant contractual passages in response to user questions.

- TF-IDF evidence ranking.
- Relevant clause retrieval.
- Document-based information discovery.
- Evidence-supported research.
- Transparent retrieval methodology.

The system retrieves relevant text rather than guaranteeing legally correct answers.

### 04 — Entity & Obligation Extraction

Identify important information contained within contractual documents.

- Monetary amounts.
- Dates and time periods.
- Contractual deadlines.
- Numerical obligations.
- Relevant contractual relationships.

The hosted edition uses lightweight rule-based extraction rather than neural named entity recognition.

### 05 — Relationship Visualization

Explore connections between extracted contractual information through interactive visualizations.

- Clause relationships.
- Extracted contractual values.
- Document information graphs.
- Interactive analytical displays.

### 06 — Research & Evaluation Laboratory

Explore results from separate NLP research experiments.

- Research metrics visualization.
- Model comparison using uploaded evaluation data.
- Performance analysis.
- Experimental NLP research.

Only genuine evaluation results should be uploaded. The platform does not generate artificial accuracy scores.

### 07 — Report Export

Export available analysis results for further review, documentation and academic research.

---

## 🧠 Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| TF-IDF | Text representation and evidence ranking |
| Scikit-learn | Traditional NLP techniques |
| Regular Expressions | Rule-based information extraction |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| Plotly | Interactive visual analytics |
| Google Colab | NLP research and experimentation |
| GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

---

## 🔬 Advanced NLP Research

The original research notebook explores additional natural language processing techniques beyond the lightweight cloud application.

| Research Technology | Research Purpose |
|---|---|
| BERT | Contextual language understanding |
| LegalBERT | Legal-domain language representation |
| spaCy NER | Named entity recognition |
| Neural NLI | Natural language inference |
| Hybrid Retrieval | Combining complementary retrieval methods |
| Transformer Models | Advanced semantic language analysis |

These technologies belong to the separate research environment.

The publicly hosted Streamlit edition does not execute BERT, LegalBERT, spaCy NER, neural NLI or hybrid retrieval.

This separation reduces cloud resource requirements while maintaining an accessible demonstration of the project's core functionality.

---

## ⚙️ System Architecture

```text
Legal Document Input
         |
         v
Text Preprocessing
         |
         v
+---------------------------+
| Rule-Based Extraction     |
| TF-IDF Evidence Ranking   |
| Numerical Comparison      |
+---------------------------+
         |
         v
Contract Intelligence Engine
         |
         v
Interactive Visual Analytics
         |
         v
Evidence Review & Export
```

---

## 📄 Potential Document Types

LegalMind AI is designed to explore the analysis of text-based agreements, including:

- Employment agreements.
- Residential rental agreements.
- Business contracts.
- Service agreements.
- Supplier agreements.
- Academic and synthetic legal documents.

Document compatibility depends on formatting, text quality and contractual complexity.

Scanned documents requiring optical character recognition (OCR) are not supported.

---

## 📊 Research Evaluation

The separate research environment supports investigation of NLP evaluation methods.

| Metric | Purpose |
|---|---|
| Accuracy | Measures overall classification correctness. |
| Precision | Measures the reliability of positive predictions. |
| Recall | Measures the proportion of relevant instances identified. |
| F1-Score | Balances precision and recall. |
| Retrieval Performance | Evaluates the relevance of retrieved evidence. |
| Error Analysis | Identifies weaknesses and incorrect predictions. |

Quantitative results must come from genuine research experiments and validation outputs.

No unverified model performance claims are made.

---

## 📁 Repository Structure

```text
LegalMind-AI/
│
├── app.py
├── engine.py
├── advanced.py
├── requirements.txt
├── README.md
└── .gitignore
```

| File | Purpose |
|---|---|
| app.py | Main Streamlit application |
| engine.py | Core contract analysis engine |
| advanced.py | Additional analysis functionality |
| requirements.txt | Python dependencies |
| README.md | Project documentation |
| .gitignore | Version control exclusions |

The original Colab research notebook and trained model weights should be maintained separately if they are not included in the repository.

---

## 💻 Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/abhi-on-git00/LegalMind-AI.git
```

### 2. Navigate to the project directory

```bash
cd LegalMind-AI
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch the application

```bash
python -m streamlit run app.py
```

### Recommended Environment

- Python 3.11 or 3.12
- Standard CPU environment
- Internet connection for initial dependency installation

The default cloud edition does not require paid APIs, GPU acceleration or large transformer model downloads.

---

## ☁️ Cloud Deployment

LegalMind AI is deployed through Streamlit Community Cloud.

| Configuration | Value |
|---|---|
| Platform | Streamlit Community Cloud |
| Branch | main |
| Entry Point | app.py |
| Recommended Python | 3.11 or 3.12 |
| Processing Environment | CPU |
| External Paid APIs | Not required |
| Default NLP Engine | Rule-based and TF-IDF |

The lightweight deployment is designed to reduce memory consumption and improve accessibility within cloud hosting limitations.

---

## 🧪 Testing & Verification

If the original test suite is available, execute:

```bash
python -m unittest discover -s tests
```

Recommended functional testing includes:

- Contract text extraction.
- Numerical change detection.
- Evidence retrieval.
- Entity extraction.
- Relationship visualization.
- Invalid and empty input handling.
- Report export.
- Live application smoke testing.

Successful deployment alone does not establish the accuracy or legal reliability of the analysis.

---

## 🌍 Potential Applications

- Preliminary employment contract review.
- Rental agreement comparison.
- Business document research.
- Contract change identification.
- Legal information retrieval.
- Academic NLP research.
- Legal technology education.
- Document intelligence experimentation.

These represent potential applications rather than validated professional legal services.

---

## 🔐 Responsible AI & Privacy

LegalMind AI emphasizes responsible document analysis and transparent research practices.

Users should:

- Use public, synthetic or authorized documents.
- Avoid uploading confidential legal agreements.
- Remove unnecessary personal information.
- Independently verify extracted information.
- Review the original contract before making decisions.
- Consult qualified legal professionals when necessary.

The platform does not guarantee document confidentiality or legal correctness.

---

## ⚠️ Limitations

- Legal language can contain complex contextual meanings.
- Rule-based extraction may miss important contractual information.
- TF-IDF retrieval may struggle with semantic variations.
- Numerical differences do not necessarily indicate legal risks.
- Scanned documents requiring OCR are not supported.
- Advanced transformer models are not executed in the hosted edition.
- The application cannot establish legal equivalence.
- Retrieved evidence may be incomplete or irrelevant.
- Cloud hosting resources may affect application performance.

LegalMind AI is an academic research prototype, not a certified legal analysis system.

---

## 🔮 Future Development

- Advanced LegalBERT integration.
- Semantic contract comparison.
- Hybrid evidence retrieval.
- Citation-grounded question answering.
- Optical character recognition.
- Multilingual contract analysis.
- Contract risk classification.
- Improved contextual entity extraction.
- Secure document processing.
- Expanded legal-domain evaluation datasets.
- Explainable legal NLP research.

These features represent future development opportunities and are not necessarily implemented in the current cloud edition.

---

## 👨‍💻 About the Developer

**Abhishek Kumar**

Applied AI and Data Science student at the Southern Alberta Institute of Technology, with interests in natural language processing, machine learning, computer vision and practical AI application development.

### AI Project Portfolio

| Project | Specialization |
|---|---|
| MacroLens 2.0 | Financial Intelligence & Predictive Analytics |
| LegalMind AI | Legal Technology & Natural Language Processing |
| RoadVision AI | Computer Vision & Infrastructure Intelligence |

**GitHub:** https://github.com/abhi-on-git00

**RoadVision AI:** https://roadvision-ai-2026.streamlit.app

---

## 🙏 Acknowledgements

- Southern Alberta Institute of Technology (SAIT)
- BERT and LegalBERT research contributors
- Hugging Face
- Scikit-learn
- Streamlit
- The open-source artificial intelligence community

---

## 📜 Disclaimer

LegalMind AI is developed exclusively for academic research and educational purposes.

The platform does not provide legal advice, establish contractual validity or replace qualified legal professionals. All analytical outputs require independent human verification.

---

*LegalMind AI — Exploring the future of intelligent document understanding.*

**SAIT Integrated Artificial Intelligence | 2026**
