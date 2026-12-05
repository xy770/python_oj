# python_oj

西安电子科技大学 Python OJ（python.xidian.edu.cn）的练习代码。

## 结构

```text
python_oj/
├── A+B Problem/
│   ├── main.py          # 自己的代码
│   ├── problem.md       # 题目描述
│   └── .poj.json        # 题号、标题、语言
├── 1008_最大公约数/
└── ...
```

## 工作流

```bash
poj                  # TUI：j/k 移动，/ 搜索，Enter 打开，v 可视，:q 退出
poj open 1008        # 用 Vim 打开指定题
```

Vim 里：

```text
Space r     运行
Space d     pdb
Space F     ruff format
Space l     ruff check
Space u     提交（手动填验证码）
```

提交并 `Accepted` 后，`poj` 会自动：

```bash
git add -A
git commit -m "poj: <题号> <标题> Accepted"
git push
```

手动同步：

```bash
poj sync
```

如果不想自动推送：

```bash
POJ_GIT=0 poj
```

## 注意

- `.venv/`、`__pycache__/` 不会提交
- 题目描述 `problem.md` 来自 OJ 页面
- 不包含账号、密码、cookie
