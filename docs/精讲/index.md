# Python 精讲 · 配合 Python-100-Days 的逐行讲解

## 这份东西解决什么问题

原文（[Python-100-Days](https://github.com/jackfrued/Python-100-Days)）写得很全，但它是**教材**：一段话里塞了好几个新概念，代码块动辄 30 行。零基础读到第三课就开始"字都认识、连起来不懂"。

这份的定位是**讲解**，只做四件事：

1. **对应章节**：告诉你这课对应原文哪一天，原文可以当字典查
2. **逐行**：每行代码运行时到底发生了什么（不是"这行是什么意思"，是"运行时它做了什么"）
3. **函数速查**：每个出现的函数——作用 / 参数 / 返回什么 / 最容易踩的坑
4. **怎么用**：这段语法在真实脚本里长什么样

## 三条自我约束

- 每个示例 **不超过 12 行**
- 一次只引入**一个新概念**，其余全部用学过的
- 每课结尾 3 道题，**必须自己敲一遍**

## 关于原文版权（重要）

`jackfrued/Python-100-Days` **没有 LICENSE 文件**，按 GitHub 规则等于「保留所有权利」。

所以这份文档的做法是：

- ❌ 不整段复制原文的文字和代码
- ✅ 只写**自己的讲解和自己的示例**
- ✅ 给原文的**链接**，让你自己去对
- ✅ 原样引用的只有常识级片段（比如 `print("hello")`）

## 进度

| 课 | 主题 | 对应原文 |
|---|---|---|
| [01](01-变量与类型.md) ✅ | 变量、类型、`print` / `input` / `type` / `int` | [Day02](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/02.第一个Python程序.md) · [Day03](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/03.Python语言中的变量.md) · [Day04](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/04.Python语言中的运算符.md) |
| [02](02-分支.md) ✅ | 分支 `if` | [Day05](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/05.分支结构.md) |
| [03](03-循环.md) ✅ | 循环 `for` / `while` | [Day06](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/06.循环结构.md) |
| [04](04-列表.md) ✅ | 列表 | [Day08](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/08.常用数据结构之列表-1.md) |
| [05](05-字符串.md) ✅ | 字符串 | [Day11](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/11.常用数据结构之字符串.md) |
| [06](06-字典.md) ✅ | 字典 | [Day13](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/13.常用数据结构之字典.md) |
| [07](07-函数.md) ✅ | 函数 | [Day14](https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/14.函数和模块.md) |

> 7 课已全部写完，共约 2.6 万字。**面向对象（Day18–20）先不碰**——脚本里几乎用不到。
