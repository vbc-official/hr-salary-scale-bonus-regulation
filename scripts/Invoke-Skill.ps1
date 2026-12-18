<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-salary-scale-bonus-regulation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-salary-scale-bonus-regulation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '060'
$SkillSlug = 'hr-salary-scale-bonus-regulation'
$RepoUrl = 'https://github.com/vbc-official/hr-salary-scale-bonus-regulation.git'

$RequiredInputs = @(
    @{ Field = 'Cơ cấu tổ chức và danh mục chức danh'; Detail = 'Các cấp bậc nhân sự từ nhân viên, chuyên viên, trưởng nhóm, trưởng phòng đến ban giám đốc.' },
    @{ Field = 'Địa bàn hoạt động (Vùng lương)'; Detail = 'Xác định vùng I, II, III hay IV để lấy sàn lương tối thiểu vùng.' },
    @{ Field = 'Chính sách phụ cấp và phúc lợi dự kiến'; Detail = 'Phụ cấp ăn ca, xăng xe, điện thoại, nhà ở, trang phục, thưởng tháng 13, thưởng doanh số, phúc lợi hiếu hỉ.' },
    @{ Field = 'Tổ chức đại diện NLĐ tại cơ sở'; Detail = 'Có Công đoàn cơ sở hay chưa (để thực hiện bước tham khảo ý kiến theo quy định).' }
)
$Checklist = @(
    'Hệ thống Thang bảng lương hoàn chỉnh theo ngạch, bậc chức danh.',
    'Quy chế Lương - Thưởng - Phúc lợi chuẩn pháp lý lao động và tối ưu thuế TNDN/TNCN.',
    'Biên bản tham khảo ý kiến Ban chấp hành Công đoàn cơ sở (nếu có) và Quyết định ban hành.',
    'Checklist đối chiếu điều kiện hợp lệ thuế cho từng khoản thu nhập chi trả cho NLĐ.'
)

$WorkflowSteps = @(
    @{ Step = 'Thiết kế cấu trúc ngạch bậc Thang bảng lương'; Actions = @('Phân nhóm chức danh theo cấp bậc quản lý và chuyên môn; xây dựng tối thiểu 5-7 bậc lương cho mỗi nhóm.', 'Đảm bảo bậc 1 của chức danh thấp nhất >= Mức lương tối thiểu vùng (BLLĐ 2019 không còn bắt buộc khoảng cách tối thiểu 5% giữa các bậc nhưng nên thiết kế hợp lý từ 5%-10% để tạo động lực).') },
    @{ Step = 'Xây dựng Quy chế lương thưởng và điều kiện hưởng rõ ràng'; Actions = @('Quy định cụ thể công thức lương, kỳ trả lương, điều kiện xét nâng bậc lương định kỳ hoặc đột xuất.', 'Ghi rõ điều kiện và mức hưởng đối với lương tháng 13, thưởng KPI, thưởng lễ Tết (bắt buộc phải ghi cụ thể điều kiện và mức hưởng trong HĐLĐ, Thỏa ước lao động tập thể hoặc Quy chế tài chính/Quy chế thưởng để được tính chi phí hợp lệ thuế TNDN).') },
    @{ Step = 'Chuẩn hóa hạn mức các khoản phụ cấp và phúc lợi'; Actions = @('Thiết kế phụ cấp trang phục (tối đa 5.000.000 đồng/người/năm nếu chi bằng tiền để miễn thuế TNCN và hợp lệ thuế TNDN), tiền ăn giữa ca, công tác phí khoán.', 'Kiểm soát tổng chi phí có tính chất phúc lợi chi trực tiếp cho NLĐ (hiếu, hỉ, nghỉ mát, hỗ trợ khám chữa bệnh...) không vượt quá 01 tháng lương bình quân thực tế thực hiện trong năm.') },
    @{ Step = 'Tham khảo ý kiến đại diện NLĐ và công bố công khai'; Actions = @('Tổ chức lấy ý kiến của tổ chức đại diện NLĐ tại cơ sở (Công đoàn cơ sở) bằng văn bản nếu có.', 'Ban hành Quyết định áp dụng Thang bảng lương & Quy chế lương thưởng, công bố công khai tại nơi làm việc và lưu tại doanh nghiệp (không còn bắt buộc nộp lên phòng LĐTBXH như trước đây).') },
    @{ Step = 'Kiểm tra chéo đồng bộ giữa HĐLĐ, Quy chế và Bảng lương'; Actions = @('Đảm bảo tên phụ cấp và điều kiện chi trả trên HĐLĐ khớp 100% với Quy chế lương thưởng.', 'Rà soát chứng từ thanh toán không dùng tiền mặt đối với các khoản chi đạt ngưỡng quy định thuế.') }
)
$Rules = @(
    'Điều kiện chi phí lương thưởng được trừ thuế TNDN (TT 96/2015/TT-BTC): Phải thực chi, có chứng từ hợp pháp, và mức hưởng + điều kiện hưởng phải được ghi cụ thể tại một trong các hồ sơ: HĐLĐ, Thỏa ước LĐTT, Quy chế tài chính hoặc Quy chế thưởng.',
    'Trần chi phí phúc lợi trực tiếp: Tổng chi phúc lợi/năm <= 01 tháng lương bình quân thực tế thực hiện trong năm tính thuế.',
    'Bậc 1 thang lương >= Mức lương tối thiểu vùng hiện hành tại địa bàn doanh nghiệp.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Thang bảng lương và Quy chế lương thưởng hợp lệ thuế'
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
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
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
