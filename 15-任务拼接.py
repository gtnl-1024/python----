import argparse

#创建命令解析器对象
mingling = argparse.ArgumentParser(description="目录扫描器")
#设置参数
mingling.add_argument("-t","--txt",required=True,help=",,,,")
mingling.add_argument("-d","--dict",required=True,help="65654")
#获取输入
huoqu = mingling.parse_args()


#读取文件的主函数
def readfile(filename):
    kong_list = []
    with open(filename,"r",encoding="utf-8") as f:
        for line in f.readlines():
            new_line = line.strip()
            if new_line:
                kong_list.append(new_line)
    return kong_list


#主函数
if __name__ =="__main__":
    url_list = readfile(huoqu.txt)
    dir_list = readfile(huoqu.dict)

    print("[+] 待扫描目标：", url_list)
    print("[+] 目录字典：", dir_list)
    print("-"*50)

    print("扫描任务开始：")

    for url in url_list:
        for path in dir_list:
            full_url = url + path
            #打印
            print(f"等待扫描：{full_url}")
        