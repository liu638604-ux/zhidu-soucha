#给定序号和内容

import os       #引入os工具箱
folder = "制度库"      #将制度库（文件夹的名字）这三个字存进变量folder
files = os.listdir(folder)
#用os工具箱里面的列目录工具listdir读出制度库文件夹中的文件名称并自动装进列表，将这个列表存入变量files

kw = "验收"       #给验收这两个字存进变量kw
for f in files:     #将files列表中的每个文件名都存入变量f
    path = folder + "/" + f     #将制度库的名字和制度库中的文件名中间加/链接，作为路径整体给到变量path
    with open(path,"r",encoding="utf-8") as fh:     #打开路径为path的变量，只读，并用fh代表这个打开的文件
        lines = fh.readlines()      #逐行读取这个打开的文件fh，并装成一个列表，给到变量lines

    for i,line in enumerate(lines):     #「把 lines 里的每一项， 同时配一个序号 i 和内容 line ，每轮取一组」
        if kw in line:      #「如果「验收」这个词出现在 这一行的内容 line 里」
            print(f,"第",1 + i,"行：", line.strip())   #就输出文件名、第几行、内容是什么，.strip的作用是每行结尾自带换行符，print又加一个会多出空行，用这个把空行去掉

