# 1085: RGB 和十六进制颜色字符串转换

## Description

将 #FFFFFF 和 rgb(255, 255, 255) 两种形式的字符串进行相互转换。

## Input

输入多行，每一行形如题目中的字符串。

保证字符串形如 #[num1][num2][num3] 或者 rgb([num1], [num2], [num3])。

## Output

对于对应的输入，输出另一种格式的字符串。

## Sample Input

```text
#FFFFFF
rgb(255, 255, 255)
```

## Sample Output

```text
rgb(255, 255, 255)
#FFFFFF
```

## Hint

本题既可以使用 re 库，也可以手写处理模块。在手写处理模块的时候，请注意空格等的处理。

---

题目链接：https://python.xidian.edu.cn/problem.php?id=1085
