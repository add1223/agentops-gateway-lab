#!/usr/bin/env python3
# 文件名: scripts/test_channel.py
# 用途: 模拟四个 Agent 入口的消息发送

import subprocess
import sys

# 设置环境变量（从环境变量读取，不在代码中硬编码）
if 'DEEPSEEK_API_KEY' not in os.environ:
    raise ValueError("请设置环境变量 DEEPSEEK_API_KEY")

# PowerShell 完整路径
POWERSHELL_PATH = r'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe'

# 日志文件路径
LOG_FILE = 'logs/route_hit.log'

# 四个入口的测试消息
TEST_CASES = [
    {
        "name": "OC-DeepSeek (代码审查)",
        "message": "Review this code: def divide(a,b): return a/b",
        "expected_agent": "exp4-code-review"
    },
    {
        "name": "OC-Qwen (本地聊天)",
        "message": "Explain vector database",
        "expected_agent": "exp4-local-explain"
    },
    {
        "name": "任务规划",
        "message": "Plan a Python project structure",
        "expected_agent": "exp4-task-planning"
    },
    {
        "name": "安全审查",
        "message": "Check security of: os.system",
        "expected_agent": "exp4-safety-review"
    }
]

def send_message_cli(agent_id: str, message: str) -> dict:
    """使用 CLI 命令发送消息"""
    try:
        # 创建临时脚本文件
        temp_file = 'temp_test_' + agent_id + '.ps1'
        script_content = '''$env:DEEPSEEK_API_KEY = $using:env:DEEPSEEK_API_KEY
openclaw agent --agent ''' + agent_id + ''' --message "''' + message + '''" --local
'''
        # 写入临时脚本
        with open(temp_file, 'w', encoding='utf-8') as f:
            f.write(script_content)
        
        # 执行脚本，使用 UTF-8 编码
        result = subprocess.run(
            [POWERSHELL_PATH, '-ExecutionPolicy', 'Bypass', '-File', temp_file],
            capture_output=True,
            text=True,
            timeout=180,
            encoding='utf-8',
            errors='replace'
        )
        
        # 清理临时文件
        if os.path.exists(temp_file):
            os.remove(temp_file)
        
        # 处理可能的 None 值
        stdout = result.stdout if result.stdout else ""
        stderr = result.stderr if result.stderr else ""
        return {"status": result.returncode, "response": stdout + stderr}
    except subprocess.TimeoutExpired:
        return {"status": -1, "response": "Timeout"}
    except Exception as e:
        return {"status": -2, "response": str(e)}

def log_message(msg):
    """写入日志文件"""
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(msg + '\n')

def main():
    # 清空日志文件
    with open(LOG_FILE, 'w', encoding='utf-8') as f:
        f.write('')
    
    banner = "=" * 70
    log_message(banner)
    log_message("AgentOps Gateway 测试 - 模拟四个入口")
    log_message(banner)
    
    for case in TEST_CASES:
        log_message(f"\n[发送] 测试: {case['name']}")
        log_message(f"   消息: {case['message']}")
        log_message(f"   期望 Agent: {case['expected_agent']}")
        log_message("   等待响应...")
        
        result = send_message_cli(case['expected_agent'], case['message'])
        
        if result['status'] == 0:
            log_message(f"   [OK] 响应成功")
            log_message(f"   响应内容:\n{result['response']}")
        else:
            log_message(f"   [ERR] 错误码: {result['status']}")
            log_message(f"   错误信息: {result['response'][:200]}")
    
    log_message("\n" + banner)
    
    # 同时输出到控制台（使用 ASCII 安全输出）
    print(banner)
    print("测试完成，结果已保存到 logs/route_hit.log")
    print(banner)

if __name__ == "__main__":
    main()