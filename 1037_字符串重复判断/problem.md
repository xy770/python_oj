# 1037: 字符串重复判断

## Description

从一篇文章中取出 N 个字符串，这 N 个字符串构成一个数组（列表） A，假设每个字符串只包含小写字母，返回由数组 A 中每个字符串都包含的字符构成的字符串，字符串中的字母都按照字母序排列。

## Input

输入一个列表，每个字符串都是由引号括起来的。

## Output

输出一个符合题意的字符串，注意这个字符串包含双引号"。

## Sample Input

```text
['bella', 'label', 'roller']
```

## Sample Output

```text
"ell"
```

## Hint

本题需要使用 ast 库的 literal_eval 方法来读入列表，参考资料：

https://blog.csdn.net/sinat_33924041/article/details/88350569

	另外，本题还需要使用 sort() 函数进行排序。

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1037
