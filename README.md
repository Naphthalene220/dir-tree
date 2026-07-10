# dir-tree

生成指定目录的文件树，保存为 `tree.txt`。

## 用法

```bash
python3 gen_tree.py /path/to/folder     # 指定目录
python3 gen_tree.py                      # 默认当前目录
```

## 排除规则

脚本会自动跳过以下内容：

- 隐藏文件/目录（以 `.` 开头，含 `.git`）
- `node_modules`
- `__pycache__`

可在脚本顶部的 `EXCLUDE_DIRS` 集合中自定义额外排除项。

## 输出示例

```
project/
├── src/
│   ├── utils/
│   │   └── helper.py
│   └── main.py
├── tests/
│   └── test_main.py
└── README.md
```

输出文件 `tree.txt` 固定覆盖写入目标目录中。
