"""一个最小的"SQL 客户端"：粘一条 SQL，回车，看结果。

用法：
    python 跑SQL.py

    SQL> SELECT name, COUNT(*) FROM messages GROUP BY name ORDER BY 2 DESC
    name    | COUNT(*)
    --------+---------
    小明    | 10
    路人甲  | 8
    ...

    SQL> exit          # 退出

特点：
- 支持多行（一行没写完不会执行，以分号结尾才跑；不写分号也行，单行直接跑）
- 只读也能改（INSERT/UPDATE/DELETE 会真的写进 练习库.db）
- 出错只打印错误，不退出
"""

import os
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "练习库.db")


def print_rows(cols, rows):
    if not rows:
        print("（0 行）\n")
        return
    # 用字符串宽度对齐：中文按 2 个宽度算
    def width(s):
        return sum(2 if ord(ch) > 127 else 1 for ch in str(s))

    cells = [[str(c) for c in cols]] + [[str(v) for v in r] for r in rows]
    W = [max(width(row[i]) for row in cells) for i in range(len(cols))]

    def line(row):
        return " | ".join(c + " " * (W[i] - width(c)) for i, c in enumerate(row))

    print(line(cells[0]))
    print("-+-".join("-" * w for w in W))
    for r in cells[1:]:
        print(line(r))
    print(f"（{len(rows)} 行）\n")


def main():
    if not os.path.exists(DB):
        print(f"找不到 {DB}\n先跑一次：python 生成练习库.py")
        return

    conn = sqlite3.connect(DB)
    conn.row_factory = None
    print(f"已连接：{DB}")
    print("粘一条 SQL 回车（exit 退出）\n")

    buf = []
    while True:
        try:
            prompt = "SQL> " if not buf else "  -> "
            line = input(prompt)
        except (EOFError, KeyboardInterrupt):
            print()
            break

        s = line.strip()
        if not buf and s.lower() in ("exit", "quit", "\\q"):
            break
        if not s and not buf:
            continue

        buf.append(line)
        raw = " ".join(buf).strip()
        if not raw.endswith(";"):
            continue                      # 没写完，继续等
        sql = raw[:-1].strip()
        buf = []

        try:
            cur = conn.execute(sql)
            if cur.description:           # 有结果集（SELECT / PRAGMA）
                print_rows([d[0] for d in cur.description], cur.fetchall())
            else:                         # INSERT / UPDATE / DELETE
                conn.commit()
                print(f"OK，影响 {cur.rowcount} 行\n")
        except sqlite3.Error as e:
            print(f"SQL 错误：{e}\n")

    conn.close()


if __name__ == "__main__":
    main()
