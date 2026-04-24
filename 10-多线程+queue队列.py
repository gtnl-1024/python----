import requests
import re
import threading
import queue#用来创建队列的库

#创建队列任务对象

duilie_queue = queue.Queue()

#创建线程工作函数（从队列中猎取是扫描的ip）
def saomiaofangfa():
    while not duilie_queue.empty():#只要队列里还有 IP 没扫完，就一直循环、一直干活,队列里面空了返回true，不是空就返回false
        ip = duilie_queue.get()#获取队列中的ip
        #拼接到url中
        url = f"http://{ip}"
        #异常爆出以及主要判断模块
        try:
            fangwen = requests.get(url,timeout=3)
            if re.search("root",fangwen.text):
                print(f"[+]{ip}漏洞成功")
            else:
                print(f"[-]{ip}漏洞失败")
        except:
            print(f"[-]{ip}访问失败")
        #标记任务完成
        duilie_queue.task_done()
        #跟踪任务进度：队列内部会计数有多少个任务被取走并完成
        #配合 join() 使用：当所有任务都调用了 task_done() 后，join() 方法才会解除阻塞

#主函数
if __name__ == "__main__":
    #创建要扫描的ip队列
    ip_list = [
        "127.0.0.1",
        "192.168.1.2"
    ]
    #循环取出
    for ip in ip_list:
        duilie_queue.put(ip)

    #限制并发：只开五个线程防止卡死
    xiancheng = 5
    for _ in range(xiancheng):
        t = threading.Thread(target=saomiaofangfa,daemon=True)
        t.start()

    duilie_queue.join()
    print("\n[*]扫描完成")

    #恭喜你完成了get请求的基础过程
