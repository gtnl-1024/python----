import threading

def scan(ip):
    print("扫描：", ip)

# 开线程同时跑
t1 = threading.Thread(target=scan, args=("192.168.1.1",))
t2 = threading.Thread(target=scan, args=("192.168.1.2",))

#threading中的Thread方法需要传入两个值：target：传入方法名，args传入方法中所使用的值

t1.start()
t2.start()

#恭喜你学会了使用多线程
