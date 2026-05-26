#!/bin/bash
# Gateway状态检查脚本

echo "=== Gateway 状态检查 ==="

echo "检查Gateway服务..."
curl -s http://localhost:8080/health || echo "Gateway服务未响应"

echo ""
echo "检查Hermes服务..."
curl -s http://localhost:8081/health || echo "Hermes服务未响应"

echo ""
echo "检查Router连接..."
curl -s http://localhost:8080/router/status || echo "Router未响应"

echo ""
echo "=== 检查完成 ==="
