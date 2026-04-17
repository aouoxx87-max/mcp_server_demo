## MCP Server Demo

一个最小可运行的 Python MCP Server 示例，提供一个 `get_host_info` 工具，用于返回当前机器的基础信息。

## 功能

- `get_host_info`
- 返回 `hostname`
- 返回 `fqdn`
- 返回操作系统与架构信息
- 返回 Python 版本
- 返回主 IP 和 hostname 解析到的 IP 列表

## 环境要求

- Python `>=3.11`
- `uv`

## 安装依赖

```bash
uv sync
```

## 启动服务

```bash
uv run mcp-server-demo
```

也可以直接运行：

```bash
uv run python main.py
```

服务默认通过 `stdio` 提供 MCP 能力，适合被 MCP Client 以子进程方式拉起。
如果你只是直接在终端运行它，没有 MCP Client 连接，进程可能会很快退出，这属于 `stdio` 模式的正常行为。

## 工具返回示例

```json
{
  "hostname": "my-macbook",
  "fqdn": "my-macbook.local",
  "platform": "macOS-15.0-arm64-arm-64bit",
  "system": "Darwin",
  "release": "24.0.0",
  "machine": "arm64",
  "processor": "arm",
  "python_version": "3.14.3",
  "primary_ip": "192.168.1.10",
  "resolved_ips": [
    "127.0.0.1",
    "192.168.1.10"
  ]
}
```

## 后续扩展

- 增加磁盘、内存、CPU 核数等系统指标
- 增加白名单过滤，避免暴露敏感网络信息
- 增加单元测试或集成测试
