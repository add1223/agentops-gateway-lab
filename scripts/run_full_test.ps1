# 文件名: scripts/run_full_test.ps1
# 用途: 一键验证所有 Agent 入口

Write-Host "======================================================================" -ForegroundColor Cyan
Write-Host "AgentOps Gateway Full Test" -ForegroundColor Cyan
Write-Host "======================================================================" -ForegroundColor Cyan

# 测试1: OpenClaw Gateway 健康检查
Write-Host "`n[1] Check OpenClaw Gateway..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8080/health" -Method Get -TimeoutSec 5
    Write-Host "    [OK] Gateway is running" -ForegroundColor Green
} catch {
    Write-Host "    [FAIL] Gateway not responding" -ForegroundColor Red
    exit 1
}

# 测试2: 路由测试用例
$testCases = @(
    @{Name = "OC-DeepSeek (Code Review)"; Message = "/code def add(a,b): return a+b"}
    @{Name = "OC-Qwen (Local Chat)"; Message = "/chat What is RAG?"}
    @{Name = "Task Planning"; Message = "/plan Create a Python project structure"}
    @{Name = "Safety Review"; Message = "/safety eval(input()) security issue?"}
    @{Name = "Unknown Route"; Message = "/unknown test error handling"}
)

Write-Host "`n[2] Test Router..." -ForegroundColor Yellow
foreach ($case in $testCases) {
    Write-Host "    [SEND] $($case.Name)" -ForegroundColor Gray
    $body = @{
        message = $case.Message
        user_id = "test_user"
        channel_id = "test_channel"
    } | ConvertTo-Json

    try {
        $resp = Invoke-RestMethod -Uri "http://localhost:8080/webhook" -Method Post -Body $body -ContentType "application/json" -TimeoutSec 60
        $shortResp = if ($resp.response.Length -gt 100) { $resp.response.Substring(0, 100) + "..." } else { $resp.response }
        Write-Host "        [OK] $shortResp" -ForegroundColor Green
    } catch {
        Write-Host "        [FAIL] Error: $($_.Exception.Message)" -ForegroundColor Red
    }
}

# 测试3: Hermes Agent
Write-Host "`n[3] Test Hermes Agent..." -ForegroundColor Yellow
try {
    $dsResult = hermes agent run hermes-exp4-deepseek --input "write hello world" 2>&1
    Write-Host "    [OK] hermes-exp4-deepseek responded" -ForegroundColor Green
} catch {
    Write-Host "    [WARN] Hermes not installed or not configured, skipping" -ForegroundColor Yellow
}

Write-Host "`n======================================================================" -ForegroundColor Cyan
Write-Host "Test Complete" -ForegroundColor Cyan
Write-Host "======================================================================" -ForegroundColor Cyan