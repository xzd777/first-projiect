# 编写程序，输入一个分数，输出对应结果：
# 如果分数大于等于 90，输出：等级A
# 如果分数大于等于 80 且小于 90，输出：等级B
# 如果分数大于等于 70 且小于 80，输出：等级C
# 如果分数大于等于 60 且小于 70，输出：等级D
# 其他情况输出：等级E
# 然后在输出等级后，再增加一个判断：
# 如果分数大于等于 60，额外输出：本次成绩及格
# 否则额外输出：本次成绩不及格
score=int(input("输入一个分数"))
if score>=90:
    print("A")
elif score>=80 and score<90:
    print("B")
elif score>=70 and score<80:
    print("C")
elif score>=60 and score<70:
    print("D")
else:
    print("E")
if score>=60 :
    print("本次成绩及格")

# 要求：
# 第一部分必须用 if elif else
# 第二部分再单独写一个 if else
