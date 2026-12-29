# 智能管理與智慧客服｜VAE v0.3.0

益力康生技永續智能研究院

**智能管理管內容，智慧客服管客戶。** 先跑一個粉專。Agent 共用核准知識與成品，只補缺少的內容。Python 工具負責任務分流、交接與證據核對，沒有發文、回覆或讀取客戶帳號的功能。

[工程架構](docs/architecture.md) · [五張圖卡說明](docs/cards.md) · [Agent 操作入口](SKILL.md)

<p align="center">
  <a href="cards/01-VAE.png"><img src="cards/01-VAE.png" width="500" alt="VAE 自動化智能知識系統"></a>
</p>

<table><tr><th width="25%">VAD<br>任務拆解</th><th width="25%">VAC-01<br>專案啟動</th><th width="25%">VAC-02<br>智能管理</th><th width="25%">VAC-03<br>智慧客服</th></tr><tr><td><a href="cards/02-VAD.png"><img src="cards/02-VAD.png" width="100%" alt="任務拆解"></a></td><td><a href="cards/03-VAC-01.png"><img src="cards/03-VAC-01.png" width="100%" alt="專案啟動"></a></td><td><a href="cards/04-VAC-02.png"><img src="cards/04-VAC-02.png" width="100%" alt="智能管理"></a></td><td><a href="cards/05-VAC-03.png"><img src="cards/05-VAC-03.png" width="100%" alt="智慧客服"></a></td></tr></table>

點選圖卡查看原圖。先用 VAD 分流，再依 VAC-01 確認資源，最後選擇內容或客服流程。

## 工程架構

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
| 任務、權限、成本 | 一案三版，逐平台驗收 | LINE 與 WhatsApp 分流 |

## Agent 快速開始

讀取 [SKILL.md](SKILL.md) 與 [相關專案連結](docs/VSC.md)。以 Python 3.10 以上在專案根目錄執行，僅需標準函式庫。

```sh
python hub.py examples/content.json
python hub.py examples/service.json
python hub.py examples/line.json
python hub.py examples/whatsapp.json
python -m unittest -v
```

本版離線運作，已移除舊版的自動下載參數與來源清單。外部倉庫僅保留連結，不必安裝或複製。省額度靠成品重用、FAQ 優先與缺件補做。

## 智慧客服交接

| 管道 | 一般問題未命中 FAQ | 執行邊界 |
|---|---|---|
| LINE | LineBiz → Gemini | 交既有環境擬稿 |
| WhatsApp | Muse AI | 交既有環境擬稿 |
| Messenger、IG 私訊 | 轉真人 | 待各自驗證 |

高風險或未知意圖一律先轉真人。表列為既有接入方式，本庫不含平台憑證或實際發送功能。

## 相關專案

[長影片轉社群文章](https://github.com/draiagent/ai-to-agent-yt-social) · [簡報轉動畫影片](https://github.com/draiagent/ai-to-agent-slide-to-video) · [獨立驗收](https://github.com/draiagent/ai-to-agent-output-review) · [LINE 官方帳號](https://github.com/draiagent/ai-to-agent-linebiz) · [品牌視覺](https://github.com/draiagent/ai-to-agent-visual-style-agent)

## 實作成果

圖文社群 · [Facebook](https://www.facebook.com/dr.aiagent?locale=zh_TW) · [Instagram](https://www.instagram.com/dr.aiagent/) · [Threads](https://www.threads.com/@dr.aiagent)

動畫影片 · [案例一](https://www.youtube.com/watch?v=8eGDAllw6UE) · [案例二](https://www.youtube.com/watch?v=cOFRGfUjOW0&t=13s)

範例已有圖文網誌、圖片與動畫影片，僅需準備社群文案及審查。示範回執為虛構，FB 欄位一致，IG 待補證，Threads 版本不符。客服範例為 LINE 客訴，直接轉真人。

## 實作界線

以私有成品 ID 交接。外部環境負責權限與真人核准，發布後逐平台核對實際版本、網址及備份。範例只示範流程。

[驗收與交接](docs/verify.md) · [版本](CHANGELOG.md) · [參與方式](CONTRIBUTING.md) · [權利聲明](LICENSE)

AI Coach 益力康陳董 × CGM Coach 血糖教練 | 2026 AI to Agent | 2027 AI to AGI Agent
