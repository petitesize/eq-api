from fastapi import FastAPI
app = FastAPI()

@app.get("/healthz")
def health(): return {"status": "okk"}

@app.get("/equipment")
def list_eq(name: str | None = None):
    items = [{"id": 1, "name": "HPLC"}, {"id": 2, "name": "GC-MS"}]
    return [i for i in items if name is None or name.lower() in i["name"].lower()]