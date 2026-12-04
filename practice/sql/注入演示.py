"""SQL 注入演示 —— 全程在本机内存里，不连任何网站。

它做的事情：
    1. 造一个只有两行的小用户表
    2. 用「字符串拼接」写一个登录函数（这是错误写法）
    3. 正常登录一次 → 成功
    4. 用注入语句登录 → 不用密码也能进去
    5. 换成参数化查询（正确写法），同一个注入语句 → 失败
    6. 再演示数字型注入（不带引号也能中招）

跑法：
    python 注入演示.py
"""

import sqlite3


def build_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, pwd TEXT, role TEXT)")
    conn.executemany(
        "INSERT INTO users (name, pwd, role) VALUES (?,?,?)",
        [("admin", "sup3r-s3cret", "admin"), ("alice", "123456", "user")],
    )
    return conn


def vulnerable_login(conn, name, pwd):
    """❌ 错误示范：把用户输入直接拼进 SQL。"""
    sql = f"SELECT id, name, role FROM users WHERE name = '{name}' AND pwd = '{pwd}'"
    print(f"  实际执行的 SQL: {sql}")
    return conn.execute(sql).fetchall()


def safe_login(conn, name, pwd):
    """✅ 正确示范：用 ? 占位符，值单独传。"""
    sql = "SELECT id, name, role FROM users WHERE name = ? AND pwd = ?"
    print(f"  实际执行的 SQL: {sql}   ← 参数: {(name, pwd)}")
    return conn.execute(sql, (name, pwd)).fetchall()


def vulnerable_by_id(conn, uid):
    """❌ 数字型：看着"反正是数字不用加引号"，实际更危险（连引号都省了）。"""
    sql = f"SELECT id, name, role FROM users WHERE id = {uid}"
    print(f"  实际执行的 SQL: {sql}")
    return conn.execute(sql).fetchall()


def show(title, rows):
    print(f"  结果: {rows if rows else '（空）'}")
    print(f"  → {title}\n")


def main():
    print("=" * 62)
    print("一、正常登录（拼接写法，但输入正常）")
    print("=" * 62)
    conn = build_db()
    rows = vulnerable_login(conn, "alice", "123456")
    show("密码对，登录成功", rows)

    print("=" * 62)
    print("二、注入：不知道密码，也能当 admin")
    print("=" * 62)
    payload = "' OR '1'='1' --"
    print(f"用户名输入: {payload}")
    rows = vulnerable_login(conn, payload, "随便填")
    show("WHERE 变成恒真，返回第一行（admin）—— 登录绕过", rows)

    print("=" * 62)
    print("三、注入还能「读别的表」（UNION）")
    print("=" * 62)
    payload = "' UNION SELECT id, pwd, role FROM users --"
    print(f"用户名输入: {payload}")
    rows = vulnerable_login(conn, payload, "x")
    show("把密码原文一起捞出来（真实环境里就是拖库）", rows[:4])

    print("=" * 62)
    print("四、数字型注入：连单引号都不需要")
    print("=" * 62)
    print("URL: /user?id=1 OR 1=1")
    rows = vulnerable_by_id(conn, "1 OR 1=1")
    show("整张表被读出来", rows)

    print("=" * 62)
    print("五、换成参数化查询，同一个注入语句彻底失效")
    print("=" * 62)
    print(f"用户名输入: {payload}")
    rows = safe_login(conn, "' OR '1'='1' --", "随便填")
    show("它只是一个普通字符串，找不到这个用户名 → 空", rows)

    print("=" * 62)
    print("结论")
    print("=" * 62)
    print("  1. 注入的本质是：用户输入被当成 SQL 代码，而不是数据")
    print("  2. 加引号、转义单引号、过滤关键字都不够（数字型、宽字节、编码绕过）")
    print("  3. 唯一可靠的做法：参数化查询（? / $1 占位符），值永远不拼进 SQL")
    print("  4. 动态条件（比如可选筛选）要拼的是固定片段，值仍然走 bind")


if __name__ == "__main__":
    main()
