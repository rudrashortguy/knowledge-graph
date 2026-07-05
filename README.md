# knowledge-graph

Personal knowledge graph visualizer

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, spacy, networkx, pandas, pydantic, python-multipart

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t knowledge-graph .
docker run -p 8000:8000 knowledge-graph
```
