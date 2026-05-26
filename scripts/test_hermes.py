#!/usr/bin/env python3
# 文件名: scripts/test_hermes.py
# 用途: 测试 Hermes 双 Agent 入口

import subprocess
import json

HERMES_AGENTS = [
    {
        "name": "hermes-exp4-deepseek",
        "prompt": "写一个 Python 快速排序算法",
        "description": "云端代码专家"
    },
    {
        "name": "hermes-exp4-qwen",
        "prompt": "什么是 embedding？请简要解释",
        "description": "本地知识助手"
    }
]

def run_hermes(agent_name: str, prompt: str) -> str:
    """运行 Hermes Agent"""
    cmd = [
        "hermes", "agent", "run", agent_name,
        "--input", prompt,
        "--format", "json"
    ]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            return result.stdout
        else:
            return f"Error: {result.stderr}"
    except Exception as e:
        return f"Exception: {str(e)}"

def main():
    print("=" * 70)
    print("Hermes 双 Agent 测试")
    print("=" * 70)

    for agent in HERMES_AGENTS:
        print(f"\nAgent: {agent['name']} ({agent['description']})")
        print(f"   问题: {agent['prompt'][:60]}...")

        response = run_hermes(agent['name'], agent['prompt'])
        print(f"   响应: {response[:300]}...")

    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()