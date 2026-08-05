#!/usr/bin/env python3
"""subject-mastery.csv と mock-exam-log.csv を生成する。"""
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "trackers"

# (分野, 出題数目安, [(論点, 学習予定月, 優先度)])
# 優先度: A=最優先(必ず取る) / B=標準 / C=深追い不要・捨て候補
TOPICS = [
    ("宅建業法", [
        ("免許制度（宅地・建物・取引・業の定義）", "2027-01", "A"),
        ("免許の基準・欠格事由／各種届出", "2027-01", "A"),
        ("宅地建物取引士（登録・変更・取引士証）", "2027-01", "A"),
        ("営業保証金", "2027-01", "A"),
        ("保証協会（弁済業務保証金）", "2027-01", "A"),
        ("媒介契約の規制（一般・専任・専属専任）", "2027-02", "A"),
        ("広告等の規制／その他業務規制", "2027-02", "A"),
        ("重要事項説明（35条書面）", "2027-02", "A"),
        ("37条書面", "2027-02", "A"),
        ("8種制限（クーリング・オフ／手付／損害賠償額の予定 等）", "2027-02", "A"),
        ("報酬額の制限（計算）", "2027-03", "A"),
        ("監督処分・罰則", "2027-03", "A"),
        ("住宅瑕疵担保履行法", "2027-03", "A"),
    ]),
    ("権利関係", [
        ("意思表示（詐欺・強迫・錯誤・心裡留保・虚偽表示）", "2027-03", "A"),
        ("代理", "2027-03", "A"),
        ("時効", "2027-03", "A"),
        ("物権変動と対抗問題", "2027-04", "A"),
        ("抵当権", "2027-04", "A"),
        ("債務不履行・解除", "2027-04", "B"),
        ("契約不適合責任", "2027-04", "A"),
        ("債権譲渡・弁済・相殺・連帯債務・保証", "2027-04", "B"),
        ("賃貸借", "2027-04", "A"),
        ("借地借家法（借地）", "2027-04", "A"),
        ("借地借家法（借家）", "2027-04", "A"),
        ("区分所有法", "2027-05", "A"),
        ("相続・遺言", "2027-05", "B"),
        ("不法行為・請負・委任・組合", "2027-05", "C"),
        ("不動産登記法", "2027-04", "C"),
    ]),
    ("法令上の制限", [
        ("都市計画法（都市計画の内容・区域区分）", "2027-05", "A"),
        ("都市計画法（開発許可）", "2027-05", "A"),
        ("建築基準法（単体規定）", "2027-05", "B"),
        ("建築基準法（集団規定・用途規制・建蔽率・容積率）", "2027-05", "A"),
        ("国土利用計画法（事後届出等）", "2027-05", "A"),
        ("農地法", "2027-05", "A"),
        ("盛土規制法", "2027-05", "B"),
        ("土地区画整理法", "2027-05", "B"),
        ("その他の法令上の制限", "2027-05", "C"),
    ]),
    ("税・その他", [
        ("印紙税", "2027-05", "B"),
        ("登録免許税", "2027-05", "B"),
        ("不動産取得税", "2027-05", "B"),
        ("固定資産税", "2027-05", "B"),
        ("所得税（譲渡所得の特例）", "2027-05", "C"),
        ("地価公示法", "2027-05", "B"),
        ("不動産鑑定評価基準", "2027-05", "C"),
    ]),
    ("5問免除科目", [
        ("住宅金融支援機構", "2027-05", "B"),
        ("景品表示法（不当景品類及び不当表示防止法）", "2027-05", "B"),
        ("統計 ※9月まで着手しない", "2027-09", "A"),
        ("土地", "2027-05", "B"),
        ("建物", "2027-05", "B"),
    ]),
]

MASTERY_HEADER_NOTE = [
    "# 到達度(mastery)の定義: 1=未学習 / 2=一度学習したが解けない / 3=過去問で7割解ける / 4=4肢すべて理由を言える",
    "# 優先度(priority): A=必ず取る / B=標準 / C=深追い不要・時間がなければ捨てる",
    "# 毎月末に mastery / rounds_done / accuracy_pct / last_reviewed を更新する",
]


def write_mastery():
    out = BASE / "subject-mastery.csv"
    fields = ["subject", "topic", "priority", "planned_month", "mastery",
              "rounds_done", "accuracy_pct", "last_reviewed", "weak_point_note", "next_action"]
    with out.open("w", newline="", encoding="utf-8") as f:
        for line in MASTERY_HEADER_NOTE:
            f.write(line + "\n")
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        n = 0
        for subject, topics in TOPICS:
            for topic, month, pri in topics:
                w.writerow({"subject": subject, "topic": topic, "priority": pri,
                            "planned_month": month, "mastery": 1, "rounds_done": 0,
                            "accuracy_pct": "", "last_reviewed": "",
                            "weak_point_note": "", "next_action": ""})
                n += 1
    print(f"subject-mastery.csv: {n} 論点")


MOCK_HEADER_NOTE = [
    "# 模試・年度別過去問の記録。解くたびに1行追加する。",
    "# 分野別の許容失点: 業法2 / 法令3 / 税1 / 免除1 / 権利5  (これを超えたら赤信号)",
    "# guess_correct = 「正解したが勘・消去法で理由が言えなかった」問題数。実力ではないので必ず記録する。",
    "# review_hours は解答時間の1.5倍が目安 (2時間で解いたら3時間の復習)。",
]

MOCK_SEED = [
    ("2027-06-27", "実力診断", "過去問1年分（自宅）", "本番形式13:00-15:00"),
    ("2027-08-07", "年度別過去問①", "", "本番形式13:00-15:00"),
    ("2027-08-14", "年度別過去問②", "", "本番形式13:00-15:00"),
    ("2027-08-21", "公開模試（会場）", "", "会場受験"),
    ("2027-08-28", "年度別過去問③", "", "本番形式13:00-15:00"),
    ("2027-09-04", "年度別過去問④", "", "本番形式13:00-15:00"),
    ("2027-09-11", "市販模試②", "", "本番形式13:00-15:00"),
    ("2027-09-18", "年度別過去問⑤", "", "本番形式13:00-15:00"),
    ("2027-09-25", "年度別過去問⑥", "", "本番形式13:00-15:00"),
    ("2027-10-09", "年度別過去問⑦（最終確認）", "", "本番形式13:00-15:00"),
]


def write_mock():
    out = BASE / "mock-exam-log.csv"
    fields = ["date", "type", "source", "mode",
              "kenri_14", "hourei_8", "zei_3", "gyoho_20", "menjo_5", "total_50",
              "time_used_min", "answer_order", "guess_correct", "review_hours",
              "top3_weakness", "next_action"]
    with out.open("w", newline="", encoding="utf-8") as f:
        for line in MOCK_HEADER_NOTE:
            f.write(line + "\n")
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for d, t, s, m in MOCK_SEED:
            row = {k: "" for k in fields}
            row.update({"date": d, "type": t, "source": s, "mode": m,
                        "answer_order": "業法→免除→法令税→権利"})
            w.writerow(row)
    print(f"mock-exam-log.csv: {len(MOCK_SEED)} 回分の枠")


if __name__ == "__main__":
    write_mastery()
    write_mock()
