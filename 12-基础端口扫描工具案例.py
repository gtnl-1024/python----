# 导入原生socket，用于TCP端口连接探测
import socket
import threading
import queue

#========配置区======
ceshi_ip = "127.0.0.1"  # 可以改成 Baidu 测试："180.101.49.124"
#创建队列对象，存放需要扫描的端口
port_queue = queue.Queue()
#设置最大并发线程
xiancheng = 20
#==============================


#端口扫描的核心函数
def port_scan():
    # 只要队列里面还有端口没有扫完，就一直扫描下去
    while not port_queue.empty():
        port = port_queue.get()  # 从队列里面取出一个端口

        # 创建socket TCP对象
        sk = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # 设置连接超时：1秒连接不上直接跳过
        sk.settimeout(1)

        try:
            # 尝试连接 IP:端口
            sk.connect((ceshi_ip, port))
            # 没报错 = 连接成功 → 端口开放
            print(f"[✅ 开放] {ceshi_ip}:{port}")

        except:
            # 连接失败 = 端口关闭
            # print(f"[❌ 关闭] {ceshi_ip}:{port}")
            pass

        finally:
            # 无论失败还是成功都要强制关闭socket，释放资源
            sk.close()  # 必须加()
            # 标记当前端口扫描任务已经完成
            port_queue.task_done()  # 必须加()

if __name__ == "__main__":
    print("[*] 端口扫描开始......")
    
    # 遍历 1~1000 端口，放入队列
    for port in range(1, 1001):
        port_queue.put(port)#从1-1001中取出端口

    # 创建批量扫描线程
    for _ in range(xiancheng):
        t = threading.Thread(target=port_scan)
        t.start()

    # 阻塞等待所有端口任务全部执行完毕
    port_queue.join()
    print("\n[*] 扫描完成！")