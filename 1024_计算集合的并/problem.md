# 1024: 计算集合的并

## Description

森森喜欢求两个集合的并，请你帮她求一下吧。

## Input

输入两行，每行表示一个集合，每个集合的元素（均为数字）以一个空格分隔。

## Output

输出一行表示集合。

## Sample Input

```text
1 2 3 4 5 6 7
2 8 9 18 28
```

## Sample Output

```text
{1, 2, 3, 4, 5, 6, 7, 8, 9, 18, 28}
```

## Hint

2020.5.12 补充

这个题考了集合操作方法

集合元素 默认是没有顺序的，但测试样例输出 有一定顺序 难点在这里

考虑下面 map函数和input函数的使用方法

set(map(int,input().split()))

利用集合操作符号 a|b 这样来做

详解Python集合数据类型

https://baijiahao.baidu.com/s?id=1616476736054541454&wfr=spider&for=pc

Python-集合数据类型内置方法

https://www.lagou.com/lgeduarticle/34356.html

Python数据类型之集合 - 简书

https://www.jianshu.com/p/624e676297d6

python数据类型 集合set(无序)_Python_Firtslei的博客-CSDN博客

https://blog.csdn.net/Firtslei/article/details/80218045

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1024
