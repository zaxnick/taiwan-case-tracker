# 外部審查說明（給 GPT 或其他 AI 審查者）

網站：https://zaxnick.github.io/taiwan-case-tracker/
每份報告的原始資料是一個 JSON 檔（下面清單的第二個網址），內容與網頁版相同。

## 審查規則
1. 依清單順序審查使用者指定的範圍（可以是全部）。若之前已審過部分報告，先整理已完成的部分，再以本清單的最新 JSON 為準審其餘報告。
2. 每份報告的 `sources` 是來源清單，內文的〔數字〕對應第幾個來源。**每個被引用的連結都要實際打開**；打不開的寫「無法開啟」，不可假設內容。
3. 逐句核對：數字、日期、刑度、罪名、審級、是否定讞、入監或出獄、黨籍（事件當時）。
4. 官方說法不等於事實；在野、媒體說法也一樣要查。各黨人物用同一把尺。
5. 不推測動機，不評論政治立場。只指出「資料哪裡錯、哪裡缺、哪裡過時」。
6. 若找到比報告更新的資訊（例如已判決、已出獄），附上原始連結與日期。
7. 不確定的寫「待確認」，不要寫成錯誤。

## 除了查錯，也要找「可以更好」的地方
8. 遺漏：有沒有重要事實、關鍵判決、後續進度、反方說法沒寫到。
9. 中立：用字是否帶立場（形容詞、標題、排序、只引一方）；同類案件各黨是否用同樣欄位與篇幅；有沒有該收但沒收的他黨同類案件。
10. 精準：數字的口徑、分母、時間範圍是否寫清楚；「約」「逾」等用法是否正確；能否換成更原始的來源（判決書、起訴書、政府公告、立法院資料）。
11. 真實：是否把起訴、指控或官方說法寫成既定事實；是否把推估值寫成實際值。
12. 可讀：哪裡寫得讓一般讀者看不懂或容易誤解。

建議另列一張表：
| 報告名稱 | 位置（哪一段或哪一句） | 建議類型（遺漏／中立／精準／真實／可讀／應新增案件） | 具體建議（要改成什麼或要補什麼） | 依據連結 |

## 輸出格式（每一筆問題一列，用表格）
| 報告編號與名稱 | 原文（逐字貼上該句） | 問題類型（錯誤／過時／缺來源／來源不支持／口徑不清／錯字） | 正確內容 | 證據連結與日期 | 把握程度（高／中／低） |

最後附：本輪已打開的連結數／總連結數、無法開啟的連結清單。
沒有問題的報告也要寫「已逐條核對，未發現問題」。

## 報告清單（共 46 份）

### 國安與國防

1. 國防預算與國防特別條例｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_defense.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_defense
2. 國安五法與兩岸條例修法｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_nsl.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_nsl

### AI 與數位

3. 人工智慧基本法｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_ai_law.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_ai_law
4. AI 新十大建設與算力｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_ai10.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_ai10
5. 數發部預算與數位憑證皮夾｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_moda.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_moda

### 能源與電價

6. 能源轉型與核電｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_nuclear.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_nuclear
7. 電價與台電財務｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_power.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_power

### 社福與人口

8. 長照 3.0、少子化與健保｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_social.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_social

### 食安、防疫與貿易

9. 福島食品開放｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fuku.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fuku
10. 萊牛萊豬開放｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/racto.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-racto
11. 台美對等貿易協定 美牛與馬鈴薯｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/art.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-art
12. 新冠疫苗採購｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/vaccine.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-vaccine
13. 中聯油品案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/oil.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-oil
14. 超思進口雞蛋案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/egg.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-egg

### 打詐政策與詐騙案

15. 詐騙與打詐政策｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/scam.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-scam
16. im.B 吸金詐騙主案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/imb.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-imb
17. 陳歐珀涉 im.B 案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/chen_imb.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-chen_imb
18. ACE 王牌交易所案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/ace.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-ace
19. AI 變聲愛情詐騙案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/ai_voice.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-ai_voice
20. 柬埔寨擄人勒贖案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/cambodia.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-cambodia
21. 二五電訊與蕭祈宏案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/xiao_qh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-xiao_qh
22. 洪柏葳案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/hong_bw.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-hong_bw

### 洗錢與水房

23. 劉向婕、杜秉澄水房案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/du_liu.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-du_liu
24. 徐巧芯他字案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/hsu_case.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-hsu_case
25. 蔡政宜水房洗錢案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/tsai_cy.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-tsai_cy
26. 宋麗華洗錢案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/song_lh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-song_lh
27. 81 億博弈洗錢案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/gamble81.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-gamble81

### 政治人物貪瀆與選舉（助理費、收賄、獻金、賄選）

28. 柯文哲京華城案 政治獻金何時算賄款｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/kpcompare.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-kpcompare
29. 林岱樺助理費與政治獻金案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_ldh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_ldh
30. 林宜瑾助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_lyj.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_lyj
31. 陳怡君助理費與收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_cyj.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_cyj
32. 高虹安助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_kha.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_kha
33. 黃紹庭助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_hst.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_hst
34. 冉齡軒助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_rlx.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_rlx
35. 朱珍瑤助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_czy.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_czy
36. 蔡淑惠助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_tsh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_tsh
37. 陳水扁弊案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_chensb.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_chensb
38. 徐志明大寮鄉長回扣案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_xuzm.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_xuzm
39. 高志鵬國有地關說圖利案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_gaozp.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_gaozp
40. 許富男再生瀝青收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_hsufn.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_hsufn
41. 吳乃仁台糖售地案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_wunr.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_wunr
42. 陳致中洗錢案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_chenzz.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_chenzz
43. 林哲凌口湖鄉長收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_linzl.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_linzl
44. 台南正副議長賄選案 邱莉莉等｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_qiull.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_qiull

### 公安事故

45. 普悠瑪列車翻覆案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/puyuma.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-puyuma
46. 太魯閣號出軌案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/taroko.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-taroko
