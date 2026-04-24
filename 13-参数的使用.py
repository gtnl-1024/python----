#参数的使用
import argparse

#目的就是了解脚本中那些-t -u 指定参数是怎么回事
#创建命令执行的解析对象
mignlning = argparse.ArgumentParser(description="目录扫描器")

#添加-t参数：指定目标文件
mignlning.add_argument(
    "-t",#简写
    "--target",#全名
    required=True,#必填
    help="目标文件，例如 -t url.txt"#提示词
)
#添加-d参数，指定选择的字典
mignlning.add_argument(
    "-d",
    "--dict",
    required=True,
    help="-d 字典"
)

#获取用户输入的参数并解析
huoqu = mignlning.parse_args()

print("你输入的目标文件是：", huoqu.target)
print("你输入的字典文件是：", huoqu.dict)