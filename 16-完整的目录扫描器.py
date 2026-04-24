import requests
import argparse



#创建解析命令对象
minglin = argparse.ArgumentParser(description="目录扫描器完整版")
#设置参数阶段
minglin.add_argument("-t","--txt",required=True,help="132132132")
minglin.add_argument("-d","--dict",required=True,help="132132132")
#获取命令
huoqu = minglin.parse_args()

#创建读取文件的函数方法
def readfile(filename):
    #创建空列表用来存放读取来的内容
    kong_list = []
    #开始读取文件
    with open(filename,"r",encoding="utf-8") as f:
        #循环读取文件中的每一行
        for line in f.readlines():
            #删除每一行的空格
            new_list = line.strip()
            #判断这一行是不是空
            if new_list:
                kong_list.append(new_list)#不是空就加入到kong_list中
    return kong_list#最后返回读取到的数据
#添加请求头,防止封ip
headers= {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/114.0.0.0 Safari/537.36"
}

#扫描单个ip的处理方法
def scan_url(full_url):
    try:
        fangwen = requests.get(
            url=full_url,headers=headers,timeout=3,allow_redirects=False
        )
        #对应状态码做判断
        if fangwen.status_code == 200:
            print(f"[+] 存在    状态码：{fangwen.status_code} | {full_url}")
        elif fangwen.status_code == 403:
            print(f"[!] 禁止    状态码：{fangwen.status_code} | {full_url}")
        elif fangwen.status_code in (301, 302):
            print(f"[~] 跳转    状态码：{fangwen.status_code} | {full_url}")
        elif fangwen.status_code == 404:
            print(f"[-] 不存在  状态码：{fangwen.status_code} | {full_url}")

    except requests.exceptions.ConnectionError:
        print(f"[-] 连接失败 | {full_url}")
    except requests.exceptions.Timeout:
        print(f"[-] 请求超时 | {full_url}")
    # 加一个万能异常，保证脚本永不崩溃
    except Exception:
        pass


#主函数
if __name__=="__main__":
    #读取俩文件
    url_list = readfile(huoqu.txt)
    dir_list = readfile(huoqu.dict)

    print(f"[*]加载目标：{len(url_list)}个")
    print(f"[*]加载字典：{len(dir_list)}条")
    print("-"*50)

    for url in url_list:
        for path in dir_list:
            full_url = url + path
            scan_url(full_url)
    print("\n[*]扫描完成")
