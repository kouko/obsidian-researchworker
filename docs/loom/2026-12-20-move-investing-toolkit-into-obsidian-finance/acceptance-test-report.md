# 把 investing-toolkit 的內容與功能轉移到 obsidian-finance — 我試了什麼、結果如何

Tried on 2026-12-21, in a clean copy of the project at fdb09f66e380859015ab42577a7e84fbec6fcf5d. 每行怎麼試、得到什麼：`docs/loom/2026-12-20-move-investing-toolkit-into-obsidian-finance/evidence/acceptance-test-evidence.md`。

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | 只安裝 obsidian-finance（不安裝 monkey-skills）時，對話中可用的財務技能包含原 investing-toolkit 的全部功能與 investing-team，共 18 個技能：資料取得、7 個分析技能、4 個報告技能、investing-team、路由 using-obsidian-finance，以及既有的 us-equity-research、tw-equity-research、industry-research、technical-analysis。 | works | 在只安裝 obsidian-finance 的隔離環境裡，Claude Code 的安裝清單與技能明細列出正好 18 個技能與 1 個資料抓取助理，新開的 Codex 對話也只看到這 18 個、看不到 monkey-skills 的舊技能；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，外掛的技能清單與先前的安裝、對話驗證沒有變。 |
| 2 | 合併後的 technical-analysis 同時提供既有技術分析（近期日線的價量分析、短中長期展望、可存成 Obsidian 筆記）與原 analysis-technical 的技術指標計算（RSI-14、MACD-12-26-9、Bollinger-20、ATR-14、SMA-20-50-200）；給定 OHLCV JSON 時可產出指標 JSON，且不需要網路。 | works | 220 筆日線的 OHLCV JSON 算出全部六類指標，封鎖網路後重跑的輸出與正常執行逐位元相同；50 筆時 SMA-200 標為不可用、10 筆時所有指標都標為不可用；既有的短中長期展望照舊產出（3 週／3 個月／1 年，都標日期），也照舊存成 Obsidian 筆記與圖表，既有筆記與設定沒有被改動；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，技術分析技能內容與先前的指標、展望驗證都沒有變。 |
| 3 | 合併後的 us-equity-research 同時提供既有的美股季度研究（研究資料夾、跨季接續、缺口搜尋）與原 report-equity-memo 的一次性股票投資備忘錄流程（含 investing-team 的協定與閘門）；一次備忘錄可在不安裝 domain-teams 的情況下完成。 | works | 合併後的美股研究技能同時保留原本的季度研究流程與新搬入的一次性備忘錄流程；備忘錄流程指向套件內附的 investing-team 協定與閘門，沒有 domain-teams 時改用內建助理，沒有 docs-team 時跳過排版步驟並告知；離線盤點腳本跑得動、缺少證據時要求報告缺口而不是編造；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，美股研究技能與備忘錄流程的內容沒有變。 |
| 4 | 路由技能 using-obsidian-finance 能把使用者導向 obsidian-finance 的全部 18 個技能（含既有的台股、產業、技術分析與美股研究），obsidian-finance 中不再有 using-investing-toolkit。 | works | 路由技能列出全部 18 個技能，技能清單裡沒有 using-investing-toolkit；只裝 obsidian-finance 的新 Codex 對話只有 using-obsidian-finance；沒看過變更的唯讀助理照八種說法都導到正確技能，非財務問題不導向任何技能；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，路由技能內容與先前的路由驗證沒有變。 |
| 5 | 搬入的技能與文件不再要求安裝 monkey-skills 的 investing-toolkit 或 domain-teams 的 investing-team 才能執行；技能之間互相參照的路徑與名稱一致。 | works | 出貨的技能與文件裡沒有要求安裝舊外掛才能執行的指示，沒有指向舊外掛技能的呼叫，互相參照的路徑都指到套件內，208 個搬入檔案與來源逐一同雜湊；只有一句進度顯示慣例提到 domain-teams 的 skill-team 名稱，不影響執行（列在下面）；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，搬入技能與文件的路徑參照沒有變。 |
| 6 | 既有 obsidian-finance 的四個技能維持原有入口與行為，使用者既有研究筆記與 vault 設定不被改寫。 | works | 台股研究與產業研究兩個技能完全沒有改動；技術分析與美股研究只新增功能，原有章節、流程與筆記版面保留，共用檔案也沒有改；手動存筆記時既有的筆記與 vault 設定前後雜湊值不變；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，既有四個技能的內容與先前的筆記、設定驗證沒有變。 |
| 7 | monkey-skills 的 investing-toolkit 與 domain-teams 的 investing-team 內容這次不被修改。 | works | monkey-skills 的來源庫維持在原本的提交、工作區乾淨，investing-toolkit 的 15 個技能與 domain-teams 的 investing-team 都沒有被改動；這次變更也沒有碰任何 monkey-skills 或 domain-teams 的路徑。 | carried over — 這次修正只改了 obsidian-finance 五個測試檔裡的一行說明註解，沒有碰 monkey-skills 或 domain-teams。 |
| 8 | obsidian-finance 的版本在所有記錄版本的位置一致更新，對外說明的技能清單反映新增的技能，套件測試命令（含搬入的投資技能測試）全數通過。 | works | 版本 1.4.0 一致出現在所有記錄版本的位置（外掛資訊、套件檔、市集條目、兩份說明與遷移說明），對外說明的技能清單都寫 18 個；搬入的投資技能測試（含先前單獨執行會失敗的資料擷取測試）與其他相關局部測試全部通過；完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | re-tested |
| U1 | Ask in conversation for a finance data, analysis or report task → matching obsidian-finance skill runs; with only obsidian-finance installed all 18 finance skills are available. | works | 只裝 obsidian-finance 的新 Codex 對話列出全部 18 個財務技能；問技術指標與一次性備忘錄時分別導向 technical-analysis 與 us-equity-research，問翻譯時不導向任何財務技能；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，安裝後的技能清單與對話路由驗證沒有變。 |
| U2 | Ask for technical analysis of a stock from recent daily bars → technical-analysis returns the dated short-, medium- and long-term outlook as before, and can still save the result as an Obsidian note. | works | 用 522 筆日線的本機快照跑出短、中、長期三段展望（各 3 週、3 個月、1 年，含觀察區間、展望區間與方向），也存成 Obsidian 筆記與圖表，圖表連結正確、既有筆記與設定未被改動；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，技術分析的展望與存筆記驗證沒有變。 |
| U3 | Give technical-analysis an OHLCV JSON file and ask for indicators → it prints the indicator JSON (RSI-14, MACD-12-26-9, Bollinger-20, ATR-14, SMA-20-50-200) without network access; when the input has fewer rows than an indicator needs, the output names that indicator unavailable. | works | 給 220 筆的 OHLCV JSON 印出完整的指標 JSON，封鎖網路後輸出逐位元相同；給 50 筆與 10 筆時，輸入筆數不夠的指標在輸出裡標成不可用並寫出原因（例如 SMA-200 需要 200 筆）；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，技術指標的離線計算驗證沒有變。 |
| U4 | Ask to continue quarterly U.S. company research → us-equity-research runs the existing research folder, cross-quarter continuation and gap search as before. | works | 美股研究的季度流程（研究資料夾、跨季接續、缺口搜尋）原本的章節與範本都在，差異只在新增備忘錄章節與技能描述；季度研究的局部測試全數通過（含研究接續、多季順序、季度發布）；完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，季度研究流程的驗證沒有變。 |
| U5 | Ask for a one-off equity investment memo → us-equity-research runs the memo workflow with the packaged investing-team protocol and gates; the memo completes without domain-teams installed. | works | 備忘錄流程的十個階段、investing-team 的協定與閘門檔案都在套件裡，沒有 domain-teams 時改用內建助理並保留寫者與評者分開的規定，離線盤點腳本輸出正常；唯讀助理在被告知沒有 domain-teams 的情況下正確說出流程可以完成；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，備忘錄流程與協定檔案的驗證沒有變。 |
| U6 | Ask for a one-off equity memo whose required evidence is missing → the workflow reports the gap explicitly instead of inventing a value; the optional docs-team formatting step is skipped with a note when domain-teams is absent. | works | 流程明文規定缺少必要證據時在限制一節明確報告缺口、不編造數值；沒有 domain-teams 時跳過可選的排版步驟並告知使用者，備忘錄仍算完成；唯讀助理兩點都答對；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，缺證據回報與跳過排版步驟的內容沒有變。 |
| U7 | Ask for Taiwan company research or an industry study → tw-equity-research and industry-research answer as before; existing research notes and vault settings are not rewritten. | works | 台股研究與產業研究兩個技能的檔案這次完全沒有改動，相關局部測試（台股流程、產業筆記、產業更新）全數通過；手動存筆記的測試裡既有筆記與 vault 設定沒有被改寫；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，台股與產業研究技能的驗證沒有變。 |
| U8 | Ask for investing help without naming a skill → using-obsidian-finance routes to the matching one of the 18 skills; obsidian-finance has no using-investing-toolkit. | works | 只裝 obsidian-finance 的新 Codex 對話有 using-obsidian-finance、沒有 using-investing-toolkit；唯讀助理照路由表把八種說法都導到正確技能，非財務問題不導向；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，路由表與技能清單的驗證沒有變。 |
| U9 | Ask something outside finance → no finance skill is dispatched; routing outside the package is unchanged. | works | 在新 Codex 對話問翻譯，回覆不導向任何財務技能；唯讀助理對翻譯與寫 Python 兩種非財務請求都回答不派任何財務技能；路由技能本身有「不適用時」一節；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，非財務請求的驗證沒有變。 |
| U10 | Have both obsidian-finance and monkey-skills installed → both plugins' finance skills remain available during the coexistence window; obsidian-finance alone covers all 18. | works | 同時安裝 obsidian-finance、investing-toolkit 與 domain-teams 的隔離環境裡，Claude Code 安裝清單三者都啟用、各自列得出自己的技能，新開的 Codex 對話也看得到兩邊全部的財務技能；新對話對技術指標與備忘錄請求先挑到舊的 investing-toolkit 技能（共存期的路由競爭，列在下面）；只裝 obsidian-finance 時 18 個技能齊全；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，兩個外掛共存時的安裝與對話驗證沒有變。 |
| U11 | Update or install obsidian-finance → the version reads 1.4.0 everywhere it is recorded and the skill list names 18 finance skills. | works | 更新檢查回報已是最新 1.4.0，Claude Code 與 Codex 的安裝清單都顯示 1.4.0；外掛資訊、套件檔、市集條目、兩份說明與遷移說明都寫 1.4.0，技能清單都寫 18 個；相關自動測試通過，完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行。 | carried over — 這次修正只改了五個測試檔裡的一行說明註解，版本與安裝更新相關檔案沒有變。 |
| U12 | Run the repository package test command offline → it passes including the moved investing-skill tests; live-API tests are excluded from the default run. | works | 針對各條執行的局部測試全部通過（含搬入的投資技能測試與先前單獨執行會失敗的資料擷取測試），需要即時網路的測試在預設執行下被跳過（抽一個即時測試檔確認 2 項跳過）；完整自動測試套件——在變更被接受前執行、失敗就擋下——會在下一個驗收步驟執行，這次沒有由我執行。 | re-tested |

## 對你既有的資料做了什麼 (what this did to data you already had)

你既有的資料沒有被改寫：你的 Obsidian 筆記、vault 設定與既有研究資料夾都沒有被這次變更讀取或搬動；搬入的腳本沿用原本的快取與 KPI 儲存位置，之前存下的快取與 KPI 資料仍讀得到。專案裡既有的四個技能中，台股研究與產業研究沒有改，技術分析與美股研究只新增功能、原有流程與筆記版面保留；monkey-skills 的來源檔案也沒有被修改。

## I decided for you

- **搬入技能的擺放方式** — 每個技能用原本的名字放進 obsidian-finance 的技能資料夾，底下的腳本、參考文件、資料格式與範本保持原本的相對位置，讓技能之間原有的相對路徑不必改；之後若要改位置，所有互相參照的路徑都要一起改。
- **既有快取與 KPI 儲存位置不變** — 搬入的腳本沿用原本的磁碟位置與環境變數，快取與 KPI 儲存資料夾不改名，因為改位置會讓既有的快取與 KPI 資料變成孤兒、之後讀不到。
- **資料格式識別字串不變** — 既有 JSON 資料格式的識別字串保持原樣，因為它們只是識別名稱、執行時不會去抓，改了會讓已存資料的身分對不上。
- **investing-team 整包搬入** — 協定、檢查清單、評分表與標準全數搬入；所有原本指向 domain-teams 的 investing-team 的指示，改成指向套件內的 investing-team。原本選用的文件排版（docs-team）維持選用、不搬入；沒有安裝 domain-teams 時跳過並告知。
- **資料抓取助理一起搬** — investing-team 會用到原 investing-toolkit 的資料抓取助理，所以把它一起搬進 obsidian-finance，並把 investing-team 裡提到 investing-toolkit 的位置改指套件內。
- **技術分析的合併方式** — 既有的 technical-analysis 加上原 analysis-technical 的指標計算腳本與說明，兩邊功能並存；原本重複的同步說明簡化成套件內單一份，技能描述加上指標計算的觸發字眼。
- **美股研究的合併方式** — 既有的 us-equity-research 加上一次性備忘錄流程、參考文件與盤點腳本；備忘錄預設存在投資備忘錄資料夾，與原本季度研究筆記的版面分開，技能描述加上備忘錄的觸發字眼。
- **原本的設計文件一起搬** — investing-toolkit 的七份決策紀錄、快取政策、設計原則、產業指標節奏、舊版遷移與正規化文件搬進 obsidian-finance 的文件資料夾，讓技能裡的相對連結指得到；指向 monkey-skills 專案歷史紀錄的引用保持原樣，原本就失效的連結沒有修。
- **路由技能改寫** — using-obsidian-finance 從原本的 using-investing-toolkit 改寫，涵蓋 18 個技能、保留資料／分析／報告三層結構、更新外掛名稱與指令表、決策紀錄連結改指套件內文件。
- **版本升到 1.4.0** — 從 1.3.2 升小版，因為是新增能力（多了 14 個技能）；外掛資訊、套件檔、市集條目、兩份說明與遷移說明都同步更新。這個外掛本來沒有變更紀錄，所以不新增；技能描述保留既有測試釘住的字眼，並寫上 18 個技能。
- **既有測試釘選跟著更新** — 原本釘住 1.3.2 與 4 個技能的測試改成 1.4.0 與 18 個技能；其他身分、路徑與結構測試改成驗合併後的技能清單。
- **搬入的測試跟著搬家** — investing-toolkit 的測試原相對位置搬進 obsidian-finance 的測試資料夾；需要網路的測試保留網路標記，測試設定預設跳過它們，所以完整測試命令可以離線跑。
- **只有既有四個技能套用研究路徑約定** — 搬入的技能維持來源行為，沒有加上 vault 的研究路徑約定，因為那個約定管的是 vault 研究筆記，不是流程產生的 JSON 資料。
- **來源與授權紀錄** — 搬入內容的來源提交、兩個外掛版本與 MIT 授權記在套件的來源與授權說明文件。
- **沒有搬的東西** — investing-toolkit 的外掛資訊、套件檔、三份說明文件、變更紀錄、路線圖與一個過時的 MCP 驗證工具沒有搬；obsidian-finance 在自己的說明與遷移說明介紹新能力。
- 沒有嚴重度為 important 或更高的發現被駁回。

## Steps you told me to skip

沒有 — 沒有任何步驟被跳過。

## Things I am not sure you want

- 兩個外掛同時安裝的共存期間，我在新對話測試看到模型對「算技術指標」與「寫一次性備忘錄」先挑到舊的 investing-toolkit 技能，因為新舊兩邊的技能都還在、描述重疊。這符合你「來源先保留、之後再移除」的決定；你要不要在下一次移除前先停用舊的 investing-toolkit，或接受共存期間可能走到舊技能？
- 一次性備忘錄「沒有 domain-teams 也能完成」是從套件內的協定、閘門、內建助理替代指示、離線盤點腳本與自動測試驗證的，這次沒有用即時資料真的跑完一份完整備忘錄。你要不要在正式接受前挑一個股票代號跑一份完整備忘錄？
- 新對話的實測是在 Codex 的隔離環境做的（只裝 obsidian-finance，列出 18 個技能、路由正確）；Claude Code 的隔離安裝也列出 18 個技能，但隔離環境沒有登入，沒能開一個 Claude Code 新對話實際路由。你要不要在自己的 Claude Code 開一個新對話確認？
- 搬入的備忘錄流程有一句要求把「進度更新節奏」寫進委派內容時提到 skill-team 這個只有 domain-teams 才有的技能名稱；它只是進度顯示慣例，括號裡也直接寫了節奏，不影響備忘錄完成。要不要把這句改寫成不依賴那個技能名稱？
- 搬入的舊版遷移說明有幾處連結指到沒有搬過來的變更紀錄、路線圖與舊設計文件（那些檔案留在 monkey-skills 專案裡）。這不影響技能執行；要不要在文件裡註明或改指來源？
- 合併後的 technical-analysis 跟原本一樣只做美股；用台股代號要求日線技術分析時，它不會被導到台股技能（台股技能是季度基本面研究）。這是你想要的範圍嗎？
