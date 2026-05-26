# 文件名: scripts/test_channel.ps1
# 用途: 测试四个 Agent 入口

Write-Host "=" * 70
Write-Host "AgentOps Gateway 测试 - 模拟四个入口"
Write-Host "=" * 70

# Test 1: Code Review
Write-Host "`n=== Test 1: Code Review ==="
Write-Host "Agent: exp4-code-review"
& openclaw agent --agent exp4-code-review --message "Review this code: def divide(a,b): return a/b" --local 2>&1

# Test 2: Local Explain
Write-Host "`n=== Test 2: Local Explain ==="
Write-Host "Agent: exp4-local-explain"
& openclaw agent --agent exp4-local-explain --message "Explain vector database" --local 2>&1

# Test 3: Task Planning
Write-Host "`n=== Test 3: Task Planning ==="
Write-Host "Agent: exp4-task-planning"
& openclaw agent --agent exp4-task-planning --message "Plan a Python project structure" --local 2>&1

# Test 4: Safety Review
Write-Host "`n=== Test 4: Safety Review ==="
Write-Host "Agent: exp4-safety-review"
& openclaw agent --agent exp4-safety-review --message "Check security of: os.system('rm -rf /')" --local 2>&1

Write-Host "`n=== Done ==="