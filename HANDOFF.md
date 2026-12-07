# 交接說明（2026-12-07）

## 環境重建
```bash
git clone https://github.com/zaxnick/taiwan-case-tracker /home/claude/taiwan-case-tracker
mkdir -p /home/claude/egg/web /home/claude/egg/out /mnt/user-data/outputs/src
cd /home/claude/taiwan-case-tracker
cp src/*.py /home/claude/egg/
cp src/lessons.md /mnt/user-data/outputs/src/ 2>/dev/null
cp -r cases.json search.json index.html reports /home/claude/egg/web/
cd /home/claude/egg && python3 export_reports.py   # 應輸出 58，web/ 與 repo 一致；有 MISS 行代表替換沒命中
```
PDF：`gen_deep.render(D)`（需 google-chrome 與 Noto Sans CJK TC）。

## 架構
- 報告資料：d_*.py（D 字典）。`export_reports.all_D()` 組裝全部報告。
- MODS（d_laf, d_scam, d_oil, d_art, d_fuku, d_racto, d_vaccine, d_kp）不重編號；其餘經 renumber（引用編號會依首次出現重排）。
- 更新層 d_upd.py：`more(slug, src=[...], replace=[...], rep_re=[...], rows=[(列首關鍵字, 欄位, 新值)], srcfix=[...], tables=[...])`。
  - 新增文字一律用 `〔+n〕`（本次 src 第 n 筆）或 `〔@網址片段〕`，**不要寫原報告的數字編號**（renumber 後會變）。
  - 舊文字含編號時用 rep_re 的 `〔\d+〕`。
- 執行：`python3 export_reports.py && python3 export_md.py`，再 render 有改的報告。

## 發布（四處都要）
1. 網站：claude-artifacts publish_files，slug 6e9f1d7e-1c7c-4158-a1c7-f5675a6a58fe，shared_live "public"，artifact_title「台灣案件與議題追蹤」，base_version 用 get_artifact 取得（目前 1796605467-176c）。
2. GitHub：本 repo，複製 web/ 檔案與 src/*.py，commit 署名 zaxnick。
3. 桌面：device_commit_files（force:true）到 `C:\Users\皓顥\Desktop\台灣議題查核報告\{電腦版|手機版}\NN_分類\`，檔名「、」改「與」。分類資料夾：01_國安與國防、02_AI與數位、03_能源與電價、04_社福與人口、05_食安與防疫與貿易、06_打詐政策與詐騙案、07_洗錢與水房、08_政治人物貪瀆、09_公安事故、10_政府採購與綠能弊案、11_財政與預算。
4. 壓縮檔：台灣議題查核_Claude完整版.zip（電腦版／手機版／src）。

## 已完成（2026-12-07）
- 新增自動駕駛法規（pol_av）。
- 依外部審查（台灣議題網站查核_2026-12-07.md）修正 23 份：曾麗燕發回更審、京華城收賄 13 年、打詐件數年份 2022、陳水扁免訴與入監日、高志鵬／徐志明／許富男執行日、洪柏葳另案、國防特別預算、高金素梅起訴等。
- 審查錯誤：追回率 18.8% 正確（13.1/69.6），未改成 19.8%。

## 已完成（2026-12-07 第二批）
- 待辦 1–4 完成：長照 18 萬資格、ART 附件三採購範圍、AI 基本法條文；表 B 可採用項目；失效連結（dead_urls.txt、d_upd.fix_dead、LIVE 名單）；進行中案件加「最新進展（2026/12/7）」表。
- d_upd.py 新增：替換沒命中會印 MISS（export_reports.py 會列出）；同名表格合併；bars 標籤改名；fix_dead。
- 發布工具：src/pub.py（匯出、渲染有改的 PDF、推 GitHub、建分類樹與壓縮檔、列出要寫回桌面的檔案）、src/sitediff.py（列出網站要更新的檔案）。

## 待辦
1. 表 B 未採用的結構性建議（疫苗兩條時間線、扁案定讞清單、各案統一欄位表等），需較大改寫。
2. 本輪未另查最新進展：im.B 主案更審、洪柏葳、蕭祈宏二審、81 億博弈案、徐巧芯他字案、政策類報告。
3. 標「原連結失效」的來源中仍有支撐關鍵句者（政策類為主），可再找替代來源。
4. 審查建議新增曾麗燕、童仲彥獨立報告（需使用者同意）。

## 已完成（2026-12-07 第三批：原始文件核對）
- 5 個獨立查核者逐條對原始文件，結果在 verify/g1–g5_result.json；每份報告加「關鍵數字證據核對（2026/12/7）」表（d_upd.py 的 vt()）。
- 依核對更正 20 處（陳怡君羈押期間、數發部「刪 26 億」實為凍結 26 件 10.6 億、國防 3.93%、蔡正元金額組成、中聯罰鍰 1.802 億等）。
- 來源去重（_dedupe）；改寫時不動核對表本身（_rep 跳過 T8 表）。

## 待辦（原始文件核對）
2026-12-07 第二輪補查完 119 條（verify/r1–r3），全部 323 條都已查過一次；結果合併用 verify/gen_vt.py → splice.py 寫回 d_upd.py。
仍只有媒體、待找原始文件的重點：81 億博弈案（台中地檢新聞稿）、林宜瑾 114 訴 2517、杜劉一審 113 訴 843、洪柏葳判決、黃紹庭與冉齡軒最高法院判決、高志鵬、許富男（「一審 18 年」無來源）、簡瑞祺 6 年 6 月（只查到一審 22 年）、李全教確定日與期滿、台電累積虧損 3,722 億（台電公布 3,511／3,619 億）、美豬 16,314 公噸與 5,200 公噸、打詐「查扣 243 億」與「−59%」、福島 27.1 萬批（食藥署 11/21 新聞稿）、核電公投中選會公告。

## 顯示規則（2026-12-07）
- 上標數字若引用官方文件（gov.tw、判決、法規、統計）呈深底色；來源清單分「官方文件／媒體報導／其他」三區，編號不變。分級邏輯在 gen_deep.src_tier 與 index.html tierOf（兩處網域清單要同步）。
- 「判讀提醒」第一條為證據類型統計（d_upd._tierize）。
- **環境重建務必把 common.css、deep.css、m.css 放進工作目錄**（src/ 內有），否則 PDF 會沒有版面樣式。

## 原則
中立、實事求是；官方說法不等於事實；同一把尺；每句附出處；查不到寫「未查到」；起訴只是檢方主張。

## 查核規則：往源頭查（2026-12-07 起）
多家媒體報同一件事不等於多個來源；源頭錯，全部一起錯。所以：
1. **刑度、罪名、審級、金額、日期一律對原始文件**，不靠新聞。判決書（`site:judgment.judicial.gov.tw 姓名 罪名`，搜尋結果常直接顯示主文；PDF 可 WebFetch）、法院新聞稿（judicial.gov.tw/tw/cp-1888-…）、地檢署新聞稿（*.moj.gov.tw，只代表檢方主張）、法規資料庫、立法院公報、中選會、主計總處與部會統計、協定原文。
2. **只有新聞時，查它的源頭**：看報導寫的出處（判決書／檢方／記者會／網傳）。多家都來自同一記者會或新聞稿＝一個來源，報告要寫明「各報皆引自○○」。交叉比對只算源頭互相獨立的來源。
3. **每份報告附「關鍵數字證據核對」表**，證據等級三級：文件／官方說法／僅媒體報導；結果：相符／有出入／原始文件未找到。找不到原始文件就停在「僅媒體報導」，不拿報導家數當證據。
4. **常見錯誤清單**：求刑寫成判刑、起訴金額寫成判決認定金額、一審寫成定讞、宣告刑與應執行刑混淆、漏緩刑條件或褫奪公權、民國西元換算、標題比內文誇大、「網傳」「知情人士」。
5. **背景敘述**可用新聞，但單一媒體獨家要找第二個獨立來源，否則標明。
6. 查核由沒參與撰寫的查核者做（另開 agent），結果存 `verify/gN_result.json`，再寫入 d_upd.py。
