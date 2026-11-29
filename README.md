# LegalMind AI | Streamlit edition
Academic contract intelligence prototype. No paid APIs or model downloads in the default cloud mode.

## Deploy
Extract this ZIP. Upload its contents (including hidden .streamlit directory if possible) to a GitHub repository. At https://share.streamlit.io/ create an app from that repository, branch main, entrypoint app.py. Select Python 3.11 or 3.12 if available.

## Local run
`python -m pip install -r requirements.txt`

`python -m streamlit run app.py`

## Scope
Cloud mode reuses the original rule-based engine, TF-IDF evidence ranking and numerical comparison. It does not run BERT, LegalBERT, spaCy NER, neural NLI or hybrid retrieval. The original Colab notebook is included in research/ for separate experiments. Keep trained weights backed up separately. Upload genuine metrics CSV in the research tab. Do not upload confidential contracts. No OCR or legal advice. The app does not establish legal equivalence or correctness.

## Verification
Run `python -m unittest discover -s tests`. The full Streamlit deployment requires a live smoke test after installing dependencies. The included notebook is the original research version, not a consolidated retraining release.
