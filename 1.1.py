# 编写程序，完成下面要求：
# 使用 input() 输入：
print("请输入姓名，年龄和体重（单位：kg）")
name=input("姓名")
age=int(input("年龄"))
weight=float(input("体重"))
print(f"我的名字是{name}，今年{age}岁，体重是{weight:.2f}kg")
print("我的名字是{}，今年{}岁，体重是{}kg".format(name,age,weight))
# 姓名年龄体重（单位：kg）
# 将年龄转换为 int，体重转换为 float
# 使用两种方式各输出一次结果：
# 一次用 f''
# 一次用 .format()
# 输出格式参考下面的意思即可，但内容要用你输入的数据：
# 我的名字是xx，今年xx岁，体重是xx kg
# 要求：
# 体重保留两位小数
# # 年龄必须是数字类型后再参与输出