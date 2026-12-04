# ==== 使用说明 ====
# 一个文件里放了两版，只能有一版生效（否则会连着跑两遍）。
# 现在生效：修改版（原版整段被注释掉）。
# 想切回原版：把下面「原版」每行开头的 "# " 去掉，再给「修改版」每行加回 "# "。
# ================

# subject = input("请输入你的科目：")
# while True:
#     try:
#         max_score = int(input("请输入分值："))    
#     except ValueError:
#         print("请输入整数分值！")
#         continue
#     if max_score <= 0:
#         print("分值不能为0或负数")
#         continue
#     break

# while True:
#     try:
#         score_i = float(input("请输入成绩："))
#     except ValueError:
#         print("请输入数字！")
#         continue
#     if score_i < 0 or score_i > max_score:
#         print(f"分数不合法！请输入0~{max_score}的数字！")
#         continue
#     score = score_i * 100 / max_score
#     break
# print("-" * 15)
# print(f"你的科目为：{subject}")
# print(f"你的分数为：{score_i}")
# if 90 <= score <= 100:
#     print("优秀")
# elif score >= 80:
#     print("良好")
# elif score >= 60:
#     print("及格")
# else:
#     print("不及格")
# print("-" * 15)


# ============================================================
# 下面是修改版（上面的原版一个字没动，方便上下对比）
#
# 改了三处，都在对应行用 ← 标了原因：
#   ① 科目：空字符串是"假"，直接回车会被退回重新输入
#   ② 成绩：拦住 float("nan")——它和自己不相等，是唯一能绕过范围校验的值
#   ③ 输出：显示"原始分 / 满分（百分制 xx.x）"，并且整数不再显示成 135.0
#   ④ 顺手去掉 90 <= score <= 100 里冗余的 <= 100（前面已保证不会超过满分）
# ============================================================

while True:
    subject = input("请输入你的科目：").strip()
    if subject:                      # ← ① 空字符串是假值；.strip() 顺便去掉首尾空格
        break
    print("科目不能为空！")

while True:
    try:
        max_score = int(input("请输入分值："))
    except ValueError:
        print("请输入整数分值！")
        continue
    if max_score <= 0:
        print("分值不能为0或负数")
        continue
    break

while True:
    try:
        score_i = float(input("请输入成绩："))
    except ValueError:
        print("请输入数字！")
        continue
    if score_i != score_i:           # ← ② 只有 nan 不等于自己；range 比较对它全是 False
        print("请输入有效数字！")
        continue
    if score_i < 0 or score_i > max_score:
        print(f"分数不合法！请输入0~{max_score}的数字！")
        continue
    break

score = score_i * 100 / max_score    # ← 提到循环外：只有校验通过才会走到这里

print("-" * 15)
print(f"你的科目为：{subject}")
print(f"你的分数为：{score_i:g} / {max_score}（百分制 {score:.1f}）")   # ← ③ :g 去掉浮点的 .0
print("-" * 15)

if score >= 90:                      # ← ④ 不再需要 <= 100
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("不及格")

print("-" * 15)
