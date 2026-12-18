<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-bhxh-maternity-sickness-claims.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-bhxh-maternity-sickness-claims'
)

$ErrorActionPreference = 'Stop'
$SkillId = '056'
$SkillSlug = 'hr-bhxh-maternity-sickness-claims'
$RepoUrl = 'https://github.com/vbc-official/hr-bhxh-maternity-sickness-claims.git'

$RequiredInputs = @(
    @{ Field = 'Quá trình đóng BHXH của NLĐ'; Detail = 'Lịch sử tham gia BHXH (đặc biệt là 12 tháng trước khi sinh con hoặc nhận con nuôi đối với chế độ thai sản).' },
    @{ Field = 'Chứng từ y tế / Hộ tịch hợp lệ'; Detail = 'Giấy ra viện, Giấy chứng nhận nghỉ việc hưởng BHXH (mẫu điện tử có mã tra cứu), Giấy khai sinh/Chứng sinh.' },
    @{ Field = 'Thời gian nghỉ thực tế của NLĐ'; Detail = 'Ngày bắt đầu nghỉ, ngày đi làm lại, số ngày nghỉ trùng ngày nghỉ hàng tuần hoặc lễ Tết.' },
    @{ Field = 'Thông tin tài khoản nhận trợ cấp'; Detail = 'Số tài khoản cá nhân của NLĐ (khuyến khích BHXH chi trả trực tiếp) và mẫu danh sách 01B-HSB.' }
)
$Checklist = @(
    'Bảng kiểm tra tính hợp lệ của bộ chứng từ y tế và điều kiện đóng BHXH.',
    'Bảng tính dự kiến số ngày được hưởng và số tiền trợ cấp để NLĐ đối chiếu.',
    'Hồ sơ điện tử mẫu 01B-HSB đã nộp thành công trên cổng BHXH.',
    'Thông báo kết quả giải quyết (C70a-HD) và xác nhận chi trả hoàn tất.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập hồ sơ giải quyết chế độ Ốm đau, Thai sản và Dưỡng sức'
            Category = 'Nhân sự, Lao động, Lương & BHXH 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
