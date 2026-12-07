# 1079: JSON 文件转换成 CSV 文件

## Description

森森有一个 json 文件，她希望转换成 csv 文件。

请你帮她做一下吧。

## Input

输入一行，表示 json 文件。

## Output

输出多行，表示 csv 文件。注意第一行是键值的索引。具体输出格式可以参考样例。

## Sample Input

```text
[{"ID": "1","info": "1","target": "1"},{"ID": "0","info": "-2","target": "1"}]
```

## Sample Output

```text
ID,info,target
1,1,1
0,-2,1
```

## Hint

这道题需要了解JSON知识

需要看看嵩天老师教材 P204页  7.6-7.7节 json库的使用

Python JSON | 菜鸟教程

https://www.runoob.com/python/python-json.html

python基础之JSON标准库_json_chinaltx的博客-CSDN博客

https://blog.csdn.net/chinaltx/article/details/86587435

Python中json模块的load/loads方法实战及参数详解

	https://blog.csdn.net/daerzei/article/details/100598901

	思考题：如果 JSON 文件是多行应该如何处理？

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1079
