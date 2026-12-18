import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
