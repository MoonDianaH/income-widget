<p align="center">
  <img src="https://img.shields.io/badge/backend-FastAPI-009688?logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/frontend-Vue%203-4FC08D?logo=vuedotjs" alt="Vue 3">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License">
</p>

# Income Widget / 收入计算器

A real-time income tracker that shows how much you've earned today and this month — updated every second. Available as a compact desktop-style widget or a full dashboard.

实时收入追踪器，每秒钟更新当日和当月收入。支持紧凑桌面小组件和完整仪表盘两种模式。

---

## Features / 功能

- **Real-time tracking** — income updates every second based on work hours, lunch break, and calendar
- **Two view modes** — compact widget and full dashboard with charts
- **Auto workday calculation** — counts weekdays (Mon-Fri) per month, no manual config
- **Mid-month hire support** — set a start day and income scales proportionally
- **Countdown timer** — shows time remaining until end of work, with progress bar
- **Dark / Light themes** — switch anytime, persisted to config
- **Local + Cloud** — single process locally, or deploy with Docker

---

## Quick Start / 快速开始

### Prerequisites / 环境要求

- Python 3.10+
- Node.js 18+ (only if modifying frontend)

### 1. Clone & setup / 克隆并配置

```bash
git clone https://github.com/<your-username>/income-widget.git
cd income-widget

# Create config from example / 从模板创建配置
cp backend/config.example.json backend/config.json

# Install dependencies / 安装依赖
pip install -r backend/requirements.txt
```

### 2. Run / 运行

```bash
cd backend
uvicorn main:app --host 127.0.0.1 --port 8000
```

Open `http://localhost:8000` for dashboard mode. Add `?mode=compact` for widget mode.

浏览器打开 `http://localhost:8000`，默认仪表盘。加 `?mode=compact` 切换紧凑模式。

### 3. Frontend dev / 前端开发

```bash
cd frontend
npm install
npm run dev          # Dev server with HMR at localhost:5173
npm run build        # Build to backend/static/
```

---

## Docker

```bash
docker build -t income-widget .
docker run -p 8000:8000 -v $(pwd)/backend/config.json:/app/backend/config.json income-widget
```

---

## Configuration / 配置

Edit `backend/config.json` or use the in-app Settings panel:

| Key | Description |
|-----|-------------|
| `theme` | `"dark"` or `"light"` |
| `monthly_income` | Full-month salary / 月薪（全勤） |
| `is_new_hire` | `true` if joined mid-month / 是否本月刚入职 |
| `month_start_day` | Start day this month / 入职日期（1-28） |
| `work_start` | Work start / 上班时间 |
| `work_end` | Work end / 下班时间 |
| `lunch_start` | Lunch break start / 午休开始 |
| `lunch_end` | Lunch break end / 午休结束 |
| `payday` | Payday of month / 发薪日 |

---

## Architecture / 架构

```
income-widget/
├── backend/
│   ├── main.py              FastAPI app (API + static hosting)
│   ├── calculator.py        Core income calculation logic
│   ├── config.py            JSON config manager
│   ├── config.example.json
│   ├── requirements.txt
│   └── static/              Built frontend assets
├── frontend/src/
│   ├── App.vue              Root component (mode switch)
│   ├── components/          Vue components
│   ├── composables/         useIncome, useTheme
│   └── assets/styles/       CSS themes
├── Dockerfile
└── README.md
```

---

## License

MIT
