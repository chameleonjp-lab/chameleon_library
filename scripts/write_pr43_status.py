#!/usr/bin/env python3
"""Write current handoff/report from actual main and proposal recounts."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'docs/research/audits/2026-11-22/pr43-scientific-revision'
BOOK = ROOT / 'research/batches/B19/followups/2026-11-22-main-recovery-integrated-book'


def load(p):
    return json.loads(p.read_text())


def main():
    current = load(AUDIT / 'current-recount.json')
    main = load(AUDIT / 'main-recount.json')
    units = load(ROOT / 'docs/research/audits/2026-11-22/main-recovery-evidence/unit-inventory.json')['units']
    book = load(BOOK / 'verification.json')
    n = current['summary']['manuscript_characters']
    p = current['summary']['manuscript_paragraphs']
    intro = (f'観測mainは `{main["metadata"]["observed_commit"]}`。PR #41はmainへマージされたが、PR #42は作業ブランチへマージされ、193ファイルの成果がmainへ未反映だった。'
             'PR #42の成果コミット `0b5041b20a93fccd294bf7e675cc474d3334700b` を、mainと共に親に持つ復旧コミット `0e1af3103efe7e27b2075cd9b76ea99187b8beba` へ保存した。'
             '[Draft PR #43](https://github.com/chameleonjp-lab/chameleon_library/pull/43)のマージ先はmainである。今回の復旧と科学追補は同じPRに含め、別の作業PRへ依存しない。依頼者によるマージ前である。')
    totals = (f'現行提案は **{n:,}字・{p:,}段落、全30章の部分稿**。PR #42の175,002字から純増{n-175002:,}字である。目安18万〜24万字に入り、21万字までの差は{max(0,210000-n):,}字。'
              '未執筆章0、章全体受入0章。字数の範囲に入ったことを、全30章完成と扱わない。見出し・注・参考文献・旧稿・固定版・統合複製は本文へ加算しない。')
    question = '150問の正式状態は回答あり13、限定的回答101、調査中33、確認待ち3、未着手0、調べても不明0。科学的受入0問を維持する。状態名、本文の有無、科学的受入、章受入、mainへのマージは別に記録する。'
    counts = ['| 対象 | 観測main | 現行PR43 |', '|---|---:|---:|']
    for key, label in [('sources','資料登録'),('claims','主張'),('searches','公開検索'),('unresolved','未解決票')]:
        counts.append(f"| {label} | {main['summary']['record_counts_recountable'][key]:,} | {current['summary']['record_counts_recountable'][key]:,} |")
    counts += [f"| 本文 | {main['summary']['manuscript_characters']:,}字 | {n:,}字 |",
               f"| 本文段落 | {main['summary']['manuscript_paragraphs']:,} | {p:,} |",
               '| 本文がある章 | 11 | 30 |', '| 科学的受入／章全体受入 | 0／0 | 0／0 |']
    caveat = '資料登録数は原著全文読了数や独立研究数ではない。全書の全文読了数・独立研究数は未確定。B01の非公開検索102件は公開検索へ加えない。未解決票は元票を保護した登録数であり、現在未解決の論点数とは限らない。新しいissue_updatesとsource-accessを合わせて読む。'
    handoff = ['# 最新の引継ぎと次の作業', '', intro, '', totals, '', question, '', '## 正本から再計数した値', '', *counts, '', caveat, '',
               '## 再開時の入口', '',
               '[今回の報告](audits/2026-11-22/pr43-scientific-revision/report.md)、[現行再集計](audits/2026-11-22/pr43-scientific-revision/current-recount.json)、[章別受入](audits/2026-11-22/pr43-scientific-revision/chapter-acceptance-assessment.md)、[全20単位の点検](audits/2026-11-22/main-recovery-evidence/unit-audit.md)を読む。', '',
               '[章ごとに読む本文](../../research/batches/B19/followups/2026-11-22-main-recovery-integrated-book/chapter-list.md)は、current-manuscript-additions.jsonと元段落台帳を統合した閲覧用の複製である。元の原稿・固定稿・レビュー・番号は保持する。', '',
               '最新main、PR43の採否、headコミットとActionsを毎回取り直す。「merged」だけでmainへの反映を判断せず、baseがmainであることと成果の祖先・ファイル内容を確認する。mainへの直接push・自動マージは行わない。', '',
               '## 優先する原資料と編集', '',
               'B01は化石の原記載・測年と解析入力を照合する。2013年補足の表S3（入力条件）と表S4（結果）を区別し、未確認の図上節点を推測しない。2016年の1800万年が実際の厳密下限として設定されたかは入力未取得のため未確定である。', '',
               'B05は粘液モデルの仮定、個体数と試行数、de Grootの未取得補足を続ける。B07の行動・糞試料の分母は元表と試行単位へ戻る。Ligonの頭と縞の変数差、Nadzikambiaの公刊平均が再現することと原標本数・性・番号が確定することを混同しない。', '',
               'B10は原記載・タイプ標本・自然分布・正式保全評価を30候補ごとに埋める。Nadzikambiaは標本台帳や元計測・正式訂正を得るまで、5/6、46/43、性・採集月・番号の差を残す。第20章の種の選定理由と5問の本文対応も追加編集する。', '',
               'B11〜B15は中世写本、ベロン1555年原刊、引用中間版、文化記録の言語・語り手・採録条件、観察・飼育研究の対象範囲を確認する。B09の地域比較、B12・B13の文化、B16・B17の締切時点の制度・正式評価は台帳点検だけで完了にしない。B18は補足の未取得箇所、実測と数値計算、装置条件と生物機構の差を引き続き確認する。', '',
               '## 全20単位の残る課題', '', '| 単位 | 残る課題と次の証拠 |', '|---|---|']
    for u in units:
        handoff.append('| ' + u['batch'] + ' ' + u['title'] + ' | ' + (u['main_remaining'] + ' ' + u['next_action']).replace('|','／') + ' |')
    handoff += ['', 'この表は復旧版の未解決を整理した入口である。今回進んだ取得範囲は各新追補のsource-access、issue_updates、採否・再確認を優先して追加で読む。', '',
                '## 番号を発行する前の候補', '',
                '次候補は現行正本の最大番号から計算したもの。未発行の予約・別PRを調べてから使う。B01のL103は公開外102件の申告を引き継ぐ候補で、元台帳確認前に発行しない。', '',
                '| 単位 | 次S | 次C | 次L | 次U |', '|---|---|---|---|---|']
    for b in current['per_batch']:
        handoff.append('| ' + b['batch'] + ' | ' + ' | '.join(str(b['next_ids'].get(k,'—')) for k in ['S','C','L','U']) + ' |')
    handoff += ['', '## 検証・固定・提出', '',
                '初稿固定、別担当AIの敵対的確認、採否と理由、改訂版固定、別担当の再確認を追補ごとに保存する。AIの確認は人間の学術査読ではない。提出時の機械検査はtests、validate_research、check_pr_targetと現行本文の独立再計数で確認する。復旧専用verify_pr42_restorationは復旧コミットを対象とし、現在の選択ファイルへ追補した変更と混同しない。', '',
                '警告は既存113件と今回生じた差を分ける。固定稿の相対参照などを消すために保存済み本文を改変しない。現行の検査結果と個々の差は今回のreportとvalidationの記録を読む。', '',
                '情報締切2026年11月20日、241種・12属、T0001〜T0241を維持する。取得日が締切後でも、公開内容が締切前に存在した資料かを確かめる。別チャットの180,699字未送信稿を回収した証拠はない。第三者のPDF・画像・全元データを新たに転載しない。']
    (ROOT / 'docs/research/08-next-actions.md').write_text('\n'.join(handoff) + '\n')
    report = ['# PR43 復旧・原資料確認・本文改訂の報告', '', intro, '', totals, '', question, '',
              '## 復旧の保全', '',
              'PR42の193ファイルは、復旧コミットで全Git blobとSHA256が一致する。mainに元から存在した研究・監査2,272ファイルも不変。別担当が独立に確認した。旧原稿175,002字・852段落はこの履歴から再取得できる。現在の選択ファイルはそこから新しい追補と明示置換を加えた版であり、原稿そのものの回収失敗と混同しない。', '',
              '[復旧監査](../pr42-main-restoration/README.md)・[独立保全確認](../main-recovery-evidence/restoration-independent-check.md)。復旧コミットの[Actions](https://github.com/chameleonjp-lab/chameleon_library/actions/runs/45036245993)はsuccess。科学追補の最終headの結果とは区別する。', '',
              '## 現在値', '', *counts, '', caveat, '',
              '## 原資料から確認を進めたこと', '',
              '色・視覚は、体色を生む構造、捕食者や同種個体に対する信号、眼の協調と見る能力を、研究対象と方法に分けて追補した。Ligon2018の論文本文が縞を指す記述と図4が頭を指す記述を保持し、Dryad原表の13行から頭の列でR²約0.3687とF約6.4243を再現した。縞の列では同じ値を再現しない。著者の全解析や意図を確定したとはしない。', '',
              '舌と人工装置は、de Grootの力学、Brauの粘液補足、Andersonの個体と試行、人工舌の条件別分母、Kimの補足と原データを追加確認した。5個体全体と3個体7系列の部分集合、h0=2hsという仮定、数値計算による温度振幅比と測定を区別する。取得できない補足やZengの資料は取得済みにしていない。', '',
              '進化年代は2013年の化石較正の表と条件、2016年の1800万年に関する記述と解析入力未取得を保存した。初稿の「幅400万年」は別担当の指摘を採り、±400万年と分かる表現へ修正した。カメレオン側の分類単位数と比較用外群も区別した。', '',
              'B07はEckhardt2019のTable 1とResultsを再確認した。種別行の合計847と雌雄別の合計883、6月8試料という表と57.1%という本文の不一致を残した。別担当もHTMLとPDF文字抽出から同じ計算を再現したが、正しい分母や不一致の原因は未確定。独立した原表画像の再確認は未達である。', '',
              'Nadzikambiaは公式PDFの表3・表6とタイプ一覧を照合した。公刊された6列から2形質の平均と標本標準偏差を再現し、5列の全6部分集合では掲載平均を再現しないことを独立に計算した。実標本数・性別・標本番号・採集月の正否は未確定である。第25章ではベロン1553年の確認範囲を第22章とそろえ、1555年原刊と胃の内容物の引用元の未確認を残した。', '',
              '[資料ごとの確認範囲](source-reading-inventory.json)、[Ligon独立計算](ligon-independent-recalculation.json)、[Brau独立確認](brau-independent-source-check.json)、[Nadzikambia独立計算](nadzikambia-independent-recalculation.json)、[全20単位点検](../main-recovery-evidence/unit-audit.md)に根拠と範囲を残した。', '',
              '## 書籍全体の編集と受入', '',
              f'現行段落の直接出典は{book["bibliography_entries"]}資料番号。用語索引候補{book["index_candidate_entries"]}項目、固定241種索引、年表候補{book["timeline_candidates"]}件、既存図表設計{book["existing_figure_design_entries"]}件を接続した。同一DOIの資料は別に一覧化し、番号の数を独立研究数に変えない。索引は候補を含み、全用例や全図版の権利処理の完了ではない。第三者図版は新たに転載せず、設計と出典確認の計画を残した。', '',
              '[章ごとの字数・受入条件](chapter-acceptance-assessment.md)を全30章について保存した。5問に説明が対応すること、原資料を読んだこと、章全体を受け入れることを分けている。今回の追補の独立確認は、既存本文を含む全30章の学術的完成を保証しない。', '',
              '## 検証と提出', '',
              'PRのマージ先がmain以外なら検査を失敗させるcheck_pr_targetを追加した。誤った作業ブランチ、main、空のマージ先、mainへのpushという4条件を検査し、誤宛先で失敗することを先に確かめてから実装した。さらにPRの宛先を後から変えたeditedイベントを実行対象に加え、配線1件を検査した。取得範囲の形式差、未取得の留保、参考文献への反映漏れと重複も4テストで再現し、修正した。既存50テストと合わせた59テストが成功した。GitHubのマージ権限や保護ルールをこのスクリプトだけで変更するものではない。', '',
              '提出前の実測結果はvalidation.json、warning-diff.json、unittest.mdへ保存した。構造検査はエラー0・警告117件。既存警告113件はすべて残り、新規4件は新たに保存した固定コピー内の相対リンクの基準位置に起因する。現行本文の参照エラーと区別し、固定ファイルを改変して警告を消さない。最終提出コミットとそのActionsは、提出後にPR43の本文とGitHub上の実行履歴で照合する。本報告の復旧Actionsを最終追補Actionsとして流用しない。', '',
              '科学追補・統合・管理資料の初稿固定、別担当の指摘、採否、改訂固定、再確認は各followupsとreviewsにある。固定した初稿の原稿とハッシュは変更しない。', '',
              '## 残る作業', '',
              '章全体受入0、科学的受入0を維持している。化石の原年代・解析入力、B07の分母、代表種原記載・実標本、歴史の中間版、文化の引用経路、観察・飼育の外挿、締切時点の制度と保全、応用研究の残る補足を優先する。全20単位ごとの次の資料は[引継ぎ](../../../08-next-actions.md)へ保存した。元票を残したうえで確認が進んだ範囲を追補する。', '',
              'mainへ直接pushせず、マージ・自動マージをしていない。今回の提出はmain向けDraft PR43で、依頼者が確認・マージする。']
    (AUDIT / 'report.md').write_text('\n'.join(report) + '\n')
    print(json.dumps({'characters':n,'paragraphs':p,'written':['docs/research/08-next-actions.md',str((AUDIT/'report.md').relative_to(ROOT))]},ensure_ascii=False))


if __name__ == '__main__':
    main()
