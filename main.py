from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="SmartPitch API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "SmartPitch API is running"}

@app.get("/clients")
def get_clients():
    return [
        {"id": 1, "name": "ABC Family Office", "aum": "$25M", "risk_band": "Moderate"},
        {"id": 2, "name": "Tata Capital Fund", "aum": "$80M", "risk_band": "Aggressive"},
        {"id": 3, "name": "Mehta Investments", "aum": "$12M", "risk_band": "Conservative"},
    ]

@app.get("/clients/{client_id}")
def get_client(client_id: int):
    clients = {
        1: {"id": 1, "name": "ABC Family Office", "aum": "$25M", "risk_band": "Moderate", "max_equity": 70, "jurisdiction": "India"},
        2: {"id": 2, "name": "Tata Capital Fund", "aum": "$80M", "risk_band": "Aggressive", "max_equity": 85, "jurisdiction": "UK"},
        3: {"id": 3, "name": "Mehta Investments", "aum": "$12M", "risk_band": "Conservative", "max_equity": 50, "jurisdiction": "US"},
    }
    return clients.get(client_id, {"error": "Client not found"})

@app.get("/compliance/check")
def compliance_check(equity: int, jurisdiction: str, client_id: int):
    limits = {"India": 70, "UK": 75, "US": 65}
    limit = limits.get(jurisdiction, 70)
    breach = equity > limit

    disclosures = {
        "India": "SEBI risk profiling & suitability obligations applied. KYC/AML disclosures embedded.",
        "UK": "FCA COBS 9 suitability & Consumer Duty checklist enforced.",
        "US": "SEC Regulation Best Interest disclosures applied.",
    }

    return {
        "compliant": not breach,
        "equity_limit": limit,
        "breach": breach,
        "message": f"Risk breach: {equity}% exceeds {limit}% limit" if breach else "Compliant with suitability rules",
        "disclosure": disclosures.get(jurisdiction, ""),
        "templates_used": [
            "Risk_Band_Template_v3.2",
            f"{jurisdiction}_Disclosure_Clause_v5.1",
            "ESG_Adjustment_Module_v2.0"
        ]
    }

@app.get("/audit/log")
def get_audit_log():
    return [
        {"timestamp": "2026-03-27T18:30:00", "user_id": "banker_A001", "action": "deck_generated", "client": "ABC Family Office", "jurisdiction": "India", "equity": 65, "approved": True},
        {"timestamp": "2026-03-27T17:15:00", "user_id": "banker_B002", "action": "compliance_check", "client": "Tata Capital Fund", "jurisdiction": "UK", "equity": 80, "approved": False},
    ]
