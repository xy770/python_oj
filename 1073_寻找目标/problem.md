# 1073: 寻找目标

## Description

在实际应用过程中，使用者对特定行感兴趣。因此需要将这些行提取出来。那么如何提取呢？

在本题中，会给你一个 CSV 文件，你需要将这个文件中 target 列值为 1 的行提取出来，来做进一步的处理。

在提取出来的过程中需要进行检验结果，请你输出这些行来展示这些结果。

## Input

输入一个 CSV 文件，这个文件表现为一个多行的输入，如题目所示。

## Output

输出这个文件满足题意的行。注意需要输出的行也是一些满足 CSV 文件要求的行。这些行需要按照文件顺序进行输出。

如果文件不含有 target 的列，请输出 "File is not OK!" （不含引号）

## Sample Input

```text
SD,FP,target
1,name,1
2,Useless,0
```

## Sample Output

```text
1,name,1
```

## Hint

样例输出2：

1, 2, 3
4, 5, 6

样例输出2：

File is not OK!

	注意：

	1. 文件列名会出现空格。出现部分答案错误的同学请注意一下 CSV 文件格式的定义。

	2. target 列不一定在最后一列！

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1073
