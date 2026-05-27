"""FastAPI application — API routes and static file hosting."""
import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from calculator import IncomeCalculator
from config import ConfigManager

app = FastAPI(title="Income Widget API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

_config = ConfigManager.load()
_calc = IncomeCalculator(_config)


class SummaryResponse(BaseModel):
    today_earned: float
    month_earned: float
    daily_rate: float
    hourly_rate: float
    today_progress_pct: float
    month_progress_pct: float
    month_label: str
    payday_label: str
    work_days: int
    effective_work_days: int
    work_time_remaining: int
    work_time_progress_pct: float


class ConfigResponse(BaseModel):
    theme: str
    monthly_income: float
    is_new_hire: bool
    month_start_day: int
    work_start: str
    work_end: str
    lunch_start: str
    lunch_end: str
    payday: int


@app.get("/api/summary", response_model=SummaryResponse)
def get_summary():
    return SummaryResponse(
        today_earned=round(_calc.today_earned(), 2),
        month_earned=round(_calc.month_earned(), 2),
        daily_rate=round(_calc.daily_rate(), 2),
        hourly_rate=round(_calc.hourly_rate(), 2),
        today_progress_pct=round(_calc.today_progress_pct(), 1),
        month_progress_pct=round(_calc.month_progress_pct(), 1),
        month_label=_calc.month_label(),
        payday_label=_calc.payday_label(),
        work_days=_calc.work_days,
        effective_work_days=_calc.effective_work_days,
        work_time_remaining=_calc.work_time_remaining(),
        work_time_progress_pct=round(_calc.work_time_progress_pct(), 1),
    )


@app.get("/api/config", response_model=ConfigResponse)
def get_config():
    return ConfigResponse(**_config)


@app.put("/api/config")
def update_config(body: ConfigResponse):
    global _config, _calc
    new_cfg = body.model_dump()
    ConfigManager.save(new_cfg)
    _config = new_cfg
    _calc.set_config(_config)
    return {"ok": True}


STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
if os.path.isdir(STATIC_DIR) and os.path.isfile(os.path.join(STATIC_DIR, "index.html")):
    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        import starlette.responses
        file_path = os.path.join(STATIC_DIR, full_path)
        if os.path.isfile(file_path):
            return starlette.responses.FileResponse(file_path)
        return starlette.responses.FileResponse(os.path.join(STATIC_DIR, "index.html"))
