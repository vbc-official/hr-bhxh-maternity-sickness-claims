#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="056"
SKILL_SLUG="hr-bhxh-maternity-sickness-claims"
REPO_URL="https://github.com/vbc-official/hr-bhxh-maternity-sickness-claims.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Quá trình đóng BHXH của NLĐ" "Lịch sử tham gia BHXH (đặc biệt là 12 tháng trước khi sinh con hoặc nhận con nuôi đối với chế độ thai sản)."
  printf '  - %s: %s\n' "Chứng từ y tế / Hộ tịch hợp lệ" "Giấy ra viện, Giấy chứng nhận nghỉ việc hưởng BHXH (mẫu điện tử có mã tra cứu), Giấy khai sinh/Chứng sinh."
  printf '  - %s: %s\n' "Thời gian nghỉ thực tế của NLĐ" "Ngày bắt đầu nghỉ, ngày đi làm lại, số ngày nghỉ trùng ngày nghỉ hàng tuần hoặc lễ Tết."
  printf '  - %s: %s\n' "Thông tin tài khoản nhận trợ cấp" "Số tài khoản cá nhân của NLĐ (khuyến khích BHXH chi trả trực tiếp) và mẫu danh sách 01B-HSB."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng kiểm tra tính hợp lệ của bộ chứng từ y tế và điều kiện đóng BHXH."
  printf '%s\n' "2. [ ] Bảng tính dự kiến số ngày được hưởng và số tiền trợ cấp để NLĐ đối chiếu."
  printf '%s\n' "3. [ ] Hồ sơ điện tử mẫu 01B-HSB đã nộp thành công trên cổng BHXH."
  printf '%s\n' "4. [ ] Thông báo kết quả giải quyết (C70a-HD) và xác nhận chi trả hoàn tất."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
