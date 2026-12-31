# 世界の学び方と働き方研究所 更新の手引き

> このフォルダは kizukikumitate.com 用の写しです。下の「作業の手順」はClaudeのアーティファクト版を更新するときのものです。サイト版を更新するときは、このフォルダのファイルを同じ決まりで直し、リポジトリのコミット手順（CLAUDE.md）に従ってください。

このページのデータを更新する人（定期タスクを含む）のための手引きです。

## ファイルの構成

| ファイル | 中身 | 更新するか |
|---|---|---|
| `index.html` | 画面、スタイル、描画のコード、国ごとの読み物（年表、得ているものと代償、悩みへの向き合い方など） | 読み物や、HTMLに直接書いた数字を直すときだけ |
| `data/numbers.js` | 数字の表（PISA、PIAAC、人口、教育予算、失業率、教員給与、学習費など） | **主な更新先** |
| `data/policy.js` | 制度と政策の短い記述（SNSの年齢制限、AIの規則、選挙権、兵役、道徳・市民・キャリア・お金・平和の教育） | **主な更新先** |
| `data/sources.js` | 出典と確認状況の表 `SRC`、最終確認日 `LAST_CHECK`、更新の記録 `UPD` | **毎回更新** |
| `i18n/en-updates.js` | 更新で追加・変更した文の英訳 | 日本語の文を変えたら必ず |
| `i18n/en.js` | 英語の対訳表（約22万字）。全体を読まない。必要なら検索だけ | 原則さわらない |
| `lib/geo.js`, `lib/world.js` | 地球儀の描画ライブラリと地図 | さわらない |

国のキーは2文字です（jp, fi, dk, de, sg, us, cn, in, nl, au, at, be, ca, cl, co, cr, cz, ee, fr, gr, hu, is, ie, il, it, kr, lv, lt, lu, mx, nz, no, pl, pt, sk, si, es, se, ch, tr, uk の41）。

## HTMLに直接書いてある数字（index.html）

次の数字は `index.html` の本文に直接書いてあります。見出しの文字で検索すると見つかります。

- 「日本の少年非行（2025年、警察庁）」: 24,416人、12.2%、1,000人に3.8人
- 「日本の18・19歳の投票率」: 43.11%、51.45%、34.64%、41.74%
- 「市民としての知識の国際調査（ICCS 2022）」
- 「15歳の進路の準備（OECD平均、PISA 2022）」「15歳のお金の知識」「日本の大人とお金の教育」
- 「先生は仕事に満足しているか」「最近の動き」（広島の講話参加者数、ラトビア、ドイツとフランス）
- 国ごとの読み物の中の数字（不登校の人数、就職率、若者の失業率など）は `index.html` の `const D=` 以降にあります

## 更新の決まり

1. **一次情報で確かめた数字だけを入れ替える。** OECD、世界銀行、ILO、各国政府・省庁、国際調査の実施機関の発表が一次情報です。集計サイトや報道1件だけでは入れ替えず、報告に「要確認」として書きます。
2. **推測で埋めない。** 取れなかった国は元の値のままにし、「未収録」「確認できていません」の表示を勝手に消しません。
3. **年や調査名も一緒に直す。** 数字を新しい年のものに替えたら、見出し、説明文、`SRC` の該当行の年も直します。調査の版が変わるとき（例: PISA 2025 → 次回）は、国によって新旧が混ざらないよう、全41か国分がそろう場合だけ入れ替えます。
4. **日本語の文を変えたら英訳を足す。** 画面の英語は「日本語の文 → 英語」の対訳で出しています。日本語の文を1文字でも変えると、その文は英語表示でも日本語のまま出ます。変えた文・足した文は、文の全体をキーにして `i18n/en-updates.js` の `window.EN_UPD` に英訳を足します。1つの `<p>` や1つの文字列がそのまま1つのキーです。数字だけの表記（「18歳」「約1億2,300万人」「5.2%（2022年）」など）は規則で英語になるので不要です。
5. **`data/sources.js` を毎回直す。** `LAST_CHECK` を確認した日（YYYY-MM-DD）に替えます。値を変えたときは `UPD` の先頭に `['YYYY-MM-DD','何を、どの出典で、どう変えたか']` を足し、その文の英訳も `EN_UPD` に足します。`SRC` の確認状況（1=確認済み、0=照合前）も実態に合わせます。
6. **文体。** 日本語は「です・ます」調。句読点は少なめに。
7. **立場の分かれる話題**（平和と安全保障、SNS規制、道徳教育など）は、評価を書かず、各国が何をしているかだけを書きます。

8. **解釈の軸（`data/policy.js` の `VIEWAX` と `VIEW`）は自動では書き換えない。** 数字ではなく読み取りによる位置なので、持ち主の指示があるときだけ変えます。「軸で見る」の画面のデータの軸は、`data/numbers.js` などの値から自動で計算されるので、個別の更新は不要です。

## 確認している主な出典と時期の目安

- OECD「図表でみる教育」（毎年9月ごろ）: 教員給与、子ども1人あたりの支出、大学の公費割合
- OECD PISA（数年ごと）、PIAAC（約10年ごと）、TALIS（数年ごと）、OECD「図表でみる年金」（隔年）
- 世界銀行 世界開発指標（人口、教育予算の対GDP比）、ILO（失業率、若者の失業率）: 毎年
- 日本生産性本部「労働生産性の国際比較」（毎年12月）: 労働生産性 `PROD`、`PRODAVG`（38か国がそろう付表から入れ替える）
- タイムズ・ハイヤー・エデュケーション 世界大学ランキング（毎年秋）: `UNIV`。SCImago 国別ランキング（毎年）: `PAPERS`。ノーベル賞（毎年10月）: `NOBEL`。オリンピック（夏・冬それぞれ4年ごと。次は2028年ロサンゼルス、2030年フランス・アルプス）: `OLY` と見出しの大会名
- 国際数学オリンピック（毎年7月）: `IMO` と行の見出しの年。技能五輪国際大会（隔年。次は2028年愛知）: `WSK`。フィールズ賞（4年ごと。次は2030年）: `FIELDS`。チューリング賞（毎年春）: `TURING`。どちらの賞も受賞時の所属機関の国で数える
- 文部科学省: 不登校の調査（毎年秋）、子供の学習費調査（隔年）、大学卒業者の就職率（毎年5月ごろ）
- 警察庁 警察白書（毎年）、総務省 年齢別投票率（国政選挙のあと）、金融経済教育推進機構の調査
- 各国のSNSの年齢制限とAIの規則、選挙権年齢や兵役の法改正: 動きが速いので毎回確認

## 作業の手順

1. `get_artifact` で今の版（version）と公開範囲（read）を確かめる。
2. `read_file` に `paths` を渡して、`UPDATE-GUIDE.md`、`data/numbers.js`、`data/policy.js`、`data/sources.js`、`i18n/en-updates.js` を作業フォルダに保存する。HTMLの数字も直すときだけ `index.html` も保存する。
3. 出典を調べ、決まりに沿ってファイルを直す。
4. 直した `.js` はすべて `node --check ファイル名` を通す。
5. 下の点検スクリプトを通す。
6. `publish_files` で**変えたファイルだけ**を、`slug` と `base_version` をつけて送る（mode は指定しない＝ほかのファイルは残る）。公開範囲が users / org / public のときは `shared_live` にその値を渡す。
7. 何も変わらなかった月も、`LAST_CHECK` だけは替えて送る。

## 点検スクリプト（node で実行）

```js
// check.js  保存したファイルと同じフォルダで: node check.js
const fs=require('fs'),vm=require('vm');
const ctx={window:{}};vm.createContext(ctx);
for(const f of ['i18n/en.js','i18n/en-updates.js'])vm.runInContext(fs.readFileSync(f,'utf8'),ctx);
const src=['data/numbers.js','data/policy.js','data/sources.js'].map(f=>fs.readFileSync(f,'utf8')).join('\n');
vm.runInContext(src+'\nthis.T={NUM,PISA2,UN,EQ,AIS,SNS,MACR,VOTE,CONS,MORAL,CIVIC,CAREER,MONEY,PEACE,AIP,SRC,LAST_CHECK,UPD};',ctx);
const T=ctx.T,EN=Object.assign({},ctx.window.EN_BASE,ctx.window.EN_UPD);
const ids='jp fi dk de sg us cn in nl au at be ca cl co cr cz ee fr gr hu is ie il it kr lv lt lu mx nz no pl pt sk si es se ch tr uk'.split(' ');
let bad=0;const need=(c,m)=>{if(!c){console.log('NG',m);bad++}};
for(const k of ['NUM','UN','MACR','VOTE','CONS'])ids.forEach(i=>need(T[k][i],k+' に '+i+' がない'));
need(/^\d{4}-\d{2}-\d{2}$/.test(T.LAST_CHECK),'LAST_CHECK の形式');
const jp=s=>/[\u3040-\u30ff\u4e00-\u9fff]/.test(s);
const texts=[];
Object.values(T.SNS).forEach(v=>texts.push(v[1]));Object.values(T.MACR).forEach(v=>{if(v[1])texts.push(v[1])});
Object.values(T.VOTE).forEach(v=>{if(v[1])texts.push(v[1])});Object.values(T.CONS).forEach(v=>texts.push(v[1]));
for(const k of ['MORAL','CIVIC','CAREER','MONEY','PEACE','AIP'])Object.values(T[k]).forEach(v=>texts.push(v));
T.SRC.forEach(r=>{texts.push(r[0]);texts.push(r[1])});T.UPD.forEach(u=>texts.push(u[1]));
texts.filter(jp).forEach(t=>need(EN[t],'英訳がない: '+t.slice(0,40)));
console.log(bad?bad+' 件の問題があります':'問題なし');process.exit(bad?1:0);
```

英訳の点検は `data/` の文だけが対象です。`index.html` の文を変えたときは、変えた文を自分で `EN_UPD` に足したか確かめてください。
