# 1042: 星号三角形

## Description

读入一个整数N，N是奇数，输出由星号字符组成的等边三角形，要求：

第1行1个星号，第2行3个星号，第3行5个星号，依次类推，最后一行共 N 个星号。

## Input

一行一个整数，表示 N (N ≤ 30) 且 N 是奇数

## Output

输出题目要求的三角形

## Sample Input

```text
3
```

## Sample Output

```text
*
***
```

## Hint

输出一个字符矩阵, 不输出星号的地方也要输出空格补全

![image](https://python.xidian.edu.cn/upload/image/20261218/20261218192010_82486.png)

建议 Python 字符串的操作方法str.center() 来做，用range(M,N,K）产生奇数序列

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1042
