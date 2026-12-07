# 2026/12 全面查核更新層：〔+n〕= 本檔該報告 src 第 n 筆；〔@字串〕= 原報告來源網址含該字串
import re
from d_deep import _resolve

U = {}
MISS = []
def _txt(D):
    import json
    return json.dumps({k: v for k, v in D.items() if k != 'sources'}, ensure_ascii=False)
def _chk(D, old, kind):
    import json
    t = json.loads(json.dumps(_txt(D)))
    t = _txt(D).encode().decode('unicode_escape') if False else _txt(D)
    hit = old.search(t) if hasattr(old, 'search') else (old in t)
    if not hit: MISS.append((D['slug'], kind, old.pattern if hasattr(old, 'pattern') else old))
H_UP = ["日期", "最新進展", "對報告的影響"]

def apply(D):
    x = U.get(D.get('slug'))
    if not x or D.get('_upd'):
        return D
    base = len(D['sources'])
    D['sources'] = list(D['sources']) + x.get('src', [])
    srcs = D['sources']
    rs = lambda t: _resolve(t, srcs, base)
    deep = lambda v: rs(v) if isinstance(v, str) else [deep(i) for i in v] if isinstance(v, (list, tuple)) else v
    for k, v in x.get('set', {}).items():
        D[k] = deep(v)
    for k, v in x.get('add', {}).items():
        D[k] = list(D.get(k) or []) + deep(v)
    for t, l, h, rows in x.get('tables', []):
        D['numbers'] = list(D['numbers']) + [dict(title=t, lead=l, cols=[[dict(type="table", title=t, head=h, rows=deep(rows))]])]
    for old, new in x.get('replace', []):
        _chk(D, old, 'replace')
        D = _rep(D, old, deep(new))
    for pat, new in x.get('rep_re', []):
        _chk(D, re.compile(pat), 'rep_re')
        D = _rep(D, re.compile(pat), deep(new))
    for key, col, new in x.get('rows', []):
        _chk(D, key, 'rows')
        D = _rows(D, key, col, deep(new))
    for o, n in x.get('srcfix', []):
        if not any(o in t for t in D['sources']): MISS.append((D['slug'], 'srcfix', o))
        D['sources'] = [t.replace(o, n) for t in D['sources']]
    for o, n in x.get('bars', []):
        def _b(y):
            if isinstance(y, dict):
                if y.get('type') == 'bars':
                    y = dict(y); y['items'] = [((n,) + tuple(i[1:])) if i[0] == o else i for i in y['items']]
                return {k: _b(v) for k, v in y.items()}
            if isinstance(y, (list, tuple)): return type(y)(_b(i) for i in y)
            return y
        D = _b(D)
    D['_upd'] = True
    return D

def _rep(x, old, new):
    if isinstance(x, str): return old.sub(lambda m: new, x) if hasattr(old, 'sub') else x.replace(old, new)
    if isinstance(x, list): return [_rep(i, old, new) for i in x]
    if isinstance(x, tuple): return tuple(_rep(i, old, new) for i in x)
    if isinstance(x, dict): return {k: (_rep(v, old, new) if k not in ('sources', 'slug') else v) for k, v in x.items()}
    return x

def _rows(x, key, col, new):
    if isinstance(x, list) and x and isinstance(x[0], str) and key in x[0]:
        y = list(x); y[col] = new; return y
    if isinstance(x, (list, tuple)): return type(x)(_rows(i, key, col, new) for i in x)
    if isinstance(x, dict): return {k: (_rows(v, key, col, new) if k != 'sources' else v) for k, v in x.items()}
    return x

def more(slug, src=(), **kw):
    x = U.setdefault(slug, {})
    off = len(x.get('src', []))
    sh = lambda t: re.sub(r'〔([^〕]*)〕', lambda m: '〔' + ','.join(('+' + str(int(p[1:]) + off)) if p.startswith('+') else p for p in m.group(1).split(',')) + '〕', t) if isinstance(t, str) else t
    x['src'] = list(x.get('src', [])) + list(src)
    for k in ('replace', 'rep_re'):
        x.setdefault(k, []).extend((o, sh(n)) for o, n in kw.get(k, ()))
    x.setdefault('rows', []).extend((a, b, sh(c)) for a, b, c in kw.get('rows', ()))
    x.setdefault('srcfix', []).extend(kw.get('srcfix', ()))
    for t, l, h, rows in kw.get('tables', ()):
        rows = [[sh(c) for c in r] for r in rows]
        ex = [T for T in x.setdefault('tables', []) if T[0] == t]
        if ex: ex[0][3].extend(rows)
        else: x['tables'].append((t, l, h, rows))

# ---------- 中聯油品案：併入苦茶油與中央地方權責 ----------
U["oil"] = dict(src=[
 "食藥署：苦茶油檢出苯駢芘（永豐餘、威加、源春） https://www.fda.gov.tw/TC/newsContent.aspx?cid=4&id=t634569",
 "中央社：威加採購與中間人羈押禁見 https://www.cna.com.tw/news/asoc/202608050320.aspx",
 "中央社：北市罰威加 300 萬 https://cna.com.tw/news/aloc/202608070111.aspx",
 "中央社：北檢起訴威加採購與供應商 https://cna.com.tw/news/asoc/202610020056.aspx",
 "聯合報：民進黨議員指中市府 2 年未抽驗中聯油；盧秀燕稱依中央規定 https://udn.com/news/story/124948/9632046",
 "旺得富：民進黨秘書長徐國勇談權責；石崇良證實台中檢驗次數偏低 https://wantrich.chinatimes.com/news/20260723900405-420101",
 "新頭殼：台中國民黨團要求總統道歉、批下架標準反覆 https://newtalk.tw/news/view/2026-07-28/1049867",
 "NOWnews：盧秀燕批「20% 以下免下架」；民進黨反批 https://www.nownews.com/news/6854204",
 "公視：源春製油廠 8 批苦茶油超標、停業受理退貨 https://news.pts.org.tw/article/820458",
],
 tables=[
  ("苦茶油案（併案追蹤）", "與中聯案不同來源，同為苯駢芘超標。", ["對象", "事實", "司法或行政處分"], [
   ["源春製油廠（嘉義）", "8 批苦茶油超標，停業並受理退貨〔+9〕", "未查到起訴"],
   ["威加公司", "被控以中國苦茶籽混充台灣苦茶籽，委託源春代工〔+1,+4〕", "無法交代原料來源，北市罰 300 萬〔+3〕"],
   ["陳鐘秀惠、陳沅農", "威加採購、中間人〔+2〕", "曾羈押禁見；2026/10 依詐欺、標示不實起訴〔+2,+4〕"]]),
  ("說法查核：中央與地方誰該抽驗", "兩邊說法並排，再列可查證的部分。", ["說法", "誰說", "可查證的事實", "判斷"], [
   ["第一線抽驗是地方責任", "{dpp} 徐國勇〔+6〕", "衛福部長證實台中近四年對中聯查廠 1 次、檢驗次數低於台南高雄〔+6〕", "部分相符"],
   ["業者是第一責任人，政府抽驗是外部監督", "台中市府〔+5〕", "依三級品管，大廠須自主送驗〔+5〕；本案是下游南僑先驗出〔@twreporter〕", "部分相符"],
   ["中央蓋牌、延遲公布", "{kmt} 盧秀燕〔+8〕", "業者 6/30 通報、7/1 公布品項〔@t634379〕；下架範圍 9 天內改三次屬實〔@t634464〕", "部分相符（動機無法查證）"],
   ["2014 年民進黨說油品查驗是中央責任", "{kmt} 台中國民黨團〔+7〕", "當時說法原文本報告未查到", "無法查證"]])])

# ---------- 助理費制度變動：所有助理費案同步加註 ----------
_FEE_SRC = [
 "中央社：2026/1/30 立法院組織法三讀，助理工資列入立委補助費用，2028/2/1 施行 https://www.cna.com.tw/news/aipl/202601300341.aspx",
 "報導者：「助理費法制化」三讀，被質疑除罪化的爭議 https://www.twreporter.org/a/reclassify-public-legislative-aide-salaries-as-legislator-subsidies",
 "旺得富：三讀內容與藍綠攻防（每位助理平均加薪約 5,000 元） https://wantrich.chinatimes.com/news/20260131900114-420501",
]
_FEE_ROWS = [
 ["2026/1/30", "立法院三讀《立法院組織法》修正，助理工資改列「立法委員補助費用」，由立法院代立委給付，2028/2/1 起施行〔+1,+3〕", "只適用下一屆立委與立法院，不溯及地方議員；是否影響已起訴案件，沒有法院見解〔+1〕"],
 ["同日", "{dpp} 民進黨團稱是「以加薪之名行除罪化之實」；{kmt}{tpp} 藍白稱行政院也曾把助理費定義為補助費〔+3〕", "雙方各執一詞；報導者整理了制度爭議〔+2〕"],
]
for _s in ["fee_cyj", "fee_czy", "fee_hst", "fee_kha", "fee_ldh", "fee_lyj", "fee_rlx", "fee_tsh"]:
    U[_s] = dict(src=list(_FEE_SRC), tables=[("最新進展（2026/12 查核）", "助理費制度在 2026 年修法；以下是對本案的可能影響。", H_UP, _FEE_ROWS)])

U["kmt_yankh"] = dict(src=_FEE_SRC + [
 "自由時報：最高法院發回理由（林進福是否實際工作、證據能力） https://news.ltn.com.tw/news/politics/breakingnews/5500009",
 "今周刊：律師談顏寬恒能否參選（選罷法第 26 條） https://www.businesstoday.com.tw/article/category/183027/post/202605280030/",
 "中央社（LINE TODAY）：二審合計 8 年 4 月（貪污 7 年 10 月＋偽造文書 6 月） https://today.line.me/tw/v3/article/9m78V0m"],
 tables=[("最新進展（2026/12 查核）", "", H_UP, [
  ["2025/9/11", "二審合計 8 年 4 月：貪污 7 年 10 月、偽造文書 6 月（後者不得上訴已確定）〔+6〕", "報告原寫「二審 7 年 10 月」是貪污部分，已補合計〔+6〕"],
  ["2026/5/28", "最高法院發回理由：林進福是否實際做助理、證詞與照片 LINE 紀錄與二審認定不一致、檢察事務官訊問的證據能力〔+4〕", "更審審理中，2026/12 未查到判決"],
  ["參選資格", "依選罷法，貪污有罪確定或 10 年以上未確定才不能登記〔+5〕", "目前不受限〔+5〕"],
  _FEE_ROWS[0]])])

U["kpcompare"] = dict(src=[
 "中央社：二審 2026/9/8 首次開庭、一審刑度（柯 17 年、應曉薇 15 年 6 月、沈慶京 10 年） https://cna.com.tw/news/asoc/202609080023.aspx",
 "聯合報：二審準備程序排程（柯 11/16 續行）；檢方提 428 頁證據清單 https://udn.com/news/story/6656/9742647",
 "自由時報：彭振聲 2 年緩刑、邵琇珮 1 年 3 月緩刑，未上訴確定 https://news.ltn.com.tw/amp/news/politics/breakingnews/5436249",
 "三立（鏡報轉）：電子腳鐐改手環（8/5–2027/1/14） https://www.mirrormedia.mg/external/setn_1883667",
 "聯合報：SOGO 立委案二審蘇震清、廖國棟仍有罪，陳超明逆轉無罪 https://udn.com/news/story/6656/9705182",
 "聯合報：二審 10 年以下或無罪才能參選 2028（總統選罷法第 26 條） https://udn.com/news/story/6656/9736861"],
 tables=[("最新進展（2026/12 查核）", "", H_UP, [
  ["2026/3/26", "一審：柯 17 年、應曉薇 15 年 6 月、沈慶京 10 年；11 名被告 9 人有罪〔+1〕", "彭振聲、邵琇珮緩刑未上訴，已確定〔+3〕"],
  ["2026/9/8 起", "高院二審準備程序，先審政治獻金案；柯 11/16 續行〔+1,+2〕", "仍未進入言詞辯論；檢方主張一審量刑過輕〔+2〕"],
  ["2026/8/5", "科技監控由電子腳鐐改為手環，至 2027/1/14〔+4〕", "法院認逃亡可能性難以認定〔+4〕"],
  ["2026/8", "本報告比較的 SOGO 立委案二審：蘇震清、廖國棟仍有罪，陳超明改判無罪〔+5〕", "對照組的最新結果"],
  ["參選資格", "依總統選罷法，10 年以上判決未確定者不得登記〔+6〕", "影響 2028 參選，屬法律效果，不是本報告的判斷"]])])

U["dpp_wunr"] = dict(src=[
 "聯合報：截至 2026/8 債權連利息近 1.8 億、實際追回約 750 萬；6/22 撤回管收 https://udn.com/news/story/6656/9903576",
 "自由時報：經長稱管收最多 2 次、已用 1 次；吳提新清償方案 https://ec.ltn.com.tw/article/breakingnews/5654415",
 "聯合報：國民黨團批月還 5 萬是特權，要求再管收 https://udn.com/news/story/6656/9905362",
 "台灣英文新聞：管收理由（不願報告財產）、刑事 9 月 2014 入監 2015 出獄 https://www.taiwannews.com.tw/zh/news/6381957"],
 tables=[("最新進展（2026/12 查核）", "", H_UP, [
  ["2026/6/11–22", "台中地院裁定管收（不報告財產、未提擔保）〔+4〕；台糖 6/22 撤回聲請，管收 12 天〔+1〕", "台糖稱目的在促成協商〔+1〕"],
  ["2026/7–11", "協商 7/16、8/18 無具體結果〔+1〕；11 月吳提第三次方案，台糖稱需一個月研議〔+2〕", "截至 8 月實際追回約 750 萬，不到 5%〔+1〕"],
  ["2026/11/26", "經長：管收最多 2 次、已用 1 次，要技巧性使用〔+2〕；{kmt} 批月還 5 萬連利息都不夠〔+3〕；{tpp} 要求公開協商紀錄〔+1〕", "「月還 5 萬」是在野引述，台糖未公開方案內容"]])])

U["dpp_chensb"] = dict(src=[
 "Taipei Times：2015 年停審的洗錢案，台北地院 2026/5 認定追訴權時效已過 https://www.taipeitimes.com/News/taiwan/archives/2026/05/30/2003858237"],
 tables=[("最新進展（2026/12 查核）", "", H_UP, [
  ["2026/5", "2015 年因健康停審的一件洗錢案，法院計算追訴期合計 16 年 9 個月已屆滿，認定不能追訴〔+1〕", "不是無罪判決，是時效消滅；其他已定讞案件不受影響"]])])

U["art"] = dict(src=[
 "三立：美國 301 產能過剩調查對台建議 15% 不疊加，2027/1 公聽會（2026/11/26） https://www.setn.com/ampnews/1945331",
 "天下：ART 法源未定案，送立院時程可能拖到年底 https://www.cw.com.tw/ai/article/5143967",
 "聯合報：龔明鑫稱美方確定協議後才送立院審查 https://udn.com/news/story/7238/9462502"],
 tables=[("最新進展（2026/12 查核）", "", H_UP, [
  ["2026/7/24", "美方強迫勞動 301 關稅生效，台灣 10% 不疊加〔+1〕", "原 IEEPA 對等關稅被美最高法院判違法後改換法源〔+2〕"],
  ["2026/11/25", "美方公布產能過剩 301 報告，對台建議 15% 不疊加；2027/1/5 前徵詢、1/25 起公聽會〔+1〕", "行政院稱等同回到 ART 談定內容〔+1〕；屬美方建議，尚未定案"],
  ["2026/12", "ART 尚未送立法院；經濟部稱要等美方確定法源後再送〔+3,+2〕", "報告中「已簽署」不等於國內生效"]])])

U["pol_nsl"] = dict(src=[
 "聯合報：民進黨立委王定宇等 16 人提國安雙法修正，鼓吹武統最高罰 100 萬（2026/11/24） https://udn.com/news/story/6656/9898601",
 "聯合報：國安法 4/30 內政委員會初審朝野無共識 https://udn.com/news/story/6656/9474636"],
 tables=[("最新進展（2026/12 查核）", "", H_UP, [
  ["2026/4/30", "內政委員會逐條審國安法，鼓吹戰爭裁罰等條文無共識，保留協商〔+2〕", "—"],
  ["2026/11/24", "{dpp} 王定宇、林楚茵等 16 人另提國安雙法修正：提高反滲透法刑度、鼓吹武統最高罰 100 萬、情節重大可封網〔+1〕", "委員提案，未查到排審；截至 2026/12 未查到三讀"]])])

# ================= GPT 審查回饋（2026-12-07），逐項對原文核對後採用 =================
more("pol_defense", src=["公視：115 年度國防特別預算 5/29 三讀，首批 2,949 億、當年度原編 88.13 億刪 200 萬 https://news.pts.org.tw/article/810619"],
 replace=[("首批當年度 88 億三讀〔2〕", "年度特別預算三讀：首批 2,949 億、當年度 88.1 億（刪 200 萬）〔+1〕")])

more("pol_nsl", src=["中央社：高檢署 2026/11/6 依國安法等罪起訴高金素梅、求刑 14 年 https://www.cna.com.tw/news/asoc/202611060052.aspx"],
 rep_re=[(r"高金素梅涉共諜案 2026/11/6 起訴；她也是國安法修正的主要反對者之一〔\d+〕。", "高檢署 2026/11/6 依國安法等罪起訴高金素梅、求刑 14 年〔+1〕；她也是國安法修正的主要反對者之一〔@9474636〕。"),
         (r"主要反對者之一〔\d+〕", "主要反對者之一〔@9474636〕"), (r"另涉共諜案起訴〔\d+〕", "另案 2026/11/6 被起訴〔+1〕")])

more("fuku", replace=[("查獲 286 件五縣產品改標進口，封存 104.4 公噸", "通報 286 件產品製造地疑涉五縣，封存疑似違規產品 104.4 公噸"),
 ("查獲 286 件五縣產品改標進口", "通報 286 件產品製造地疑涉五縣"), ("2015 年查獲 286 件改標進口", "2015 年通報 286 件產品製造地疑涉五縣"),
 ("產地申報曾大規模造假", "產地申報曾出現大量疑似不實")],
 srcfix=[("衛福部：2015 改標進口 286 件", "衛福部：2015 通報 286 件產品製造地疑涉五縣")])

more("racto", replace=[("2021 年美牛報驗 7,401 批只驗了 491 批", "2021/1/1–11/22 美牛報驗 7,401 批只驗了 491 批"),
 ("2021 年報驗 7,401 批", "2021/1/1–11/22 報驗 7,401 批"), ("2021 年邊境檢驗（食安辦）", "2021/1/1–11/22 邊境檢驗（食安辦）")],
 srcfix=[("2021 美牛報驗 7,401 批", "2021/1/1–11/22 美牛報驗 7,401 批")])

more("oil", srcfix=[("鏡報：四大廠董事長加保 300 萬", "鏡報：中聯、福壽、泰山董事長與福懋總經理各加保 300 萬")])

more("egg", replace=[("吳諭非虛構供應鏈", "北檢起訴主張：吳諭非虛構供應鏈")])

more("scam", replace=[
 ("2023 年官方破獲率約 95%〔11〕，但同年地檢署新收詐欺案超過 13 萬件", "2023 年官方破獲率約 95%〔11〕；另 2022 年地檢署新收詐欺案超過 13 萬件"),
 ("2023 年地檢署新收詐欺案超過 13 萬件", "2022 年地檢署新收詐欺案超過 13 萬件"),
 ("2022 年追回率 18.8%〔16〕；嘉義市查扣比例從", "2022 年追回率 18.8%（吳宗憲引警政署：69.6 億追回 13.1 億；同篇導言誤植為 19.8%）〔16〕；嘉義市查扣比例從"),
 ("2026/1/7 押解北京，據畫面關在東城看守所〔33〕", "2026/1/7 媒體報導押返北京〔33〕；羈押地點為媒體依畫面推測，未獲官方確認")],
 srcfix=[("星島：陳志押解北京東城看守所", "星島：陳志押返北京（羈押地點為媒體推測）")])

more("chen_imb", replace=[("im.B 部分仍在偵查，已超過 3 年", "im.B 部分 2026/4 北檢稱仍偵辦，之後進度未查到")])

more("hong_bw", src=["中央社：洪柏葳車手案北院 2025 年初判 1 年 5 月；新北檢 2025/9 另案起訴求刑 2 年 https://www.cna.com.tw/news/asoc/202509100389.aspx"],
 rep_re=[(r"他另因擔任車手被台北地檢署聲押〔\d+〕", "他另因擔任車手，北院 2025 年初判 1 年 5 月；新北檢 2025/9/10 就另一筆面交 125 萬起訴、求刑 2 年〔+1〕")],
 srcfix=[("https://cna.com.tw/news/asoc/202611030126", "https://www.cna.com.tw/news/asoc/202611030126")])

more("kpcompare", src=["司法院：北院 113 年度金訴字第 51 號判決（收賄 13 年、應執行 17 年） https://judgment.judicial.gov.tw/FJUD/printData.aspx?id=TPDM%2C113%2C%E9%87%91%E8%A8%B4%2C51%2C20260326%2C16"],
 rep_re=[(r"收賄部分多數報導為 13 年〔\d+〕，TVBS 報導為 13 年 6 月〔\d+〕，兩者不一致，待判決全文核對。", "依判決書，210 萬違背職務收賄判 13 年，四罪應執行 17 年〔+1〕。"),
         (r"刑度報導不一：收賄罪多數報導為 13 年〔\d+〕，TVBS 為 13 年 6 月〔\d+〕；", "依判決書收賄罪 13 年（TVBS 曾報 13 年 6 月，與判決不符）〔+1〕；")],
 replace=[("京華城收賄罪刑度 13 年或 13 年 6 月（判決全文）。", "背信等其餘三罪的個別刑度。"),
          ("京華城收賄刑度 13 年或 13 年 6 月的判決原文（報導不一）。", "背信等其餘三罪的個別刑度。")],
 srcfix=[("太報：二審將全案分三部分審理", "芋傳媒（中央社）：二審將全案分三部分審理")])

for _s in ["fee_cyj", "fee_czy", "fee_hst", "fee_kha", "fee_ldh", "fee_lyj", "fee_rlx", "fee_tsh"]:
    more(_s, src=["中央社：曾麗燕二審 12 年，最高法院 2026/10/28 撤銷發回更審 https://www.cna.com.tw/news/asoc/202610280259.aspx"],
         rows=[("曾麗燕", 5, "二審 12 年，2026/10/28 發回更審〔+1〕")])
more("fee_kha", replace=[("二審改判偽造文書 6 月", "二審改判共同犯使公務員登載不實罪（偽造文書章）6 月")])

more("dpp_chensb", src=["法務部：陳水扁 2010/12/2 入監執行 https://www.moj.gov.tw/media/13605/2108143846907.pdf"],
 rep_re=[(r"仍為受刑人，保外就醫中〔\d+〕。", "仍為受刑人，保外就醫中（截至 2026/1 報導）〔@9243615〕。"),
         (r"入監（2010 年底）〔\d+〕", "入監執行〔+1〕")],
 replace=[("2010-12-15", "2010-12-02"),
          ("2015 年因健康停審的一件洗錢案，法院計算追訴期合計 16 年 9 個月已屆滿，認定不能追訴", "陳敏薰案的洗錢部分：最高法院駁回檢方上訴，免訴確定（高院認定追訴權時效 2022/12/25 屆滿）")],
 srcfix=[("2015 年停審的洗錢案，台北地院 2026/5 認定追訴權時效已過", "最高法院駁回上訴，陳敏薰案洗錢部分免訴確定（2026/5/28）")])

more("dpp_xuzm", src=["TVBS：徐志明 2005/10/7 入監 https://news.tvbs.com.tw/local/424273"],
 replace=[("入監與出獄日期未查到。", "2005/10/7 入監〔+1〕；出獄或假釋日期未查到。"), ("入監與出獄時間。", "出獄或假釋時間。")])

more("dpp_gaozp", src=["中央社：高志鵬 2019/1/10 入監、2021/2/5 假釋出監 https://www.cna.com.tw/news/firstnews/202102050249.aspx"],
 rep_re=[(r"已執行完畢後假釋出獄〔\d+〕", "2019/1/10 入監，2021/2/5 服刑過半假釋出監〔+1〕")])

more("dpp_hsufn", src=["太報：許富男 2025/12/30 到北檢報到發監 https://www.taisounds.com/news/content/97/233337"],
 rep_re=[(r"已通知發監〔\d+〕；入監日期未查到", "2025/12/30 到北檢報到發監〔+1〕")])

more("dpp_wunr", rep_re=[(r"背信或圖利（待核對）〔[\d,]+〕", "背信（再審確定 9 月）；「圖利春龍公司」是案情描述〔@9544469〕"),
                         (r"罪名是背信或圖利〔[\d,]+〕。", "罪名已核對：再審確定為背信〔@9544469〕。")])

# ================= 2026-12-07 第二批：HANDOFF 待辦 1（審查剩餘小項） =================
more("pol_social", src=[
 "衛福部新聞稿（行政院）：住宿式機構補助調增，長照需要等級 4 級以上或中度以上身障住民每年最高 18 萬，追溯自 2026/1/1 https://www.ey.gov.tw/File/D922FAA0276E7699?A=C",
 "公視：政院 2026/9/10 通過住宿式補助調增，9/14 起受理申請 https://news.pts.org.tw/article/826549"],
 rep_re=[(r"住宿機構補助由 12 萬增至 18 萬〔[\d,]+〕。",
          "住宿機構補助每年最高由 12 萬增至 18 萬，適用長照需要等級 4 級以上或持中度以上身障證明的住民；2023/1/1 前已入住、未評估或未達 4 級的既有住民仍為每月 5,000 元〔+1〕。政院 2026/9/10 通過，追溯自 1/1，9/14 起受理申請〔+1,+2〕。"),
         (r"新增對象、機構補助 18 萬〔[\d,]+〕", "新增對象〔@5288286〕；機構補助每年最高 18 萬（限長照 4 級以上或中度以上身障）〔+1〕")])

more("pol_ai_law", src=[
 "全國法規資料庫：人工智慧基本法（第 2、5、6、16 條） https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=H0160093",
 "總統府：人工智慧基本法公布條文（第 5 條第 2 項高風險標示、第 6 條戰略特別委員會） https://www.president.gov.tw/File/Doc/80165b6d-cb49-4b49-952f-56e1e6abe51b",
 "數發部：人工智慧風險分類框架 v1.0（2026/7/7，依第 16 條訂定） https://www-api.moda.gov.tw/File/Get/moda/zh-tw/UieEfux5Yv0iJuR",
 "旺得富：三讀條文，中央主管機關國科會、地方為直轄市及縣市政府 https://wantrich.chinatimes.com/news/20251224900018-420501"],
 rep_re=[(r"七大原則；行政院設國家 AI 戰略特別委員會〔\d+〕；高風險 AI 應標示注意事項或警語〔\d+〕；數發部負責風險分類框架〔\d+〕。",
          "七大原則；中央主管機關為國科會、地方為直轄市及縣市政府，目的事業主管機關依職掌辦理（第 2 條）〔+1,+4〕；行政院設國家人工智慧戰略特別委員會（第 6 條）〔+1,+2〕；經中央目的事業主管機關會商數發部認定為高風險應用的 AI 產品或系統，應明確標示注意事項或警語（第 5 條第 2 項）〔+1,+2〕；數發部參考國際標準推動風險分類框架（第 16 條），v1.0 於 2026/7/7 發布〔+1,+3〕。"),
         (r"2026/4 揭露草案，三大類 18 小類〔\d+〕", "2026/4 揭露草案，三大類 18 小類〔@ithome.com.tw/tags〕；2026/7/7 發布 v1.0〔+3〕")],
 rows=[("AI 風險分類框架", 3, "已發布 v1.0；各目的事業主管機關據以訂定的管理規範完成數：未查到")],
 replace=[("風險分類框架公布與內容。", "各目的事業主管機關依框架訂定的管理規範與高風險認定清單。")])

more("art", src=[
 "USTR：台美對等貿易協定全文（附件三 Expanded Procurement and Purchases、第 6.2、7.2 條） https://ustr.gov/sites/default/files/files/Press/Releases/2026/AIT-TECRO%20ART%20sanitized.pdf",
 "旺得富：龔明鑫稱原油部分台塑是民間企業不便代為承諾、採購不含核電設備 https://wantrich.chinatimes.com/news/20260213900552-420501",
 "關鍵評論網（中央社）：政院稱由國營事業依原定採購規劃自美採購 https://www.thenewslens.com/article/264748"],
 rep_re=[(r"5 年對美採購 848 億美元（採購主體含政府、國營事業與民間，拘束力待協定原文核對）〔[\d,]+〕。",
          "2025–2029 年對美採購合計 848 億美元：液化天然氣與原油 444 億、電力與電網等設備 252 億、民航機及引擎 152 億〔+1〕。附件三寫 TECRO 透過指定代表「促成」特定企業採購，第 6.2 條寫依附件三「將採購」，並受台方國內法限制；協定未使用「拘束力」字樣，附件屬協定一部分（第 7.2 條）〔+1〕。行政院稱由國營事業依原定規劃採購〔+3〕；經長稱民間的台塑原油不便代為承諾〔+2〕。實際下單金額：未查到。")],
 replace=[("5 年對美採購承諾（億美元）", "2025–2029 年對美採購（協定附件三，億美元）")])

for _o,_n in [("液化天然氣","液化天然氣與原油"),("電力設備","電力與電網等設備"),("民用航空器","民航機及引擎")]:
    U["art"].setdefault("bars",[]).append((_o,_n))
