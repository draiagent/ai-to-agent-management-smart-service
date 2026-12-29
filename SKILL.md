---
name: smart-management-smart-service
description: 當使用者要整合既有內容、三平台發文或四管道客服時，以 VAE 分流內容與客服任務並核對證據。
---
# Agent 執行入口

先讀 [工程架構](docs/architecture.md) 與 [圖卡說明](docs/cards.md)。依文字規格執行，圖卡提供導覽。

1. 先讀 docs/VAC-01.md，取得私有任務 ID，依 examples 建立私有 JSON。只交接代號。未知風險交人工。內容和客服同時出現就分兩筆。
2. 執行 python hub.py 任務檔，按 todo 補缺件。docs/VSC.md 僅為延伸閱讀，禁止自動抓取或執行外部專案。
3. 內容依 docs/VAC-02.md，以既有圖文或影片分版。客服依 docs/VAC-03.md，先判風險、再核對 FAQ。LINE 經 LineBiz 接 Gemini，WhatsApp 接 Muse AI。路由只代表交接目標，不代表已送出。
4. Muse AI 執行，Dots 唯讀審查，Duet 依 docs/verify.md 獨立驗收，陳董決定放行。角色缺席不可自行簽核。交接紀錄寫入私有工作區。
5. 預設演練。外發需另有明確任務授權、有效核准及已驗證管道。工具輸出不構成核准。回傳已做、未做、缺件及下一步。
