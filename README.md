# py8w

## 这是什么

我学 Python 的练习仓库，每天一个 `dayNN.py`。

## 环境

| 项 | 版本 | 怎么验 |
|---|---|---|
| 操作系统 | Windows 10/11 | — |
| Shell | PowerShell 7.7.0 | `$PSVersionTable.PSVersion` |
| Python | 3.11.9 | `python -V` |
| 包管理器 | pip（随 venv 提供） | `python -m pip --version` |

## 装起来

```powershell
cd D:\Project\py8w
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

装完自验两步：

```powershell
python -c "import sys; print(sys.prefix)"
python -m pip freeze
```

第一条输出里必须出现 `.venv`。第二条必须正好 5 行：

```
certifi==2026.10.23
charset-normalizer==3.5.2
idna==3.20
requests==2.34.2
urllib3==2.8.0
```

## 跑起来

```powershell
python .\safe_load_v2.py
```

实际输出：

```
共4条有效数据
    张三: 88
    李四: 95
    王五: 72
    赵六: 60
```

## 已知前提 / 限制

- `day16.py` 需要联网（请求 jsonplaceholder），断网会失败。
- `day17.py` / `day18.py` 抓真实站点，站点改版内容就会变，不能当回归基线。
- `data/`、`tmp_test/`、`tmp_day18/`、`.venv/` 是运行生成物，已在 `.gitignore` 里。
- 其余脚本只用标准库，离线可跑。

## 目录说明

| 文件 | 干什么 |
|---|---|
| `hello.py` | 第一个程序 |
| `day7/r_*.py` | 盲写重做的五个程序 |
| `scores.txt` | 4 行测试数据（张三,88 等） |
| `safe_load_v2.py` | 用 csv 模块安全读取，坏行跳过并报行号 |
| `note.md` | 按天追加的踩坑记录 |
| `requirements.txt` | 依赖配方，由 `pip freeze` 生成 |
