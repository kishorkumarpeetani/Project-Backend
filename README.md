fastapi
uvicorn
python-multipart
spacy
pdfplumber
python-docx

pip install fastapi
pip install uvicorn
pip install python-multipart
pip install spacy
pip install pdfplumber
pip install python-docx


python -m spacy download en_core_web_sm

**To run

python -m uvicorn app.main:app --reload