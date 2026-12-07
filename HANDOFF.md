# 交接說明（2026-12-07）

## 環境重建
```bash
git clone https://github.com/zaxnick/taiwan-case-tracker /home/claude/taiwan-case-tracker
mkdir -p /home/claude/egg/web /home/claude/egg/out /mnt/user-data/outputs/src
cd /home/claude/taiwan-case-tracker
cp src/*.py /home/claude/egg/
cp src/lessons.md /mnt/user-data/outputs/src/ 2>/dev/null
cp -r cases.json search.json index.html reports /home/claude/egg/web/
cd /home/claude/egg && python3 export_reports.py   # 應輸出 58，web/ 與 repo 一致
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

## 待辦（精簡版）
1. 審查剩餘小項：長照 18 萬適用資格（pol_social）、ART 848 億美元採購範圍（art，附件三）、AI 基本法條文出處（pol_ai_law）。
2. 審查表 B 47 項改寫建議（日期、數字出處、審級分開寫）。
3. 失效連結：只替換支撐刑度、日期、金額的關鍵來源；其餘標註「原連結失效」。
4. 進行中案件更新到最新：疫苗、萊豬、福島、AI 變聲、柬埔寨、ACE、宋麗華、蔡政宜等；已定讞無新進展的跳過。
5. 審查建議新增曾麗燕、童仲彥獨立報告（需使用者同意）。

## 原則
中立、實事求是；官方說法不等於事實；同一把尺；每句附出處；查不到寫「未查到」；起訴只是檢方主張。
