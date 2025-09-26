from fastapi import FastAPI, Query
from pydantic import BaseModel
from .kpi import monthly_cost_by_service, six_month_trend, top_n_cost_drivers
from .rag import answer_question  # <-- import RAG Q&A
from .recommendations import detect_idle_resources, detect_missing_owner_tags  # <-- NEW

app = FastAPI(title="FinOps Copilot API")

# ===================== ROOT ENDPOINT =====================
@app.get("/")
def root():
    return {"message": "Welcome to the FinOps Copilot API! 🚀"}

# ===================== KPI ENDPOINTS =====================
@app.get("/kpi/monthly-cost")
def get_monthly_cost(month: str = Query(..., description="Invoice month in YYYY-MM format")):
    return {"month": month, "cost_by_service": monthly_cost_by_service(month)}

@app.get("/kpi/trend")
def get_trend():
    return {"trend": six_month_trend()}

@app.get("/kpi/top-drivers")
def get_top_drivers(
    month: str = Query(..., description="Invoice month in YYYY-MM format"),
    n: int = Query(5, description="Top N cost drivers")
):
    return {"month": month, "top_drivers": top_n_cost_drivers(month, n=n)}

# ===================== AI Q&A ENDPOINT =====================
class Question(BaseModel):
    query: str

@app.post("/ask")
def ask_question(q: Question):
    answer = answer_question(q.query)
    return {"query": q.query, "answer": answer}

# ===================== RECOMMENDATION ENDPOINTS =====================
@app.get("/recommend/idle", summary="Detect idle or underutilized resources")
def recommend_idle():
    return {"idle_resources": detect_idle_resources()}

@app.get("/recommend/missing-tags", summary="Detect resources missing owner tags")
def recommend_missing_tags():
    return {"missing_owner_tags": detect_missing_owner_tags()}
