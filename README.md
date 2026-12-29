# 智能管理與智慧客服｜VAE v0.1.0

益力康生技永續智能研究院

**智能管理管內容，智慧客服管客戶。** 先跑一個粉專。Agent 共用核准知識與成品，依需求讀取 GitHub 專案。Python 工具負責分流、核對來源和整理證據，沒有發文、回覆或讀取客戶帳號的功能。

```mermaid
flowchart TD
 A["VAD 判斷任務與風險"] --> B["VAC-01 盤點成品與權限"]
 B --> C["VAC-02 智能管理"]
 B --> D["VAC-03 智慧客服"]
 C --> E["FB、IG、Threads 分版送審"]
 D --> F["核准 FAQ、AI 草稿或真人"]
 E --> G["核准後由既有平台工具執行"]
 F --> G
 G --> H["逐項讀回、備份與驗收"]
 H --> I["去識別問題回饋選題與 FAQ"]
```

| [VAC-01 啟動](docs/VAC-01.md) | [VAC-02 智能管理](docs/VAC-02.md) | [VAC-03 智慧客服](docs/VAC-03.md) |
|---|---|---|
| 任務、權限、成本 | 一案三版，逐平台驗收 | 四個管道，逐管道驗證 |

## Agent 快速開始

讀取 [SKILL.md](SKILL.md) 與 [七項技能對照](docs/VSC.md)。以 Python 3.10 以上在專案根目錄執行，僅需標準函式庫。

```sh
python hub.py examples/content.json
python hub.py examples/service.json
python -m unittest -v
```

加上 `--fetch` 會連線 GitHub 下載本次所需的文字入口，按 [固定版本清單](sources.json) 核對後快取。無法連線可改由 GitHub 連接器讀取同一版本。文件供 Agent 閱讀，不自動執行外部程式。

範例已有圖文網誌、圖片與動畫影片，僅需準備社群文案及審查。示範回執為虛構，FB 欄位一致，IG 待補證，Threads 版本不符。客服範例為 LINE 客訴，直接轉真人。

## 實作界線

既有網誌及動畫以內部成品 ID 交接，陳董語音沿用私有 Fish Voice 技能。沒有登錄網誌或語音的公開程式入口。LINE 與影片倉庫是設計文件。生產環境須另接已授權的實作，核准、實際讀回、權限驗證均由外部執行環境負責。示範不能視為上線驗收。

[驗收與交接](docs/verify.md) · [版本](CHANGELOG.md) · [參與方式](CONTRIBUTING.md) · [權利聲明](LICENSE)

AI Coach 益力康陳董 × CGM Coach 血糖教練 | 2026 AI to Agent | 2027 AI to AGI Agent
