#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
