# Agent-develop

[![GitHub stars](https://img.shields.io/github/stars/Luomicx/Agent-develop?style=flat-square)](https://github.com/Luomicx/Agent-develop/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/Luomicx/Agent-develop?style=flat-square)](https://github.com/Luomicx/Agent-develop/network)
[![License](https://img.shields.io/github/license/Luomicx/Agent-develop?style=flat-square)](https://github.com/Luomicx/Agent-develop/blob/main/LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue?style=flat-square)](https://www.python.org/)

## 简介

`Agent-develop` 是一个用于演示 **LangChain** 与 **OpenRouter** 集成的示例项目。它展示了如何使用环境变量加载 API 密钥、创建 `ChatOpenRouter` 实例并调用模型进行自然语言生成。

## 快速开始

### 前置条件

- Python 3.10 或以上
- 已在 `config/.env` 中配置 `OPENROUTER_API_KEY`

### 安装依赖

```bash
pip install -r requirements.txt
```

> 如果项目使用 `poetry` 或 `pipenv`，请相应地执行 `poetry install` 或 `pipenv install`。

### 运行示例

```bash
python src/test_llm_use.py
```

该脚本会调用 OpenRouter 上的 `tencent/hy3-preview:free` 模型并输出对 “怎么评价人工智能” 的回答。

## 项目结构

```
├─ config/
│   └─ .env.example      # 环境变量示例
├─ src/
│   ├─ test_llm_use.py   # 示例代码
│   └─ ...               # 其他测试脚本
├─ .gitignore
├─ pyproject.toml
└─ README.md
```

## 贡献

欢迎提交 **Issue** 或 **Pull Request**。在提交之前，请确保代码通过了项目的 pre‑commit 检查：

```bash
pre-commit run --all-files
```

## 许可证

本项目采用 **MIT License**，详情请参阅 [LICENSE](https://github.com/Luomicx/Agent-develop/blob/main/LICENSE) 文件。

---

_此 README 由自动化脚本生成，包含常用的 GitHub 徽章和项目说明。_
