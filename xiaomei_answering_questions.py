from random import *

question_num=int(input("请输入题目数量："))
question_range=int(input("请输入题目数字的范围："))
wrong_questions=[]
truecount=0
i=1

while i <= question_num:
    num1=randint(1,question_range)
    num2=randint(1, question_range)
    op=choice(["+", "-", "*", "/"])
    a1 = "{}{}{}".format(num1,op,num2)

    if op == "/" and (num2==0 or num1%num2!=0):
        continue
    if op == "-" and num1<num2:
        continue

    a=eval(a1)
    print(a1)
    fr=eval(input("请输入你的口算结果："))

    if fr==a:
        print("这道题回答正确！")
        truecount+=1
        i+=1
    else:
        print("这道题回答错误")
        wrong_questions.append(i)
        i+=1
        continue

print("答对的题数：",truecount)
print("答错题目的题号",wrong_questions)
print("本次口算练习的正确率:{:.2f}%".format(truecount/question_num*100))




