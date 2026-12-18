# 1029: CSV 文件转换成 JSON 文件

## Description

森森有一个 csv 文件，她希望转换成 json 文件。

请你帮她做一下吧。

## Input

输入多行，表示 csv 文件。

## Output

输出多行，表示 json 文件。

## Sample Input

```text
city, a, b, c
bj, 1, 2, 3
xa, 2, 3, 4
gz, 3, 4, 5
cq, 1, 2, 2
```

## Sample Output

```text
[
    {
        " a": " 1",
        " b": " 2",
        " c": " 3",
        "city": "bj"
    },
    {
        " a": " 2",
        " b": " 3",
        " c": " 4",
        "city": "xa"
    },
    {
        " a": " 3",
        " b": " 4",
        " c": " 5",
        "city": "gz"
    },
    {
        " a": " 1",
        " b": " 2",
        " c": " 2",
        "city": "cq"
    }
]
```

## Hint

提示

这道题需要了解JSON知识

需要看看嵩天老师教材 P204页  7.6-7.7节 json库的使用

Python JSON | 菜鸟教程

https://www.runoob.com/python/python-json.html

python基础之JSON标准库_json_chinaltx的博客-CSDN博客

https://blog.csdn.net/chinaltx/article/details/86587435

关于json.dumps中的参数，例如ensure_ascii_json_忆薇的博客-CSDN博客

  https://blog.csdn.net/liangxy2014/article/details/78985057

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1029
