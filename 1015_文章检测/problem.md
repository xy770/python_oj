# 1015: 文章检测

## Description

给你一篇英文文章，请问你里面有多少个空格、数字字符、英文字母和其他字符。

## Input

输入多行文字，以 EOF 结束

每一行表示一个文章的段落

## Output

输出一行提示信息，具体格式见样例。

## Sample Input

```text
Python is a good language.
We all like it.
```

## Sample Output

```text
7 spaces, 0 numbers, 32 letters, 3 other characters.
```

## Hint

以 EOF 结束表示你需要处理一个异常 EOFError

多行文本应该这样读：

#!/usr/bin/python3

stopword = ''
stri = ''
try:
    for line in iter(input, stopword):
        stri += line + '\n'
except EOFError:
   pass
stri = stri[0:-1]
# do something...

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1015
