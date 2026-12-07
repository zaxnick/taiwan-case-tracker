# 外部審查說明（給 GPT 或其他 AI 審查者）

網站：https://zaxnick.github.io/taiwan-case-tracker/
每份報告的原始資料是一個 JSON 檔（下面清單的第二個網址），內容與網頁版相同。

## 本輪重點（2026/12/7 起）
- **往源頭查**：多家媒體同時報導不代表是真的。數字、日期、刑度、金額、引語一律追到原始文件（判決書、起訴書或檢方新聞稿、政府公告與預算書、立法院公報、監察院報告）。只有媒體可查的，標「僅媒體」。
- **引號內的話**要找到說話者的原文（逐字稿、公報、影片、本人貼文）；找不到原文就建議改成轉述。
- **指控個人的句子**（涉及名譽）最優先，其次數字、因果推論。
- Claude 已做過一輪核對，紀錄在 verify/ 資料夾；其中 verify/sentences/pending.md 列出 175 句「出處只部分支撐」尚未修改，請優先複核這些句子，判斷 Claude 的修改建議對不對、有沒有更好的原始文件。
- 請不要只說「正確」，要說明你打開了哪個原始文件、文件裡哪一段支持。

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

## 報告清單（共 58 份）


### 國安與國防

1. 國防預算與國防特別條例｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_defense.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_defense
2. 國安五法與兩岸條例修法｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_nsl.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_nsl

### AI與數位

3. AI 新十大建設與算力｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_ai10.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_ai10
4. 人工智慧基本法｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_ai_law.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_ai_law
5. 自動駕駛法規｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_av.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_av
6. 數發部預算與數位憑證皮夾｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_moda.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_moda

### 能源與電價

7. 能源轉型與核電｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_nuclear.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_nuclear
8. 電價與台電財務｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_power.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_power

### 社福與人口

9. 長照 3.0、少子化與健保｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_social.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_social

### 食安與防疫與貿易

10. 台美對等貿易協定_美牛與馬鈴薯｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/art.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-art
11. 超思進口雞蛋案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/egg.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-egg
12. 福島食品開放｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fuku.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fuku
13. 中聯油品案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/oil.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-oil
14. 萊牛萊豬開放｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/racto.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-racto
15. 新冠疫苗採購｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/vaccine.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-vaccine

### 打詐政策與詐騙案

16. ACE 王牌交易所案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/ace.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-ace
17. AI 變聲愛情詐騙案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/ai_voice.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-ai_voice
18. 柬埔寨擄人勒贖案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/cambodia.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-cambodia
19. 陳歐珀涉 im.B 案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/chen_imb.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-chen_imb
20. 洪柏葳案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/hong_bw.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-hong_bw
21. im.B 吸金詐騙主案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/imb.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-imb
22. 詐騙與打詐政策｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/scam.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-scam
23. 二五電訊與蕭祈宏案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/xiao_qh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-xiao_qh

### 洗錢與水房

24. 劉向婕、杜秉澄水房案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/du_liu.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-du_liu
25. 81 億博弈洗錢案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/gamble81.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-gamble81
26. 徐巧芯他字案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/hsu_case.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-hsu_case
27. 宋麗華洗錢案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/song_lh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-song_lh
28. 蔡政宜水房洗錢案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/tsai_cy.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-tsai_cy

### 政治人物貪瀆

29. 陳水扁弊案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_chensb.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_chensb
30. 陳致中洗錢案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_chenzz.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_chenzz
31. 高志鵬國有地關說圖利案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_gaozp.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_gaozp
32. 許富男再生瀝青收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_hsufn.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_hsufn
33. 林哲凌口湖鄉長收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_linzl.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_linzl
34. 台南正副議長賄選案_邱莉莉等｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_qiull.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_qiull
35. 吳乃仁台糖售地案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_wunr.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_wunr
36. 徐志明大寮鄉長回扣案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/dpp_xuzm.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-dpp_xuzm
37. 陳怡君助理費與收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_cyj.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_cyj
38. 朱珍瑤助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_czy.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_czy
39. 黃紹庭助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_hst.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_hst
40. 高虹安助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_kha.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_kha
41. 林岱樺助理費與政治獻金案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_ldh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_ldh
42. 林宜瑾助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_lyj.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_lyj
43. 冉齡軒助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_rlx.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_rlx
44. 蔡淑惠助理費案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/fee_tsh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-fee_tsh
45. 何智輝銅鑼基地案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/kmt_hezh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-kmt_hezh
46. 李朝卿南投災修工程回扣案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/kmt_licq.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-kmt_licq
47. 林益世中鋼爐渣案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/kmt_linys.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-kmt_linys
48. 李全教台南議長賄選案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/kmt_liqj.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-kmt_liqj
49. 蔡正元三中案業務侵占｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/kmt_tsaizy.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-kmt_tsaizy
50. 顏寬恒助理費與豪宅案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/kmt_yankh.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-kmt_yankh
51. 柯文哲京華城案_政治獻金何時算賄款｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/kpcompare.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-kpcompare
52. 拉法葉艦軍購案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/laf.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-laf

### 公安事故

53. 普悠瑪列車翻覆案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/puyuma.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-puyuma
54. 太魯閣號出軌案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/taroko.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-taroko

### 政府採購與綠能弊案

55. 陳凱凌台南光電案與七股收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/tn_chenkl.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-tn_chenkl
56. 郭信良台南將軍光電收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/tn_kuoxl.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-tn_kuoxl
57. 台電核一核二採購收賄案｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/tp_nuke.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-tp_nuke

### 財政與預算

58. 2027 總預算、普發現金與預算審查｜https://raw.githubusercontent.com/zaxnick/taiwan-case-tracker/main/reports/pol_budget.json｜網頁版 https://zaxnick.github.io/taiwan-case-tracker/#report-pol_budget
