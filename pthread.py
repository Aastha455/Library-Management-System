# import _thread
# def ch(tid):
#     print("Hello from",tid)
# def par():
#     i=0
#     while True:
#         i+=1
#         _thread.start_new_thread(ch,(i,))
#         if input()=="q":
#             break
# par()

# import _thread, time
# def act(i):
#     print(i**32)
# class pow:
#     def __init__(self,i):
#         self.i = i
#     def act(self):
#         print(self.i**32)
# _thread.start_new_thread(act,(2,))
# _thread.start_new_thread((lambda: act(2)),())
# obj=pow(2)
# _thread.start_new_thread(obj.act,())
# time.sleep(1)
# print("End main thread")

# import _thread, time
# def count(myID,count):
#     for i in range(count):
#         time.sleep(1)
#         print("[%s]=> %s" % (myID, i))
# for i in range(5):
#     _thread.start_new_thread(count, (i,5))
# time.sleep(6)
# print("Main thread_existing.")

# import _thread,time
# def counter(myID, count):
#     for i in range(count):
#         time.sleep(1)
#         mutex.acquire()
#         print('[%s]=>%s'% (myID,i))
#         mutex.release()
# mutex= _thread.allocate_lock()
# for i in range(5):
#     _thread.start_new_thread(counter,(i,5))
# time.sleep(6)
# print("Main tread existing")

import threading
class Mythread(threading.Thread):
    def __init__(self,myID,count,mutex):
        self.myID = myID
        self.count = count
        self.mutex = mutex
        threading.Thread.__init__(self)
    def run(self):
        for i in range(self.count):
            with self.mutex:
                print('[%s]=>%s'%(self.myID,i))
stdmu= threading.Lock()
threads=[]
for i in range(10):
    thread = Mythread(i,100,stdmu)
    thread.start()
    threads.append(thread)
for thread in threads:
    thread.join()
print("main thread existing")
