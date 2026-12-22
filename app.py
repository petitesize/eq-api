from fastapi import FastAPI
app = FastAPI()

@app.get("/healthz")
def health(): return {"status": "ok"}

@app.get("/equipment")
def list_eq(): return [{"id": 1, "name": "HPLC"}, {"id": 2, "name": "GC-MS2"}]