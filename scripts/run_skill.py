#!/usr/bin/env python3
"""Python runner and input validator for hr-salary-scale-bonus-regulation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "060",
  "slug": "hr-salary-scale-bonus-regulation",
  "title": "Xây dựng Thang bảng lương và Quy chế lương thưởng hợp lệ thuế",
  "description": "Thiết kế hệ thống Thang lương, Bảng lương, Quy chế trả lương - thưởng - phụ cấp chuẩn Bộ luật Lao động 2019 và tối ưu tính hợp lệ chi phí được trừ khi tính thuế Thu nhập doanh nghiệp (TNDN).",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Cơ cấu tổ chức và danh mục chức danh",
      "detail": "Các cấp bậc nhân sự từ nhân viên, chuyên viên, trưởng nhóm, trưởng phòng đến ban giám đốc."
    },
    {
      "field": "Địa bàn hoạt động (Vùng lương)",
      "detail": "Xác định vùng I, II, III hay IV để lấy sàn lương tối thiểu vùng."
    },
    {
      "field": "Chính sách phụ cấp và phúc lợi dự kiến",
      "detail": "Phụ cấp ăn ca, xăng xe, điện thoại, nhà ở, trang phục, thưởng tháng 13, thưởng doanh số, phúc lợi hiếu hỉ."
    },
    {
      "field": "Tổ chức đại diện NLĐ tại cơ sở",
      "detail": "Có Công đoàn cơ sở hay chưa (để thực hiện bước tham khảo ý kiến theo quy định)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết kế cấu trúc ngạch bậc Thang bảng lương",
      "actions": [
        "Phân nhóm chức danh theo cấp bậc quản lý và chuyên môn; xây dựng tối thiểu 5-7 bậc lương cho mỗi nhóm.",
        "Đảm bảo bậc 1 của chức danh thấp nhất >= Mức lương tối thiểu vùng (BLLĐ 2019 không còn bắt buộc khoảng cách tối thiểu 5% giữa các bậc nhưng nên thiết kế hợp lý từ 5%-10% để tạo động lực)."
      ]
    },
    {
      "stepTitle": "Xây dựng Quy chế lương thưởng và điều kiện hưởng rõ ràng",
      "actions": [
        "Quy định cụ thể công thức lương, kỳ trả lương, điều kiện xét nâng bậc lương định kỳ hoặc đột xuất.",
        "Ghi rõ điều kiện và mức hưởng đối với lương tháng 13, thưởng KPI, thưởng lễ Tết (bắt buộc phải ghi cụ thể điều kiện và mức hưởng trong HĐLĐ, Thỏa ước lao động tập thể hoặc Quy chế tài chính/Quy chế thưởng để được tính chi phí hợp lệ thuế TNDN)."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa hạn mức các khoản phụ cấp và phúc lợi",
      "actions": [
        "Thiết kế phụ cấp trang phục (tối đa 5.000.000 đồng/người/năm nếu chi bằng tiền để miễn thuế TNCN và hợp lệ thuế TNDN), tiền ăn giữa ca, công tác phí khoán.",
        "Kiểm soát tổng chi phí có tính chất phúc lợi chi trực tiếp cho NLĐ (hiếu, hỉ, nghỉ mát, hỗ trợ khám chữa bệnh...) không vượt quá 01 tháng lương bình quân thực tế thực hiện trong năm."
      ]
    },
    {
      "stepTitle": "Tham khảo ý kiến đại diện NLĐ và công bố công khai",
      "actions": [
        "Tổ chức lấy ý kiến của tổ chức đại diện NLĐ tại cơ sở (Công đoàn cơ sở) bằng văn bản nếu có.",
        "Ban hành Quyết định áp dụng Thang bảng lương & Quy chế lương thưởng, công bố công khai tại nơi làm việc và lưu tại doanh nghiệp (không còn bắt buộc nộp lên phòng LĐTBXH như trước đây)."
      ]
    },
    {
      "stepTitle": "Kiểm tra chéo đồng bộ giữa HĐLĐ, Quy chế và Bảng lương",
      "actions": [
        "Đảm bảo tên phụ cấp và điều kiện chi trả trên HĐLĐ khớp 100% với Quy chế lương thưởng.",
        "Rà soát chứng từ thanh toán không dùng tiền mặt đối với các khoản chi đạt ngưỡng quy định thuế."
      ]
    }
  ],
  "rules": [
    "Điều kiện chi phí lương thưởng được trừ thuế TNDN (TT 96/2015/TT-BTC): Phải thực chi, có chứng từ hợp pháp, và mức hưởng + điều kiện hưởng phải được ghi cụ thể tại một trong các hồ sơ: HĐLĐ, Thỏa ước LĐTT, Quy chế tài chính hoặc Quy chế thưởng.",
    "Trần chi phí phúc lợi trực tiếp: Tổng chi phúc lợi/năm <= 01 tháng lương bình quân thực tế thực hiện trong năm tính thuế.",
    "Bậc 1 thang lương >= Mức lương tối thiểu vùng hiện hành tại địa bàn doanh nghiệp."
  ],
  "pitfalls": [
    "Chi thưởng Tết/tháng 13 nhưng không ghi trong HĐLĐ hoặc Quy chế thưởng dẫn đến bị cơ quan thuế loại khỏi chi phí được trừ khi quyết toán thuế TNDN.",
    "Xây dựng thang bảng lương có bậc 1 thấp hơn mức lương tối thiểu vùng mới khi Nhà nước điều chỉnh tăng lương tối thiểu.",
    "Ghi mức phụ cấp trang phục bằng tiền vượt 5 triệu/năm mà không tách phần vượt ra để tính thuế TNCN."
  ],
  "checklist": [
    "Hệ thống Thang bảng lương hoàn chỉnh theo ngạch, bậc chức danh.",
    "Quy chế Lương - Thưởng - Phúc lợi chuẩn pháp lý lao động và tối ưu thuế TNDN/TNCN.",
    "Biên bản tham khảo ý kiến Ban chấp hành Công đoàn cơ sở (nếu có) và Quyết định ban hành.",
    "Checklist đối chiếu điều kiện hợp lệ thuế cho từng khoản thu nhập chi trả cho NLĐ."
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
