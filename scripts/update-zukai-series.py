#!/usr/bin/env python3
"""図解シリーズの「シリーズ帯」（番号つき相互リンク）を各ページに生成する。

正は下の SERIES（番号順）。図解を足すときは SERIES に1行足して実行するだけで、
全ページの帯に新しい回が並び、前後リンクも張り替わる。
前後リンクは周回する（最後の回の「次」は1へ、1の「前」は最後の回へ）。
各ページの <!-- ZUKAI-SERIES START --> 〜 <!-- ZUKAI-SERIES END --> の中身は生成物なので
手で書き換えないこと。初回は <!-- KAIYU START --> の直前に差し込む。

冒頭の紹介カード（全回を並べ、いまの回に印を付ける）も同じ SERIES から生成する。
各ページの <!-- ZUKAI-INTRO START --> 〜 <!-- ZUKAI-INTRO END --> が生成物。置き場所はページごとに
違うので、新しい回を作るときは冒頭の好きな位置にこの2行のマーカーを置いてから実行する
（マーカーが無いページは --check で失敗する）。

ページ下の「相性のよいプログラム」（サービスページへの案内）も同じスクリプトで生成する。
正は下の SERVICES（サービスの台帳）と PAIRS（どの回にどれを出すか）。
各ページの <!-- ZUKAI-SVC START --> 〜 <!-- ZUKAI-SVC END --> が生成物で、シリーズ帯の直前に入る。
図解を足すときは PAIRS にも1行足す（無いと実行時に失敗する）。有料商品のページは載せない
（有料は無料版の先でだけ見せる方針のため）。

  python3 scripts/update-zukai-series.py          生成
  python3 scripts/update-zukai-series.py --check  差分があれば exit 1
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES = [
    ("ima-hitsuyona-gakushu.html", "今、この社会に必要な学習とは？", "社会の加速に組織が追いつけない構造を眺め、これから必要になる学び方を考えます。"),
    ("minshushugi-kyoiku-rekishi.html", "日本の民主主義教育の歴史", "学校が民主主義をどう教えてきたのかを、制度と、変わりにくい土台の二層でたどります。"),
    ("minshushugi-kyoiku-roadmap.html", "日本の民主主義教育を広げるロードマップ", "学校、職場、地域、家庭。学ぶ場を、誰が、誰のお金で、誰に届けるのかを描きます。"),
    ("taiwa-towa.html", "対話とは何であって、何でないのか", "対話を討論や雑談と分け、6つの動きと3つの難所に分解して、どこに投資するかを考えます。"),
    ("shain-kyoiku-kikai.html", "社員が求めている教育機会", "求めるものと届くもののずれ、介入のタイミング、投資の返り方を図と計算機で確かめます。"),
    ("tou-chikara.html", "問う力とは何か", "疑問が生まれる2つの条件、頭の問いと身体の問い、世界の鍛え方を図で整理します。"),
    ("gakko-kyoiku-hikaku.html", "日本の教育を世界と比べる", "15歳の学力から大人の暮らしまでを国際調査のデータで比べ、強みと伸び代、家庭と地域での補い方を考えます。"),
    ("democracy-towa.html", "デモクラシーとは何であって何でないか", "語源、制度と営みの違い、8つの「ではない／である」、デモクラシーが息づく組織の一週間を図で整理します。"),
    ("shintai-chisei.html", "身体知性とは何か", "頭でわかることと身体でわかることの違い、伝達と研修だけでは届かない理由、鍛え方と注意点を図で整理します。"),
    ("pisa-2025.html", "PISA2025で見る日本と世界", "3分野でOECD加盟国中1位の一方、点数の低下と低得点層の増加、学習への関与の低さを図で整理します。"),
    ("gakushu-shidoyoryo.html", "次の学習指導要領で何が変わるのか", "審議まとめをもとに、3つの方向性、情報の新しい教科、調整授業時数制度、評価の変わり方を図で整理します。"),
    ("shinriteki-anzensei.html", "心理的安全性とは何であって何でないか", "定義、6つの「ではない／である」、4つのゾーン、つくり方と注意点を図で整理します。"),
    ("hito-eno-toshi.html", "人への投資を恐れなくするには", "投資をためらう理由、今の形になった経緯、恐れが回す悪循環、4つの原理と社内外の施策を図で整理します。"),
]
START, END = "<!-- ZUKAI-SERIES START -->", "<!-- ZUKAI-SERIES END -->"
# 色はリテラル。ページごとに var() の値が違うため（シリーズ1は独自パレット）。
CSS = """<style>
.zsn{background:#14191E;color:#F6F5F0;font-family:"Noto Sans JP","Hiragino Kaku Gothic ProN",system-ui,sans-serif;line-height:1.7;padding:72px 24px;box-sizing:border-box}
.zsn *{box-sizing:border-box}
.zsn .zsn-in{max-width:1008px;margin:0 auto;display:flex;flex-direction:column;align-items:stretch;gap:22px}
.zsn .zsn-h{margin:0;display:flex;justify-content:space-between;align-items:baseline;gap:16px;font-weight:900;font-size:20px;letter-spacing:.12em;color:#F5C542}
.zsn .zsn-h a{font-size:15px;letter-spacing:0;color:#F6F5F0}
.zsn .zsn-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.zsn .zsn-c{display:flex;flex-direction:column;align-items:stretch;gap:8px;background:#222A32;color:#F6F5F0;border-radius:14px;padding:22px;text-decoration:none;border:3px solid transparent}
.zsn a.zsn-c:hover{border-color:#F5C542;color:#F6F5F0}
.zsn .zsn-c.cur{background:#F5C542;color:#14191E}
.zsn .zsn-n{font-weight:900;font-size:40px;line-height:1;color:#F5C542}
.zsn .zsn-c.cur .zsn-n{color:#14191E}
.zsn .zsn-t{font-weight:900;font-size:17.5px;line-height:1.45;word-break:auto-phrase;line-break:strict;text-wrap:balance;hanging-punctuation:allow-end}
.zsn .zsn-d{font-size:14.5px;line-height:1.7}
.zsn .zsn-pn{margin:0;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-weight:700;font-size:16px}
.zsn .zsn-pn a{color:#F5C542;text-decoration:none;padding:10px 0;min-height:44px}
.zsn .zsn-pn a:hover{text-decoration:underline}
@media (max-width:1180px){
.zsn .zsn-g{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:760px){
.zsn{padding:52px 22px}
.zsn .zsn-g{grid-template-columns:minmax(0,1fr);gap:12px}
.zsn .zsn-t{font-size:18px}
}
</style>"""


# ── 相性のよいプログラム（サービスページへの案内） ──────────────────────────
# キー: (パス, 小見出し, 名前, 説明)。説明は各サービスページの description に合わせる。
SERVICES = {
    "df": ("democracy-fitness.html", "体験型プログラム", "デモクラシーフィットネス", "対話、合意形成、意思決定を支える10の筋肉を鍛える体験型プログラムです。体験会と合宿も開いています。"),
    "dialogue": ("dialogue-program.html", "組織向け研修", "対話力向上プログラム", "年4回・5日間で組織の対話力を高める研修です。LEGO® SERIOUS PLAY® とデモクラシーフィットネスを組み合わせます。"),
    "lsp": ("lsp.html", "ワークショップ", "LEGO® SERIOUS PLAY®", "レゴブロックで考えを形にし、全員が手を動かして全員が語る場をつくります。"),
    "topaasia": ("topaasia.html", "カード型の対話メソッド", "Topaasia（トパーシア）", "フィンランド発のカード型対話メソッドです。1on1や管理職研修の対話の入口をつくります。"),
    "kenshu": ("kenshu.html", "研修を探す", "研修一覧", "新入社員から管理職まで。講義で終わらせず全員が手と頭を動かす形で設計します。"),
    "taiken": ("taikengata-kenshu.html", "研修を探す", "体験型研修", "聞くだけで終わらない研修です。目的に合わせて手法を組み合わせて設計します。"),
    "shikou": ("shikouryoku-series.html", "年間プログラム", "思考力強化シリーズ", "2か月に1回・全6回。問いを立てる力や仮説思考を1年かけて身につけます。"),
    "kaisou": ("kaisoubetsu-series.html", "年間プログラム", "階層別 年間シリーズ研修", "3年目、中堅、新任管理職向け。学ぶ、職場で使う、振り返るを1年間繰り返します。"),
    "edu": ("education-program.html", "教育担当者向け", "教育担当者向けプログラム", "課題の診断から育成計画まで、研修を設計する思考の型を身につけます。"),
    "od": ("od-program.html", "組織開発", "組織開発プログラム", "組織がなぜ動かないのかを診断し、自社のフィールドワークを通じて変革の実践力を養います。"),
    "dfcareer": ("democracy-fitness-career.html", "個人向け", "デモクラシーフィットネス × キャリア開発", "意見を持ち、伝え、巻き込む力を鍛えます。転職しても残っても効く力です。"),
    "pta": ("pta-korekara.html", "保護者・地域向け", "PTAのこれから", "データと論点を整理した案内所です。どの結論も勧めず対話の入口を用意します。"),
}
# どの回にどのサービスを出すか（3つまで）。democracy-towa は本文にデモクラシーフィットネスの
# 案内があるので、ここでは重ならないものを出す。
PAIRS = {
    "ima-hitsuyona-gakushu.html": ["kenshu", "lsp", "df"],
    "minshushugi-kyoiku-rekishi.html": ["df", "dialogue", "kenshu"],
    "minshushugi-kyoiku-roadmap.html": ["df", "dfcareer", "dialogue"],
    "taiwa-towa.html": ["dialogue", "df", "topaasia"],
    "shain-kyoiku-kikai.html": ["edu", "kaisou", "kenshu"],
    "tou-chikara.html": ["shikou", "lsp", "dialogue"],
    "gakko-kyoiku-hikaku.html": ["df", "pta", "dialogue"],
    "democracy-towa.html": ["dialogue", "od", "taiken"],
    "shintai-chisei.html": ["lsp", "df", "taiken"],
    "pisa-2025.html": ["df", "pta", "dialogue"],
    "gakushu-shidoyoryo.html": ["df", "dialogue", "pta"],
    "shinriteki-anzensei.html": ["dialogue", "df", "topaasia"],
    "hito-eno-toshi.html": ["dialogue", "kenshu", "df"],
}
VSTART, VEND = "<!-- ZUKAI-SVC START -->", "<!-- ZUKAI-SVC END -->"
# 全セレクタを .zsv 配下に閉じ込め、色はリテラル（ページごとに var() の値が違うため）。
VCSS = """<style>
.zsv{background:#F6F5F0;color:#14191E;font-family:"Noto Sans JP","Hiragino Kaku Gothic ProN",system-ui,sans-serif;line-height:1.7;padding:72px 24px;box-sizing:border-box}
.zsv *{box-sizing:border-box}
.zsv .zsv-in{max-width:1008px;margin:0 auto;display:flex;flex-direction:column;align-items:stretch;gap:22px}
.zsv .zsv-h{margin:0;font-weight:900;font-size:28px;line-height:1.45;word-break:auto-phrase;line-break:strict;text-wrap:balance;hanging-punctuation:allow-end}
.zsv .zsv-l{margin:0;font-size:17px}
.zsv .zsv-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.zsv .zsv-c{display:flex;flex-direction:column;align-items:flex-start;gap:10px;background:#FFFFFF;color:#14191E;border-radius:14px;padding:24px;text-decoration:none;border:3px solid transparent}
.zsv a.zsv-c:hover{border-color:#1B4FA8;color:#14191E}
.zsv .zsv-k{font-weight:900;font-size:13px;letter-spacing:.1em;color:#1B4FA8}
.zsv .zsv-t{font-weight:900;font-size:20px;line-height:1.45;word-break:auto-phrase;line-break:strict;text-wrap:balance;hanging-punctuation:allow-end}
.zsv .zsv-d{font-size:15px;line-height:1.75}
.zsv .zsv-go{margin-top:auto;display:inline-flex;align-items:center;min-height:44px;padding:8px 20px;border-radius:99px;background:#12305E;color:#FFFFFF;font-weight:900;font-size:15px;line-height:1.4}
.zsv a.zsv-c:hover .zsv-go{background:#1B4FA8}
@media (max-width:1180px){
.zsv .zsv-g{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:760px){
.zsv{padding:52px 22px}
.zsv .zsv-h{font-size:23px}
.zsv .zsv-g{grid-template-columns:minmax(0,1fr);gap:12px}
}
</style>"""


def services(path: str) -> str:
    cards = []
    for key in PAIRS[path]:
        href, kicker, name, desc = SERVICES[key]
        cards.append(f'<a class="zsv-c" href="{href}"><span class="zsv-k">{kicker}</span><span class="zsv-t">{name}</span><span class="zsv-d">{desc}</span><span class="zsv-go">くわしく見る</span></a>')
    return "\n".join([
        VSTART,
        '<section class="zsv" aria-label="この図解と相性のよいプログラム">',
        VCSS,
        '<div class="zsv-in">',
        '<h2 class="zsv-h">この図解と相性のよいプログラム</h2>',
        '<p class="zsv-l">読んだ内容を実際の場で試したい方へ。きづきくみたて工房のプログラムをご案内します。</p>',
        '<div class="zsv-g">',
        *cards,
        "</div>",
        "</div>",
        "</section>",
        VEND,
    ])


ISTART, IEND = "<!-- ZUKAI-INTRO START -->", "<!-- ZUKAI-INTRO END -->"
# 冒頭の紹介カード。地色の違う区画（黄・水色・濃紺・図解1の独自配色）に置くので色はリテラル。
ICSS = """<style>
.zin{display:flex;flex-direction:column;align-items:stretch;gap:12px;font-family:"Noto Sans JP","Hiragino Kaku Gothic ProN",system-ui,sans-serif;line-height:1.6;box-sizing:border-box}
.zin *{box-sizing:border-box}
.zin .zin-h{font-weight:900;font-size:15px;letter-spacing:.12em;text-align:left}
.zin .zin-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.zin .zin-c{display:flex;flex-direction:column;align-items:stretch;gap:6px;background:#FFFFFF;color:#14191E;border-radius:14px;padding:18px 20px;text-decoration:none;border:3px solid transparent;text-align:left}
.zin a.zin-c:hover{border-color:#1B4FA8;color:#14191E}
.zin .zin-c.cur{background:#14191E;color:#F6F5F0;border-color:#F5C542}
.zin .zin-n{font-weight:900;font-size:13px;letter-spacing:.1em;color:#1B4FA8}
.zin .zin-c.cur .zin-n{color:#F5C542}
.zin .zin-t{font-weight:900;font-size:18px;line-height:1.45;word-break:auto-phrase;line-break:strict;text-wrap:balance;hanging-punctuation:allow-end}
@media (max-width:760px){
.zin .zin-g{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.zin .zin-c{padding:14px}
.zin .zin-t{font-size:15px}
}
</style>"""


def intro(cur: int) -> str:
    cards = []
    for i, (path, title, _desc) in enumerate(SERIES):
        if i == cur:
            cards.append(f'<div class="zin-c cur" aria-current="page"><span class="zin-n">図解 {i + 1}　この回</span><span class="zin-t">{title}</span></div>')
        else:
            cards.append(f'<a class="zin-c" href="{path}"><span class="zin-n">図解 {i + 1}</span><span class="zin-t">{title}</span></a>')
    return "\n".join([
        ISTART,
        '<div class="zin" role="group" aria-label="図解シリーズの全回">',
        ICSS,
        f'<div class="zin-h">図解シリーズ　全{len(SERIES)}回</div>',
        '<div class="zin-g">',
        *cards,
        "</div>",
        "</div>",
        IEND,
    ])


def block(cur: int) -> str:
    cards = []
    for i, (path, title, desc) in enumerate(SERIES):
        n = i + 1
        inner = f'<span class="zsn-n">{n}</span><span class="zsn-t">{title}</span>'
        if i == cur:
            cards.append(f'<div class="zsn-c cur" aria-current="page">{inner}<span class="zsn-d">いま読んでいるページです。</span></div>')
        else:
            cards.append(f'<a class="zsn-c" href="{path}">{inner}<span class="zsn-d">{desc}</span></a>')
    # 前後リンクは周回する：1の「前」は最後の回、最後の回の「次」は1。
    last = len(SERIES) - 1
    p, n = (cur - 1) % len(SERIES), (cur + 1) % len(SERIES)
    pl = "最後の図解" if cur == 0 else "前の図解"
    nl = "最初の図解に戻る" if cur == last else "次の図解"
    pn = [
        f'<a href="{SERIES[p][0]}">← {pl}（{p + 1}）{SERIES[p][1]}</a>',
        f'<a href="{SERIES[n][0]}">{nl}（{n + 1}）{SERIES[n][1]} →</a>',
    ]
    return "\n".join([
        START,
        '<section class="zsn" aria-label="図解シリーズ">',
        CSS,
        '<div class="zsn-in">',
        '<p class="zsn-h"><span>図解シリーズ</span><a href="zukai-series.html">一覧を見る</a></p>',
        '<div class="zsn-g">',
        *cards,
        "</div>",
        f'<p class="zsn-pn">{"".join(pn)}</p>',
        "</div>",
        "</section>",
        END,
    ])


def main() -> int:
    check = "--check" in sys.argv
    dirty = []
    for i, (path, _, _) in enumerate(SERIES):
        f = ROOT / path
        s = f.read_text(encoding="utf-8")
        b = block(i)
        if START in s:
            new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _m: b, s, count=1, flags=re.S)
        else:
            anchor = "<!-- KAIYU START -->"
            if s.count(anchor) != 1:
                print(f"❌ {path}: 差し込み位置（{anchor}）が見つかりません")
                return 1
            new = s.replace(anchor, b + "\n\n" + anchor)
        if path not in PAIRS:
            print(f"❌ {path}: PAIRS に相性のよいプログラムの指定がありません")
            return 1
        missing = [h for h in (SERVICES[k][0] for k in PAIRS[path]) if not (ROOT / h).exists()]
        if missing:
            print(f"❌ {path}: 案内先のページがありません: {', '.join(missing)}")
            return 1
        vb = services(path)
        if VSTART in new:
            new = re.sub(re.escape(VSTART) + r".*?" + re.escape(VEND), lambda _m: vb, new, count=1, flags=re.S)
        else:
            new = new.replace(START, vb + "\n\n" + START, 1)
        if ISTART in new:
            ib = intro(i)
            new = re.sub(re.escape(ISTART) + r".*?" + re.escape(IEND), lambda _m: ib, new, count=1, flags=re.S)
        else:
            print(f"❌ {path}: 冒頭の紹介カードのマーカー（{ISTART}）がありません")
            return 1
        if new != s:
            dirty.append(path)
            if not check:
                f.write_text(new, encoding="utf-8")
    if check and dirty:
        print("❌ シリーズ帯が古いページ:", ", ".join(dirty))
        return 1
    print("✅ 図解シリーズ帯:", "更新 " + ", ".join(dirty) if dirty else "変更なし")
    return 0


if __name__ == "__main__":
    sys.exit(main())
