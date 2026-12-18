#!/usr/bin/env python3
"""Python runner and input validator for hr-bhxh-maternity-sickness-claims."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "056",
  "slug": "hr-bhxh-maternity-sickness-claims",
  "title": "Lập hồ sơ giải quyết chế độ Ốm đau, Thai sản và Dưỡng sức",
  "description": "Hướng dẫn kiểm tra điều kiện hưởng, tính mức trợ cấp và lập bộ hồ sơ đề nghị giải quyết chế độ Ốm đau, Thai sản, Dưỡng sức phục hồi sức khỏe qua Cổng giao dịch điện tử BHXH.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Quá trình đóng BHXH của NLĐ",
      "detail": "Lịch sử tham gia BHXH (đặc biệt là 12 tháng trước khi sinh con hoặc nhận con nuôi đối với chế độ thai sản)."
    },
    {
      "field": "Chứng từ y tế / Hộ tịch hợp lệ",
      "detail": "Giấy ra viện, Giấy chứng nhận nghỉ việc hưởng BHXH (mẫu điện tử có mã tra cứu), Giấy khai sinh/Chứng sinh."
    },
    {
      "field": "Thời gian nghỉ thực tế của NLĐ",
      "detail": "Ngày bắt đầu nghỉ, ngày đi làm lại, số ngày nghỉ trùng ngày nghỉ hàng tuần hoặc lễ Tết."
    },
    {
      "field": "Thông tin tài khoản nhận trợ cấp",
      "detail": "Số tài khoản cá nhân của NLĐ (khuyến khích BHXH chi trả trực tiếp) và mẫu danh sách 01B-HSB."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện hưởng và thời hạn nộp hồ sơ",
      "actions": [
        "Chế độ thai sản khi sinh con: kiểm tra điều kiện đóng BHXH đủ từ 06 tháng trở lên trong 12 tháng trước khi sinh (hoặc đủ 03 tháng nếu đã đóng >= 12 tháng mà phải nghỉ dưỡng thai theo chỉ định).",
        "Lưu ý thời hạn NLĐ nộp chứng từ cho NSDLĐ (tối đa 45 ngày từ ngày trở lại làm việc) và NSDLĐ nộp cơ quan BHXH (trong 10 ngày từ ngày nhận đủ hồ sơ)."
      ]
    },
    {
      "stepTitle": "Kiểm tra tính hợp lệ của chứng từ y tế",
      "actions": [
        "Đối chiếu họ tên, ngày sinh, số CCCD/mã số BHXH trên Giấy chứng nhận nghỉ việc hưởng BHXH hoặc Giấy ra viện (không tẩy xóa, có chữ ký số/con dấu hợp lệ).",
        "Kiểm tra số ngày nghỉ được bác sĩ chỉ định có khớp với ngày thực tế NLĐ nghỉ trên bảng chấm công hay không."
      ]
    },
    {
      "stepTitle": "Tính toán số ngày hưởng và mức tiền trợ cấp dự kiến",
      "actions": [
        "Chế độ ốm đau: tính theo ngày làm việc (không tính ngày nghỉ lễ, tết, ngày nghỉ hàng tuần); hưởng 75% mức bình quân tiền lương đóng BHXH của tháng liền kề trước khi nghỉ.",
        "Chế độ thai sản: tính theo ngày dương lịch (kể cả ngày nghỉ lễ, tết, cuối tuần); hưởng 100% bình quân tiền lương đóng BHXH 06 tháng liền kề trước khi nghỉ, cộng trợ cấp 1 lần bằng 2 lần mức tham chiếu/con."
      ]
    },
    {
      "stepTitle": "Lập hồ sơ điện tử và nộp cơ quan BHXH",
      "actions": [
        "Thực hiện báo giảm thai sản (nếu nghỉ từ 14 ngày làm việc trở lên trong tháng) trước khi hoặc song song khi nộp hồ sơ giải quyết chế độ.",
        "Lập biểu mẫu 01B-HSB trên phần mềm kê khai BHXH điện tử, đính kèm bản scan/file điện tử các chứng từ và ký số gửi cơ quan BHXH."
      ]
    },
    {
      "stepTitle": "Theo dõi giải ngân và đối chiếu quyết toán",
      "actions": [
        "Theo dõi thông báo kết quả giải quyết chế độ (C70a-HD) từ cơ quan BHXH trong vòng 06 ngày làm việc.",
        "Kiểm tra tiền đã về tài khoản NLĐ (hoặc tài khoản công ty để chi trả lại cho NLĐ trong 03 ngày làm việc kể từ ngày nhận)."
      ]
    }
  ],
  "rules": [
    "Mức hưởng ốm đau 1 ngày = (Tiền lương đóng BHXH tháng liền kề / 24 ngày) x 75%.",
    "Mức hưởng thai sản 1 tháng = 100% x Bình quân tiền lương đóng BHXH của 06 tháng liền kề trước khi nghỉ.",
    "Trợ cấp một lần khi sinh con = 2 x Mức tham chiếu cho mỗi con.",
    "Nghỉ dưỡng sức sau ốm đau/thai sản: Tối đa 5-10 ngày (tùy trường hợp), mức hưởng = 30% x Mức tham chiếu/ngày."
  ],
  "pitfalls": [
    "NLĐ vẫn đi làm và nhận lương trong những ngày ghi trên Giấy chứng nhận nghỉ việc hưởng BHXH khiến cơ quan BHXH xuất toán toàn bộ hồ sơ.",
    "Giấy ra viện hoặc Giấy chứng nhận nghỉ việc sai mã số BHXH hoặc thiếu chữ ký người hành nghề khám chữa bệnh.",
    "Quên báo giảm BHXH cho nhân sự nghỉ ốm/thai sản từ 14 ngày làm việc trở lên trong tháng dẫn đến phát sinh nợ đóng BHYT/BHXH không cần thiết."
  ],
  "checklist": [
    "Bảng kiểm tra tính hợp lệ của bộ chứng từ y tế và điều kiện đóng BHXH.",
    "Bảng tính dự kiến số ngày được hưởng và số tiền trợ cấp để NLĐ đối chiếu.",
    "Hồ sơ điện tử mẫu 01B-HSB đã nộp thành công trên cổng BHXH.",
    "Thông báo kết quả giải quyết (C70a-HD) và xác nhận chi trả hoàn tất."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
