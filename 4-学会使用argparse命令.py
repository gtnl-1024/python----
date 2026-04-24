import argparse

#创建命令解释器，就是为了脚本可以这样使用：python jiaoben.py 127.0.0.1 

mignlingjieshiqi = argparse.ArgumentParser()#用java的话讲就是，mignlingjieshiqi去继承argparse库中的ArgumentParser方法，方便后去调用，这里也就是java中创建对象的一个过程

#前面的ip是必须要用户或者使用的人填入的东西，后面的help就是告诉用户或者使用人输入的东西是什么
mignlingjieshiqi.add_argument("ip",help="目标ip")


#解析输入的东西,将输入的ip赋值给mignlingjieshiqi，方便扫描

saomiaodeip = mignlingjieshiqi.parse_args()

#输出
print("攻击目标",saomiaodeip.ip)#saomiaodeip.ip就是输出赋予saomiaodeip的值中的ip这个值


#恭喜你，学会了exp的基础编写
