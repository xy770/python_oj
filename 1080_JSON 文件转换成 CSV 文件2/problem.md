# 1080: JSON 文件转换成 CSV 文件2

## Description

森森有一个 json 文件，她希望转换成 csv 文件。

请你帮她做一下吧。

## Input

输入多行，表示 json 文件。

## Output

输出多行，表示 csv 文件。注意第一行是键值的索引。具体输出格式可以参考样例。

## Sample Input

```text
[
    {
        "ID": "1",
        "info": "1",
        "target": "1"
    },
    {
        "ID": "0",
        "info": "-2",
        "target": "1"
    }
]
```

## Sample Output

```text
ID,info,target
1,1,1
0,-2,1
```

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1080
