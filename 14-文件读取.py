#文件读取
import argparse

#创建命令解析对象
mingling = argparse.ArgumentParser(description="目录扫描器")
mingling.add_argument("-t","--txt",required=True,help="-t 指定目标文件：-t url.txt")
mingling.add_argument("-d","--dict",required=True,help="-d 指定字典文件：-d dict.txt")
#获取输入的命令
huoqu = mingling.parse_args()

#创建主函数
def read_txt(file_name):
    # 定义空列表，存读取到的内容
    kong_list = []
    # 打开文件：只读模式、utf-8编码
    with open(file_name,"r",encoding="utf-8") as f:
        #循环读取每一行
        for line in f.readlines():
           # strip()：去除前后空格、换行符 \n \r
           new_line = line.strip()
           #判断是不是空的
           if new_line:
               kong_list.append(new_line)
    return kong_list

if __name__ == "__main__":
    url_list = read_txt(huoqu.txt)
    dir_list = read_txt(huoqu.dict)

    print("[+] 待扫描目标：", url_list)
    print("[+] 目录字典：", dir_list)

