subject = input("请输入你的科目：")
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
    if score_i < 0 or score_i > max_score:
        print(f"分数不合法！请输入0~{max_score}的数字！")
        continue
    score = score_i * 100 / max_score
    break
print("-" * 15)
print(f"你的科目为：{subject}")
print(f"你的分数为：{score_i}")
if 90 <= score <= 100:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("不及格")
print("-" * 15)