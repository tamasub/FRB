import argparse
import json
from pathlib import Path
from operations import EXECUTORS
from runtime import execute

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def report(r, mode="模擬"):
    lines = [f"# Logos 実行ログ（{mode}）", "", r["view"], ""]
    for event in r["trace"]:
        lines.append(f"## {event['label']}")
        if event["kind"] == "selector":
            lines.append(f"操作対象を設定: `{event['path']}`")
        if "calls" in event:
            calls = event["calls"]
            called = sum(c["action"] != "skip" for c in calls)
            if "targets" in event:
                lines.append(f"操作対象: {event['targets']}件")
            lines.append(f"個別プログラム: {event['executor']}")
            lines.append(f"呼び出し: {called}回")
            if event["mode"] == "once":
                lines.append(f"取得結果: {calls[0]['count']}件")
            elif event["result_mode"] == "write_back":
                lines.append(f"変更: {sum(c.get('changed', False) for c in calls)}件")
            elif event["executor"] == "update_article":
                simulated = sum(c.get("result", {}).get("status") == "SIMULATED" for c in calls)
                if mode == "模擬":
                    lines.append(f"更新成功: {simulated}件 (模擬)")
                else:
                    for status, label in [("PLANNED", "更新予定"), ("UPDATED", "更新成功（再取得確認済み）"), ("SKIPPED", "手動確認・スキップ"), ("NOT_RUN", "未実行"), ("ERROR", "エラー"), ("UNVERIFIED", "更新結果未確認")]:
                        count = sum(c.get("result", {}).get("status") == status for c in calls)
                        if count:
                            lines.append(f"{label}: {count}件")
                lines.append(f"更新不要: {sum(c['action'] == 'skip' for c in calls)}件")
            if event["mode"] == "foreach" and calls:
                lines.append("")
            for c in calls:
                if c["action"] == "write_back":
                    value = f"{c['before']} → {c['after']} (変更)" if c["changed"] else f"{c['before']} (変更なし)"
                    lines.append(f"- `{c['path']}` : {value}")
                elif c["action"] == "skip":
                    article = f" 記事 {c['id']}" if "id" in c else ""
                    lines.append(f"- `{c['path']}`{article} : 更新不要")
                elif c["action"] == "collect":
                    result = c["result"]
                    label = {"SIMULATED": "模擬更新", "PLANNED": "更新予定", "UPDATED": "更新成功", "SKIPPED": "スキップ", "NOT_RUN": "未実行", "ERROR": "エラー", "UNVERIFIED": "更新結果未確認"}.get(result["status"], result["status"])
                    reason = f" ({result['reason']})" if result.get("reason") else ""
                    lines.append(f"- `{c['path']}` 記事 {result['id']} : {label}{reason}")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workflow", default="logos_data.json", help="Workflow JSON file")
    args = parser.parse_args()
    r = execute(read("logos_def.json"), read(args.workflow), EXECUTORS)
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    for k in ("before", "after", "results", "trace"):
        (out / f"{k}.json").write_text(json.dumps(r[k], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    text = report(r)
    (out / "trace.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
