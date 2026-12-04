"""生成《SQL 当工具用·7 课》的练习库。

用法：
    python 生成练习库.py

跑完会得到同目录下的 `练习库.db`（一个文件就是一个数据库，不用装服务）。

想重来一遍（清空重造）：
    python 生成练习库.py --reset
"""

import os
import random
import sqlite3
import sys
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "练习库.db")

# 和 profile-site/worker/schema.sql 对齐的简化版（去掉图片 base64）
SCHEMA = """
DROP TABLE IF EXISTS messages;
DROP TABLE IF EXISTS images;
DROP TABLE IF EXISTS gallery;

CREATE TABLE messages (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  name       TEXT NOT NULL,
  content    TEXT NOT NULL,
  image_id   INTEGER,
  status     TEXT NOT NULL DEFAULT 'approved',
  reply      TEXT,
  replied_at TIMESTAMP,
  likes      INTEGER NOT NULL DEFAULT 0,
  parent_id  INTEGER,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE images (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  token      TEXT NOT NULL,
  mime       TEXT NOT NULL,
  size       INTEGER NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE gallery (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  image_id   INTEGER NOT NULL,
  title      TEXT,
  note       TEXT,
  sort       INTEGER NOT NULL DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

NAMES = ["小明", "小红", "路人甲", "阿强", "游客", "猫猫头"]
WORDS = ["好耶", "这个风洞不错", "建议加个圆柱", "手机有点卡", "烟线终于不糊了",
         "河道会不会拐弯", "涡街看得很清楚", "希望能导出视频", "界面挺好看", "顶一个"]
STATUS = ["approved", "approved", "approved", "pending"]


def main():
    if os.path.exists(DB) and "--reset" not in sys.argv:
        print(f"已存在：{DB}\n要重建请加 --reset")
        return

    conn = sqlite3.connect(DB)
    conn.executescript(SCHEMA)

    random.seed(42)
    base = datetime(2026, 11, 1, 9, 0, 0)

    # 5 张图
    for i in range(1, 6):
        conn.execute(
            "INSERT INTO images (token, mime, size, created_at) VALUES (?,?,?,?)",
            (f"tok{i:03d}", "image/webp", random.randint(20_000, 300_000),
             (base + timedelta(days=i)).strftime("%Y-%m-%d %H:%M:%S")),
        )

    # 40 条留言
    for i in range(1, 41):
        name = random.choice(NAMES)
        content = random.choice(WORDS)
        status = random.choice(STATUS)
        likes = random.choice([0, 0, 1, 2, 3, 5, 8, 13, 21])
        # 约 1/4 的留言带图
        image_id = random.randint(1, 5) if i % 4 == 0 else None
        created = base + timedelta(days=random.randint(0, 30),
                                   hours=random.randint(0, 12),
                                   minutes=random.randint(0, 59))
        reply = "谢谢反馈！" if status == "approved" and i % 5 == 0 else None
        replied_at = (created + timedelta(hours=3)).strftime("%Y-%m-%d %H:%M:%S") if reply else None
        conn.execute(
            """INSERT INTO messages
               (name, content, image_id, status, reply, replied_at, likes, created_at)
               VALUES (?,?,?,?,?,?,?,?)""",
            (name, content, image_id, status, reply, replied_at, likes,
             created.strftime("%Y-%m-%d %H:%M:%S")),
        )

    # 4 条相册
    for i in range(1, 5):
        conn.execute(
            "INSERT INTO gallery (image_id, title, note, sort) VALUES (?,?,?,?)",
            (i, f"作品 {i}", "随手拍的" if i % 2 else None, (5 - i) * 10),
        )

    # 故意造一条"孤儿记录"：image_id 指向不存在的图片，用来练 LEFT JOIN 排查
    conn.execute(
        """UPDATE messages SET image_id = 99
           WHERE id = (SELECT id FROM messages WHERE image_id IS NULL ORDER BY id LIMIT 1)"""
    )

    conn.commit()

    # 打一份摘要出来
    rows = conn.execute(
        "SELECT status, COUNT(*) FROM messages GROUP BY status ORDER BY 2 DESC"
    ).fetchall()
    total = conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]
    print(f"已生成：{DB}")
    print(f"messages {total} 行：" + "，".join(f"{s}={n}" for s, n in rows))
    print("images 5 行，gallery 4 行")
    conn.close()


if __name__ == "__main__":
    main()
