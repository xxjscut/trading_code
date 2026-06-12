# trading_code

一个轻量、可扩展的 Python 量化交易代码区。目前包含 CSV 行情读取、双均线策略、
只做多回测引擎、交易成本计算和基础测试。

> 风险提示：本项目仅用于研究和学习，不构成投资建议。回测结果不代表未来收益。

## 项目结构

```text
trading_code/
├── data/                 # 示例行情；私有数据放入 data/private/
├── src/trading_code/     # 核心代码
├── tests/                # 自动化测试
├── .env.example          # API 配置模板（不要提交真实密钥）
└── pyproject.toml
```

## 快速开始

```bash
cd trading_code
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
trading-code --csv data/sample_prices.csv --fast 3 --slow 5
python -m unittest discover -s tests -v
```

也可以不安装，直接运行：

```bash
PYTHONPATH=src python -m trading_code.cli --csv data/sample_prices.csv
```

CSV 至少需要 `date` 和 `close` 两列，并按日期升序排列。

## 上传到 GitHub

先在 GitHub 创建一个空仓库（不要预先添加 README），然后执行：

```bash
cd /home/holmes/codex_space/trading_code
git remote add origin https://github.com/<你的用户名>/trading_code.git
git branch -M main
git push -u origin main
```

以后每次更新代码：

```bash
git add .
git commit -m "描述本次修改"
git push
```

真实 API 密钥应写入 `.env`，该文件已被 `.gitignore` 排除。

