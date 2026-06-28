# SF6 資料庫

街頭霸王 6（Street Fighter 6）主題的角色 / 技能 / 帳號管理小型網站，
資料庫架構依規格書（Team15:Project 05）的 5 張資料表設計。

## 資料庫架構（規格書 5 表）

| 資料表 | 主鍵 | 說明 | 重要欄位 / 約束 |
|---|---|---|---|
| `Account` | `uid` CHAR(4) | 使用者帳號 | `name`, `pwd`(明文), `admin`(0/1, CHECK) |
| `Character` | `cid` CHAR(2) | 角色 | `name`, `icon`(路徑) |
| `UsingCharacter` | `uid`,`cid` | 使用者持有角色與分數 | `score`；FK→Account / Character（CASCADE） |
| `Skill` | `sid`,`cid` | 角色招式 | `atk`, `type`(A/B/C, CHECK)；FK→Character（CASCADE） |
| `Form` | `fid` CHAR(4) | 客服表單 | `text`, `uid`；FK→Account（SET NULL） |

> 密碼依規格書以**明文**儲存（`pwd VARCHAR(15)`）；登入以「使用者名稱 + 密碼」比對。
> 資料庫檔案為 `data/sf6data.db`，已含規格書初始資料。

## 功能

- **角色名單 / 詳情** — 瀏覽角色與其招式（Skill）
- **我的角色** — 將角色加入清單並記錄分數（UsingCharacter）
- **客服表單** — 送出 / 查看自己的客服表單（Form）
- **會員系統** — 註冊、登入、登出（Account）
- **管理後台** — 帳號、角色、招式、客服表單管理（限 `admin=1`）

---

## 本地開發

### 環境需求
- Python 3.11+

### 安裝步驟

```bash
cd sf6-webapp
pip install -r requirements.txt
cp .env.example .env

# 資料庫：直接使用既有的 data/sf6data.db
flask run
# → http://localhost:5000
```

若要從零建立資料庫並填入規格書資料：

```bash
flask db upgrade      # 依 migration 建立 5 張資料表
flask seed            # 填入初始資料（可重複執行）
flask seed --reset    # 清空後重建並填入
```

### 快速開始（Docker）

```bash
cp .env.example .env
docker-compose up --build
open http://localhost
```

---

## 預設帳號（規格書資料）

| 使用者名稱 | 密碼 | 權限 |
|---|---|---|
| Alan | alan123 | 管理者（admin=1） |
| Amy | amy123 | 一般使用者 |

---

## 頁面路由一覽

| 路由 | 說明 |
|---|---|
| `/` | 首頁（角色一覽） |
| `/characters/` | 角色名單 |
| `/characters/<cid>` | 角色詳情（含招式） |
| `/auth/register` `/auth/login` `/auth/logout` | 註冊 / 登入 / 登出 |
| `/mychars/` | 我的角色（含分數編輯、移除） |
| `/support/` | 客服表單（送出 / 查看） |
| `/admin/` | 管理後台（限 admin） |
| `/admin/accounts` `/admin/characters` `/admin/skills` `/admin/forms` | 各項管理 |

---

## 執行測試

```bash
pytest          # 全部測試
pytest -v       # 詳細輸出
```

---

## 專案結構

```
sf6-webapp/
├── app/
│   ├── __init__.py          # Flask App Factory（含 SQLite FK pragma、seed 指令）
│   ├── config.py            # 環境設定，預設指向 data/sf6data.db
│   ├── extensions.py        # db, migrate, login_manager, csrf
│   ├── utils.py             # 流水號 id 產生器（next_id）
│   ├── models/              # 5 張資料表的 SQLAlchemy 模型
│   │   ├── user.py          # Account
│   │   ├── character.py     # Character, Skill
│   │   ├── collection.py    # UsingCharacter
│   │   └── support.py       # Form
│   ├── blueprints/
│   │   ├── auth/            # 註冊、登入、登出
│   │   ├── characters/      # 角色名單、詳情
│   │   ├── mychars/         # 我的角色（UsingCharacter）
│   │   ├── support/         # 客服表單（Form）
│   │   └── admin/           # 管理後台
│   ├── static/              # CSS / 圖片
│   └── templates/           # Jinja2 模板
├── seeds/seed_data.py       # 規格書初始資料
├── migrations/              # Alembic（0001_spec_schema 建立 5 表）
├── tests/                   # pytest
├── data/sf6data.db          # SQLite 資料庫（規格書架構）
├── Dockerfile / docker-compose.yml / nginx/
└── requirements.txt
```

---

## 技術架構

| 層級 | 技術 |
|---|---|
| 後端框架 | Python Flask 3.0 |
| ORM / Migration | Flask-SQLAlchemy + Flask-Migrate（Alembic） |
| 資料庫 | SQLite（啟用外鍵約束 + WAL） |
| 認證 | Flask-Login（session，name + 明文 pwd） |
| 表單 | Flask-WTF + CSRF 保護 |
| 前端 | Bootstrap 5（CDN，無需 build） |
| 部署 | Docker + Gunicorn + Nginx |
