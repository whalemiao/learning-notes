# SQL 当工具用 · 7 课

> 目标：**不是当 DBA**，而是能对着自己的数据库把话说清楚——查数据、统计、改状态、加字段。

## 怎么用这份东西

1. 每课 15 分钟：读 SQL → 看结果 → 自己敲一遍
2. 练习全部基于**你自己的博客数据库**（Cloudflare D1），不是教程里的假数据
3. 只学 **SQLite 语法**（D1 就是 SQLite），别背 MySQL 那套

## 你的真实表（profile-site/worker/schema.sql）

| 表 | 存什么 | 关键列 |
|---|---|---|
| `messages` | 留言板 | `id` `name` `content` `status` `likes` `reply` `created_at` |
| `images` | 图片（base64） | `id` `token` `mime` `size` `created_at` |
| `gallery` | 相册条目 | `id` `image_id` `title` `sort` |
| `visits` | 访问统计 | 见 schema |

## 先搞清楚：SQL 到底在哪打？

SQL **本身不是能双击运行的软件**，它是一门"跟数据库说话"的语言。要跑 SQL，你需要一个**客户端**，连上一个**数据库**。

好消息：SQLite 的"数据库"就是**一个文件**（`.db`），不需要装服务、不需要账号密码。

下面三种方式，任选一种：

> 下面几条 SQL 现在看不懂没关系——[第 01 课](01-查询.md)会把第一句**逐词拆开**讲。

### 方式 A：用 Python（你已经会了，零安装）

```python
import sqlite3
conn = sqlite3.connect("练习库.db")
for row in conn.execute("SELECT * FROM messages LIMIT 5"):
    print(row)
```

### 方式 B：用我给你写的交互工具（最像"写一行看一行"）

```bash
cd learning-notes/practice/sql
python 跑SQL.py
```

然后粘 SQL 回车：

```
SQL> SELECT name, COUNT(*) AS 条数 FROM messages GROUP BY name ORDER BY 2 DESC;
```

### 方式 C：图形界面（点开就有表格）

装 [DB Browser for SQLite](https://sqlitebrowser.org/)（免费、绿色），
打开 `practice/sql/练习库.db` → 切到「执行 SQL」标签 → 粘 SQL → 按 `F5`（或 Ctrl+Enter）。

---

## 练习库已经给你建好了

```
learning-notes/practice/sql/
├── 生成练习库.py      # 重新生成（--reset 清空重造）
├── 跑SQL.py           # 交互式客户端
└── 练习库.db          # 40 条留言 + 5 张图 + 4 条相册
```

里面的表和博客一致：`messages` / `images` / `gallery`。

## 怎么跑（对着真实博客库）

## 怎么跑

```bash
cd profile-site/worker

# 本地库（migrations 跑过之后）
npx wrangler d1 execute profile-db --local --command "SELECT * FROM messages LIMIT 5"

# 线上库（加 --remote，小心写操作）
npx wrangler d1 execute profile-db --remote --command "SELECT COUNT(*) FROM messages"
```

不想装 wrangler 也行：用 Python 的 `sqlite3` 建个同名表练，语法一模一样。

## 7 课

| 课 | 主题 | 你会学到 |
|---|---|---|
| [01](01-查询.md) | `SELECT` / `WHERE` | 把想看的行挑出来 |
| [02](02-排序与截断.md) | `ORDER BY` / `LIMIT` | 最新 5 条、最大 10 个 |
| [03](03-汇总.md) | `COUNT` / `SUM` / `AVG` / `MAX` | 一共多少、平均多少 |
| [04](04-分组.md) | `GROUP BY` / `HAVING` | 按人、按天统计 |
| [05](05-增删改.md) | `INSERT` / `UPDATE` / `DELETE` | 改数据（含安全流程） |
| [06](06-表结构.md) | `CREATE TABLE` / `NULL` / 索引 | 加字段、理解约束 |
| [07](07-多表.md) | `JOIN` | 两张表拼起来 |
| [08](08-注入与防御.md) | 附录 · SQL 注入 | 一眼看出哪行代码会出事（含本机演示脚本） |
| [练习题](练习题.md) | **20 题** | 分三档，每题带预期结果，可以自检 |

## 三条铁律

1. **改数据前先 `SELECT`**：先看会命中几行，再把 `SELECT *` 换成 `DELETE`
2. **永远别写没有 `WHERE` 的 `UPDATE` / `DELETE`**
3. **`NULL` 不能用 `=` 判断**，要用 `IS NULL`

> 不需要学：执行计划、存储过程、触发器、窗口函数、分库分表。用不到，学了会忘。
