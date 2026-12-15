# 1022: CSV 文件解析

## Description

森森喜欢将 CSV 文件打开看看，但是当她看到的文件里面都有好多逗号的时候，她觉得很不舒服。

她需要你去把一个 CSV 文件的逗号去掉并换成 \t 。

请你帮帮她吧。

## Input

输入多行，表示一个 CSV 文件。

## Output

输出多行，表示你的输出。注意逗号都需要换成 \t 。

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
city	 a	 b	 c
bj	 1	 2	 3
xa	 2	 3	 4
gz	 3	 4	 5
cq	 1	 2	 2
```

## Hint

这个题虽然提到csv ，逗号分隔值，但并不是用文件形式去读取一个真正的csv文件，只是从键盘上输入了一行包含有逗号的字符串而已，来模拟从csv文件读取一行内容。

	这个题，每一行后面加一个 \t 基本就没啥问题了

也可以使用正则库re 来解决问题

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1022
