def function1():  
    import tkinter as tk
    str_list=[]
    def  wLhS():
        m1=float(m1E.get())
        m2=float(m2E.get())
        task=float(taskE.get())
        day=float(dayE.get())
        x_D=float(xDE.get())
        x_F=float(xFE.get())
        x_W=float(xWE.get())
        F1=task*1000/(day*24)
        xD=1/(1+(m1/m2*(1/x_D -1)))
        xF=1/(1+(m1/m2*(1/x_F -1)))
        xW=1/(1+(m1/m2*(1/x_W -1)))
        MF=m1*x_F + m2*(1-x_F)
        F=F1/MF
        D=F*((xF-xW)/(xD-xW))
        W=F-D
        with open("D:\化工原理课程设计\输出数据汇总.txt","a",encoding="utf-8") as f:
            f.writelines("原料液流量：\nF={}Kmol/h".format(F))
            f.writelines("\n塔顶产品（馏出液）流量：\nD={}Kmol/h".format(D))
            f.writelines("\n塔底产品（釜液）流量：\nW={}Kmol/h".format(W))
            f.writelines("\n摩尔分数如下所示：")
            f.writelines("\nxD={}".format(xD))
            f.writelines("\nxF={}".format(xF))
            f.writelines("\nxW={}".format(xW))
            str_list.append(F)
            str_list.append(D)
            str_list.append(W)
            str_list.append(xD)
            str_list.append(xF)
            str_list.append(xW)
        t1=tk.Toplevel()
        t1.title("物料衡算计算结果")
        text=tk.Text(t1,height=15,width=40)
        text.insert("end", "原料液流量：\nF={}Kmol/h\n塔顶产品（馏出液）流量：\nD={}Kmol/h\n塔底产品（釜液）流量：\nW={}Kmol/h\n摩尔分数如下所示：\nxD={}\nxF={}\nxW={}"
                    .format(F,D,W,xD,xF,xW))
        text.config(state="disabled",font="SongTi",bg="lightgreen")
        text.pack(side="left",fill="both",expand=True)

    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="原料液流量：\nF={}Kmol/h\n塔顶产品（馏出液）流量：\nD={}Kmol/h\n塔底产品（釜液）流量：\nW={}Kmol/h\n摩尔分数如下所示：\nxD={}\nxF={}\nxW={}".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    root=tk.Toplevel()
    root.title("物料衡算")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="物料衡算输入框",background="lightgreen",labelanchor="n")
    m1label=tk.Label(frame,text="请输入轻组分摩尔质量M1",bg="lightgreen").grid(row=0,column=0,sticky="w")
    m2label=tk.Label(frame,text="请输入重组分摩尔质量M2",bg="lightgreen").grid(row=1,column=0,sticky="w")
    tasklabel=tk.Label(frame,text="请输入设计任务（吨/年）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    daylabel=tk.Label(frame,text="请输入一年中实际生产天数（天）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    xDlabel=tk.Label(frame,text="请输入xD所对应的质量分数",bg="lightgreen").grid(row=4,column=0,sticky="w")
    xFlabel=tk.Label(frame,text="请输入xF所对应的质量分数",bg="lightgreen").grid(row=5,column=0,sticky="w")
    xWlabel=tk.Label(frame,text="请输入xW所对应的质量分数",bg="lightgreen").grid(row=6,column=0,sticky="w")
    m1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    m2E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    taskE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    dayE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xDE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xFE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xWE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    m1E.get()
    m2E.get()
    taskE.get()
    dayE.get()
    xDE.get()
    xFE.get()
    xWE.get()
    m1E.grid(row=0,column=1)
    m2E.grid(row=1,column=1)
    taskE.grid(row=2,column=1)
    dayE.grid(row=3,column=1)
    xDE.grid(row=4,column=1)
    xFE.grid(row=5,column=1)
    xWE.grid(row=6,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=wLhS).grid(row=8,column=0,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=delete).grid(row=8,column=1)
    b3=tk.Button(frame,text="结束",bg="lightgreen",command=root.destroy).grid(row=8,column=2,padx=5)
    frame.grid(padx=475,pady=30)
    root.configure(bg="lightgreen")
    root.mainloop()
def function2():   
    import tkinter as tk
    str_list=[]
    def wDqQ():
        import xlwt
        import pandas as pd
        pz=float(pE.get())
        yl=pd.read_excel("D:\数据生成及查询\操作温度计算.xlsx")#根据物相数据整理出来的文件
        x=(pz-yl['压力2（MPa）'])/(yl['压力1（MPa）']-yl['压力2（MPa）'])#泡点方程计算出在对应总压下批量液相对应组成数据
        wd1=yl['温度1（℃）']
        file=xlwt.Workbook('encoding=utf-8')
        sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
        sheet1.write(0,0,'待查找的温度（℃）')
        sheet1.write(0,1,'液相组成x')
        for i in range(len(x)):
            sheet1.write(i+1,0,wd1[i])
            sheet1.write(i+1,1,x[i])
        file.save("D:\数据生成及查询\想知道的温度.xls")
        wd=pd.read_excel("D:\数据生成及查询\想知道的温度.xls")
        x1=float(x1E.get())
        x2=float(x2E.get())
        x3=float(x3E.get())
        Δx1=min(abs(wd['液相组成x']-x1))
        Δx2=min(abs(wd['液相组成x']-x2))
        Δx3=min(abs(wd['液相组成x']-x3))
        wd1=wd[((x1-Δx1)<=wd['液相组成x'])&(wd['液相组成x']<=(x1+Δx1))]
        wd2=wd[((x2-Δx2)<=wd['液相组成x'])&(wd['液相组成x']<=(x2+Δx2))]
        wd3=wd[((x3-Δx3)<=wd['液相组成x'])&(wd['液相组成x']<=(x3+Δx3))]
        wd_1=float(wd1['待查找的温度（℃）'].values)
        wd_2=float(wd2['待查找的温度（℃）'].values)
        wd_3=float(wd3['待查找的温度（℃）'].values)
        with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
            f.writelines("\n")
            f.writelines("\n对应的塔顶温度为：\n{}℃".format(wd_1))
            f.writelines("\n对应的进料板泡点温度为：\n{}℃".format(wd_2))
            f.writelines("\n对应的塔底温度为：\n{}℃".format(wd_3))
        f.close()
        t1=tk.Toplevel()
        t1.title("温度求取计算结果")
        text=tk.Text(t1,height=15,width=40)
        text.insert("end","\n\n对应的塔顶温度为：\n{}℃\n对应的进料板泡点温度为：\n{}℃\n对应的塔底温度为：\n{}℃"
                    .format(wd_1,wd_2,wd_3))
        text.config(state="disabled",font="SongTi",bg="lightgreen")
        text.pack(side="left",fill="both",expand=True)
        str_list.append(wd_1)
        str_list.append(wd_2)
        str_list.append(wd_3)
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n对应的塔顶温度为：\n{}℃\n对应的进料板泡点温度为：\n{}℃\n对应的塔底温度为：\n{}℃".format(str_list[0],str_list[1],str_list[2])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)      
    root=tk.Toplevel()
    root.title("温度求取")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="温度求取输入框",background="lightgreen",labelanchor="n")
    plabel=tk.Label(frame,text="请输入塔顶压力p总（MPa）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    x1label=tk.Label(frame,text="请输入塔顶组成xD",bg="lightgreen").grid(row=1,column=0,sticky="w")
    x2label=tk.Label(frame,text="请输入进料组成xF",bg="lightgreen").grid(row=2,column=0,sticky="w")
    x3label=tk.Label(frame,text="请输入塔底组成xW",bg="lightgreen").grid(row=3,column=0,sticky="w")
    pE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    x1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    x2E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    x3E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    pE.get()
    x1E.get()
    x2E.get()
    x3E.get()
    pE.grid(row=0,column=1)
    x1E.grid(row=1,column=1)
    x2E.grid(row=2,column=1)
    x3E.grid(row=3,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=wDqQ).grid(row=8,column=0,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=delete).grid(row=8,column=1)
    b3=tk.Button(frame,text="结束",bg="lightgreen",command=root.destroy).grid(row=8,column=2,padx=5)
    frame.grid(padx=475,pady=30)
    root.configure(bg="lightgreen")
    root.mainloop()
def function3():   
    import tkinter as tk
    str_list=[]
    def xDhFd():    
        t1=float(t1E.get())
        t2=float(t2E.get())
        A1=float(A1E.get())
        B1=float(B1E.get())
        C1=float(C1E.get())
        A2=float(A2E.get())
        B2=float(B2E.get())
        C2=float(C2E.get())
        pA1=10**(A1-B1/(C1+t1))
        pA2=10**(A1-B1/(C1+t2))
        pB1=10**(A2-B2/(C2+t1))
        pB2=10**(A2-B2/(C2+t2))
        α顶=pA1/pB1
        α底=pA2/pB2
        αm=(α顶*α底)**(1/2)
        with open('D:/化工原理课程设计/输出数据汇总.txt','a',encoding='utf-8') as f:
             f.writelines("\n对应塔顶的相对挥发度α顶为：\n{}".format(α顶)) 
             f.writelines("\n对应塔底的相对挥发度α底为：\n{}".format(α底))
             f.writelines("\n对应全塔的平均相对挥发度αm为：\n{}".format(αm))
        f.close()
        t=tk.Toplevel()
        t.title("相对挥发度计算结果")
        text=tk.Text(t,height=15,width=40)
        text.insert("end","\n对应塔顶的相对挥发度α顶为：\n{}\n对应塔底的相对挥发度α底为：\n{}\n对应全塔的平均相对挥发度αm为：\n{}"
                    .format(α顶,α底,αm))
        text.config(state="disabled",font="SongTi",bg="lightgreen")
        text.pack(side="left",fill="both",expand=True)
        str_list.append(α顶)
        str_list.append(α底)
        str_list.append(αm)
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n对应塔顶的相对挥发度α顶为：\n{}\n对应塔底的相对挥发度α底为：\n{}\n对应全塔的平均相对挥发度αm为：\n{}".format(str_list[0],str_list[1],str_list[2])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)  
    root=tk.Toplevel()
    root.title("相对挥发度计算")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="相对挥发度计算输入框",background="lightgreen",labelanchor="n")
    t1label=tk.Label(frame,text="请输入塔顶温度(℃)",bg="lightgreen").grid(row=0,column=0,sticky="w")
    t2label=tk.Label(frame,text="请输入塔底温度（℃）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    A1label=tk.Label(frame,text="请输入苯对应Antoine方程中的A值",bg="lightgreen").grid(row=2,column=0,sticky="w")
    B1label=tk.Label(frame,text="请输入苯对应Antoine方程中的B值",bg="lightgreen").grid(row=3,column=0,sticky="w")
    C1label=tk.Label(frame,text="请输入苯对应Antoine方程中的C值",bg="lightgreen").grid(row=4,column=0,sticky="w")
    A2label=tk.Label(frame,text="请输入甲苯对应Antoine方程中的A值",bg="lightgreen").grid(row=5,column=0,sticky="w")
    B2label=tk.Label(frame,text="请输入甲苯对应Antoine方程中的B值",bg="lightgreen").grid(row=6,column=0,sticky="w")
    C2label=tk.Label(frame,text="请输入甲苯对应Antoine方程中的C值",bg="lightgreen").grid(row=7,column=0,sticky="w")
    t1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    t2E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    A1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    B1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    C1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    A2E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    B2E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    C2E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    t1E.get()
    t2E.get()
    A1E.get()
    B1E.get()
    C1E.get()
    A2E.get()
    B2E.get()
    C2E.get()
    t1E.grid(row=0,column=1)
    t2E.grid(row=1,column=1)
    A1E.grid(row=2,column=1)
    B1E.grid(row=3,column=1)
    C1E.grid(row=4,column=1)
    A2E.grid(row=5,column=1)
    B2E.grid(row=6,column=1)
    C2E.grid(row=7,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=xDhFd).grid(row=8,column=0,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=delete).grid(row=8,column=1)
    b3=tk.Button(frame,text="结束",bg="lightgreen",command=root.destroy).grid(row=8,column=2,padx=5)
    frame.grid(padx=475,pady=30)
    root.configure(bg="lightgreen")
    root.mainloop()

def function4():  
    import tkinter as tk
    import sympy
    str_list=[]
    def hLb():
        p=float(pE.get())
        xF=float(xFE.get())
        αm=float(αmE.get())
        xD=float(xDE.get())
        if p==1:
            q=1
            Rmin=(1/(αm-1))*((xD/xF)-(αm*(1-xD)/(1-xF)))
        else:
            x=sympy.symbols("x")
            r=float(rE.get())
            cp=float(cpE.get())
            t2=float(t2E.get())
            tF=float(tFE.get())
            q=(r+cp*(t2-tF))/r
            xq_list=sympy.solve((q/(q-1))*x-(xF/(q-1))-(αm*x/(1+(αm-1)*x)),x)
            for i in xq_list:
                if 0<=i<=1:
                    xq=i
            yq=αm*xq/(1+(αm-1)*xq)
            Rmin=(xD-yq)/(yq-xq)
        R=float(RE.get())*Rmin
        with open('D:/化工原理课程设计/输出数据汇总.txt','a',encoding='utf-8') as f:
            f.writelines("\n最小回流比Rmin为：\n{}".format(Rmin))
            f.writelines("\n回流比R为：\n{}".format(R))
            f.writelines("\n相应的q为：\n{}".format(q))
        f.close()
        t=tk.Toplevel()
        t.title("回流比R和进料热状态q计算结果")
        text=tk.Text(t,height=15,width=40)
        text.insert("end","\n最小回流比Rmin为：\n{}\n回流比R为：\n{}\n相应的q为：\n{}"
                    .format(Rmin,R,q))
        text.config(state="disabled",font="SongTi",bg="lightgreen")
        text.pack(side="left",fill="both",expand=True)
        str_list.append(Rmin)
        str_list.append(R)
        str_list.append(q)
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n最小回流比Rmin为：\n{}\n回流比R为：\n{}\n相应的q为：\n{}".format(str_list[0],str_list[1],str_list[2])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    root1=tk.Toplevel()
    root1.title("回流比R和进料热状态q计算")#窗口标题
    screenWidth=root1.winfo_screenwidth()
    screenHeight=root1.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root1.geometry("%dx%d+%d+%d"%(w,h,x,y))
    pw1=tk.PanedWindow(root1,orient="vertical",bg="lightgreen")
    upframe=tk.LabelFrame(pw1,text="必须输入的项目",bg="lightgreen",width=500,height=500,labelanchor="n")
    plabel=tk.Label(upframe,text="请输入q是否等于1（是，输入1；不是，输入0）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    xFlabel=tk.Label(upframe,text="请输入xF",bg="lightgreen").grid(row=1,column=0,sticky="w")
    xDlabel=tk.Label(upframe,text="请输入xD",bg="lightgreen").grid(row=2,column=0,sticky="w")
    αmlabel=tk.Label(upframe,text="请输入αm",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Rlabel=tk.Label(upframe,text="请输入计算R的倍数（取1.1~2.0）：",bg="lightgreen").grid(row=4,column=0,sticky="w")
    pE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    xFE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    xDE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    αmE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    RE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")  
    pE.get()
    xFE.get()
    xDE.get()
    αmE.get()
    RE.get()
    pE.grid(row=0,column=1)
    xFE.grid(row=1,column=1)
    xDE.grid(row=2,column=1)
    αmE.grid(row=3,column=1)
    RE.grid(row=4,column=1)
    pw1.add(upframe)
    downframe=tk.LabelFrame(pw1,text="q不为1时输入以下内容(为1则无需输入)",bg="lightgreen",width=500,height=500,labelanchor="n")
    rlabel=tk.Label(downframe,text="请输入气化潜热r",bg="lightgreen").grid(row=0,column=0,sticky="w")
    cplabel=tk.Label(downframe,text="请输入平均比热容cp",bg="lightgreen").grid(row=1,column=0,sticky="w")
    t2label=tk.Label(downframe,text="请输入进料泡点温度t2",bg="lightgreen").grid(row=2,column=0,sticky="w")
    tFlabel=tk.Label(downframe,text="请输入原料起始温度tF",bg="lightgreen").grid(row=3,column=0,sticky="w")
    rE=tk.Entry(downframe,relief="solid",cursor="hand2",bg="lightgreen")
    cpE=tk.Entry(downframe,relief="solid",cursor="hand2",bg="lightgreen")
    t2E=tk.Entry(downframe,relief="solid",cursor="hand2",bg="lightgreen")
    tFE=tk.Entry(downframe,relief="solid",cursor="hand2",bg="lightgreen")
    rE.get()
    cpE.get()
    t2E.get()
    tFE.get()
    rE.grid(row=0,column=1)
    cpE.grid(row=1,column=1)
    t2E.grid(row=2,column=1)
    tFE.grid(row=3,column=1)
    pw1.add(downframe)
    pw1.grid(sticky="n",padx=475)
    b1=tk.Button(downframe,text="开始计算",relief="raised",bg="lightgreen",command=hLb).grid(row=5,column=0,sticky="w")
    b2=tk.Button(downframe,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=delete).grid(row=5,column=1,sticky="w")
    b3=tk.Button(downframe,text="结束",bg="lightgreen",command=root1.destroy).grid(row=5,column=2,sticky="w")
    root1.config(bg="lightgreen")
    root1.mainloop()
   
    
def function5():   
    import tkinter as tk
    str_list=[]
    def cZxFc():#操作线方程的确定
        R=float(RE.get())
        q=float(qE.get())
        D=float(DE.get())
        F=float(FE.get())
        W=float(WE.get())
        xW=float(xWE.get())
        xD=float(xDE.get())
        L=R*D 
        L1=L+q*F
        V=(R+1)*D
        V1=V+(q-1)*F
        xj=((xD/(R+1))+(W*xW/(L1-W)))/((L1/(L1-W))-(R/(R+1)))
        yj=(R/(R+1))*xj+(1/(R+1))*xD
        with open('D:/化工原理课程设计/输出数据汇总.txt','a',encoding='utf-8') as f:
            f.writelines("\n")
            f.writelines("\n对应精馏段和提馏段交点（xq,yq）为：\n({},{})".format(xj,yj))
            f.writelines("\n精馏段上升蒸汽摩尔流量V为：\n{}kmol/h".format(V))
            f.writelines("\n提馏段上升蒸汽摩尔流量V’为：\n{}kmol/h".format(V1))
            f.writelines("\n精馏段下降液体摩尔流量L为：\n{}kmol/h".format(L))
            f.writelines("\n提馏段下降液体摩尔流量L’为：\n{}kmol/h".format(L1))
            f.writelines("\n精馏段操作线方程：y = {}x + {}".format(R/(R+1), xD/(R+1)))
            f.writelines("\n提馏段操作线方程：y’ = {}x’ - {}".format((L+q*F)/(L+q*F-W), (W*xW)/(L+q*F-W)))
        f.close()
        t=tk.Toplevel()
        t.title("操作线方程的确定")
        text=tk.Text(t,height=15,width=40)
        text.insert("end","\n\n对应精馏段和提馏段交点（xq,yq）为：\n({},{})\n精馏段上升蒸汽摩尔流量V为：\n{}kmol/h\n提馏段上升蒸汽摩尔流量V’为：\n{}kmol/h\n精馏段下降液体摩尔流量L为：\n{}kmol/h\n提馏段下降液体摩尔流量L’为：\n{}kmol/h\n精馏段操作线方程：y = {}x + {}\n提馏段操作线方程：y’ = {}x’ - {}"
                    .format(xj,yj,V,V1,L,L1,R/(R+1), xD/(R+1),(L+q*F)/(L+q*F-W), (W*xW)/(L+q*F-W)))
        text.config(state="disabled",font="SongTi",bg="lightgreen")
        text.pack(side="left",fill="both",expand=True)
        str_list.append(xj)
        str_list.append(yj)
        str_list.append(V)
        str_list.append(V1)
        str_list.append(L)
        str_list.append(L1)
        str_list.append(R/(R+1))
        str_list.append(xD/(R+1))
        str_list.append((L+q*F)/(L+q*F-W))
        str_list.append((W*xW)/(L+q*F-W))
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n对应精馏段和提馏段交点（xq,yq）为：\n({},{})\n精馏段上升蒸汽摩尔流量V为：\n{}kmol/h\n提馏段上升蒸汽摩尔流量V’为：\n{}kmol/h\n精馏段下降液体摩尔流量L为：\n{}kmol/h\n提馏段下降液体摩尔流量L’为：\n{}kmol/h\n精馏段操作线方程：y = {}x + {}\n提馏段操作线方程：y’ = {}x’ - {}".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6],str_list[7],str_list[8],str_list[9])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    root=tk.Toplevel()
    root.title("操作线方程计算")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="操作线方程计算输入框",background="lightgreen",labelanchor="n")
    Rlabel=tk.Label(frame,text="请输入回流比R",bg="lightgreen").grid(row=0,column=0,sticky="w")
    qlabel=tk.Label(frame,text="请输入进料热状态q",bg="lightgreen").grid(row=1,column=0,sticky="w")
    Dlabel=tk.Label(frame,text="请输入塔顶产品摩尔流量D",bg="lightgreen").grid(row=2,column=0,sticky="w")
    Flabel=tk.Label(frame,text="请输入进料液摩尔流量F",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Wlabel=tk.Label(frame,text="请输入塔底产品摩尔流量W",bg="lightgreen").grid(row=4,column=0,sticky="w")
    xWlabel=tk.Label(frame,text="请输入塔底轻组分摩尔分数xW",bg="lightgreen").grid(row=5,column=0,sticky="w")
    xDlabel=tk.Label(frame,text="请输入塔顶轻组分摩尔分数xD",bg="lightgreen").grid(row=6,column=0,sticky="w")
    RE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    qE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    DE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    FE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    WE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xWE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xDE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    RE.get()
    qE.get()
    DE.get()
    FE.get()
    WE.get()
    xWE.get()
    xDE.get()
    RE.grid(row=0,column=1)
    qE.grid(row=1,column=1)
    DE.grid(row=2,column=1)
    FE.grid(row=3,column=1)
    WE.grid(row=4,column=1)
    xWE.grid(row=5,column=1)
    xDE.grid(row=6,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=cZxFc).grid(row=7,column=0,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=delete).grid(row=7,column=1,sticky="w")
    b3=tk.Button(frame,text="结束",bg="lightgreen",command=root.destroy).grid(row=7,column=2,sticky="w")
    frame.grid(padx=475,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()   
   
def function6():   
    import tkinter as tk 
    import tkinter.ttk as ttk
    import pandas as pd
    str_list=[]
    def lLtB(): 
        y=float(yE.get())
        α=float(αE.get())
        R=float(RE.get())
        xD=float(xDE.get())
        xq=float(xqE.get())
        L=float(LE.get())
        V=float(VE.get())
        W=float(WE.get())
        xw=float(xWE.get())
        n=0
        yx_zc=[]
        qx_zc=[]
        tb_sm=[]
        jl_tl=[]
        jlia='进料'
        while True:
            x=y/(α-(α-1)*y)
            y=x*R/(R+1) + xD/(R+1)
            bz='精馏'
            n=n+1
            yx_zc.append(x)
            qx_zc.append(y)
            tb_sm.append(n)
            jl_tl.append(bz)
            
            if x<=xq:
                index=len(qx_zc)-1
                qx_zc.pop(index)
                jl_tl.pop(index)
                y=L*x/V-W*xw/V
                qx_zc.append(y)
                jl_tl.append(jlia)
                break    
        y1=L*x/V-W*xw/V
        n1=n
        while True:   
            x1=y1/(α-(α-1)*y1)
            y1=L*x1/V-W*xw/V
            bz1='提馏'
            n1=n1+1
            yx_zc.append(x1)
            qx_zc.append(y1)
            tb_sm.append(n1)
            jl_tl.append(bz1)
            if x1<=xw:   
               break
        import xlwt
        file=xlwt.Workbook('encoding=utf-8')
        sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
        sheet1.write(0,0,"液相组成xn")
        sheet1.write(0,1,"气相组成yn+1")
        sheet1.write(0,2,"对应塔板数n")
        sheet1.write(0,3,"精馏/提馏段")
        for i in range(len(yx_zc)):
            sheet1.write(i + 1, 0,yx_zc[i])
            sheet1.write(i + 1, 1, qx_zc[i])
            sheet1.write(i + 1, 2, tb_sm[i])
            sheet1.write(i + 1, 3, jl_tl[i])
            file.save('d:\化工原理课程设计\塔板数计算.xls')
        Nlist=pd.read_excel('d:\化工原理课程设计\塔板数计算.xls')
        N=int(max(Nlist['对应塔板数n'])-1)
        NT精=list(Nlist['精馏/提馏段']).index('进料')
        NT提=int(N-NT精)
        with open('D:/化工原理课程设计/输出数据汇总.txt','a',encoding='utf-8') as f:
            f.writelines("\n")
            f.writelines("\n对应的理论塔板数n为：\n{}(块)".format(N))
            f.writelines("\n精馏段的理论塔板数为：\n{}(块)".format(NT精))
            f.writelines("\n提馏段的理论塔板数为：\n{}(块)".format(NT提))
        f.close()
        t2=tk.Toplevel()
        t2.title("理论塔板数计算结果")
        text=tk.Text(t2,height=15,width=40)
        text.insert("end","\n\n对应的理论塔板数n为：\n{}(块)\n精馏段的理论塔板数为：\n{}(块)\n提馏段的理论塔板数为：\n{}(块)"
                    .format(N,NT精,NT提))
        text.config(state="disabled",font="SongTi",bg="lightgreen")
        text.pack(side="left",fill="both",expand=True)
        str_list.append(N)
        str_list.append(NT精)
        str_list.append(NT提)
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n对应的理论塔板数n为：\n{}(块)\n精馏段的理论塔板数为：\n{}(块)\n提馏段的理论塔板数为：\n{}(块)".format(str_list[0],str_list[1],str_list[2])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def show(): 
        t1=tk.Toplevel()
        t1.title("理论塔板数计算表格数据")
        data=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")
        table=ttk.Treeview(t1)
        table["columns"]=list(data.columns)
        table["show"]="headings"
        for column in table["columns"]:
            table.heading(column, text=column)
        for row in data.itertuples(index=False):
            table.insert("", "end", values=row)
        label=tk.Label(t1,text="请注意!表格中xn与yn+1对应，最后一块板数xn已经小于xW，为无效板，不能视为一块理论板！对应塔板数为从上到下的顺序计数！即对应的塔板位置！",fg="red",bg="white")
        label.grid(row=len(data["对应塔板数n"]),column=0,sticky="w")
        table.grid(row=0,column=0,ipadx=x,ipady=y)
        t1.configure(bg="white")
    root=tk.Toplevel()
    root.title("理论塔板数计算")
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="理论塔板数计算输入框",background="lightgreen",labelanchor="n")
    ylabel=tk.Label(frame,text="请输入y1（塔顶为全凝器时y1=xD）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    αlabel=tk.Label(frame,text="请输入αm",bg="lightgreen").grid(row=1,column=0,sticky="w")
    Rlabel=tk.Label(frame,text="请输入R",bg="lightgreen").grid(row=2,column=0,sticky="w")
    xDlabel=tk.Label(frame,text="请输入xD",bg="lightgreen").grid(row=3,column=0,sticky="w")
    xqlabel=tk.Label(frame,text="请输入xq",bg="lightgreen").grid(row=4,column=0,sticky="w")
    Llabel=tk.Label(frame,text="请输入L’",bg="lightgreen").grid(row=5,column=0,sticky="w")
    Vlabel=tk.Label(frame,text="请输入V’",bg="lightgreen").grid(row=6,column=0,sticky="w")
    Wlabel=tk.Label(frame,text="请输入W",bg="lightgreen").grid(row=7,column=0,sticky="w")
    xWlabel=tk.Label(frame,text="请输入xw",bg="lightgreen").grid(row=8,column=0,sticky="w")
    yE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    αE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    RE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xDE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xqE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    LE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    VE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    WE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xWE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    yE.get()
    αE.get()
    RE.get()
    xDE.get()
    xqE.get()
    LE.get()
    VE.get()
    WE.get()
    xWE.get()
    yE.grid(row=0,column=1)
    αE.grid(row=1,column=1)
    RE.grid(row=2,column=1)
    xDE.grid(row=3,column=1)
    xqE.grid(row=4,column=1)
    LE.grid(row=5,column=1)
    VE.grid(row=6,column=1)
    WE.grid(row=7,column=1)
    xWE.grid(row=8,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=lLtB).grid(row=9,column=0,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=delete).grid(row=9,column=1,sticky="w")
    b3=tk.Button(frame,text="表格数据查看",relief="raised",bg="lightgreen",command=show).grid(row=9,column=2,sticky="w")
    b4=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=9,column=3,sticky="e")
    frame.grid(padx=400,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()
    
 
def function7():   
    import tkinter as tk
    from PIL import Image,ImageTk
    import matplotlib.pyplot as plt
    import numpy as np
    import os
    def xyfigure(): 
        α=float(αE.get())
        q=float(qE.get())
        xF=float(xFE.get())
        xD=float(xDE.get())
        xW=float(xWE.get())
        y1=float(y1E.get())
        R=float(RE.get())
        L=float(LE.get())
        W=float(WE.get())
        xj=((xD/(R+1))+(W*xW/(L-W)))/((L/(L-W))-(R/(R+1)))
        yj=(R/(R+1))*xj+(1/(R+1))*xD
        xlist=[]
        ylist=[]
        x=y1/(α-y1*(α-1))
        xlist.append(x)
        ylist.append(y1)
        while True:
            y=(R/(R+1))*x+(1/(R+1))*xD
            x=y/(α-y*(α-1))
            xlist.append(x)
            ylist.append(y)
            if x <= xj:
                break
        x=xlist[len(xlist)-1]
        while True:
            y=(L/(L-W))*x-(W/(L-W))*xW
            x=y/(α-y*(α-1))
            xlist.append(x)
            ylist.append(y)  
            if x <= xW:
                break
        plt.rcParams['xtick.direction']='in'
        plt.rcParams['ytick.direction']='in'
        x1=np.linspace(0, 1,10000)
        y1=α*x1/(1+(α-1)*x1)
        y2=x1
        x3=np.linspace(xj, xD,10000)
        y3=(R/(R+1))*x3 + (1/(R+1))*xD#精馏段操作线方程
        x4=np.linspace(xW, xj,10000)
        y4=(L/(L-W))*x4-(W/(L-W))*xW#提馏段操作线方程
        plt.figure(figsize=(8,8))
        plt.xlabel("x")
        plt.ylabel("y")
        plt.title("x-y图",fontproperties="FangSong",fontsize=15,color="black")
        if q==1:
            plt.vlines(xF, xF, yj, 'black')
        else:
            x5=np.linspace(xF, xj,10000)
            y5=(q/(q-1))*x5-xF/(q-1)
            plt.plot(x5,y5,'black')#q线方程
        for i in range(0,len(xlist)-1):
            if i==0:
                plt.hlines(ylist[i], xlist[i], xD, 'r')
                plt.vlines(xlist[i], ylist[i+1], ylist[i], 'r')
                plt.scatter(xlist[i], xD, marker='*',color='green')
            else:       
                plt.hlines(ylist[i], xlist[i], xlist[i-1], 'r')
                plt.vlines(xlist[i], ylist[i+1], ylist[i], 'r')
                plt.scatter(xlist[i], ylist[i], marker='*',color='green')
        plt.vlines(xW, 0, xW, 'black')
        plt.vlines(xD, 0, xD, 'black')
        plt.vlines(xF, 0, xF, 'black')
        plt.text(xW, 0.01, '$x_{W}$', color='black')
        plt.text(xF, 0.01, '$x_{F}$', color='black')
        plt.text(xD-0.03, 0.01, '$x_{D}$', color='black')
        plt.plot(x1, y1,'black',x1,y2,'black',x3,y3,'black',x4,y4,'black')#相平衡曲线
        plt.ylim(0, 1)
        plt.xlim(0, 1)
        figure_save_path="D:\化工原理课程设计"
        if not os.path.exists(figure_save_path):
            os.makedirs(figure_save_path)
        plt.savefig(os.path.join(figure_save_path,'x-y图.jpg'))
        plt.show()
    def showfigure():
        t=tk.Toplevel()
        t.title("绘制好的x-y图显示")
        img=Image.open("D:\\化工原理课程设计\\x-y图.jpg")
        resized_img=img.resize((600,600))
        figure=ImageTk.PhotoImage(resized_img)
        text=tk.Text(t,height=100,width=100)
        text.image_create("end", image=figure)
        text.config(state="disabled",bg="white")
        text.grid(ipadx=x,ipady=y)
        t.mainloop()
    root=tk.Toplevel()
    root.title("x-y图绘制")
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="x-y图绘制参数输入框",background="lightgreen",labelanchor="n")
    αlabel=tk.Label(frame,text="请输入相对挥发度αm",bg="lightgreen").grid(row=0,column=0,sticky="w")
    qlabel=tk.Label(frame,text="请输入q线方程q",bg="lightgreen").grid(row=1,column=0,sticky="w")
    xFlabel=tk.Label(frame,text="请输入原料轻组分摩尔分数xF",bg="lightgreen").grid(row=2,column=0,sticky="w")
    xDlabel=tk.Label(frame,text="请输入塔顶轻组分摩尔分数xD",bg="lightgreen").grid(row=3,column=0,sticky="w")
    xWlabel=tk.Label(frame,text="请输入塔底轻组分摩尔分数xW",bg="lightgreen").grid(row=4,column=0,sticky="w")
    y1label=tk.Label(frame,text="请输入塔顶第一块塔板上升蒸汽组成y1（塔顶为全凝器时为xD）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    Rlabel=tk.Label(frame,text="请输入对应的回流比R",bg="lightgreen").grid(row=6,column=0,sticky="w")
    Llabel=tk.Label(frame,text="请输入提馏段每块塔板下降的液体流量L’（Kmol/h）",bg="lightgreen").grid(row=7,column=0,sticky="w")
    Wlabel=tk.Label(frame,text="请输入塔底产品（釜液）流量W（Kmol/h）",bg="lightgreen").grid(row=8,column=0,sticky="w")
    αE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    qE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xFE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xDE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    xWE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    y1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    RE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    LE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    WE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    αE.get()
    qE.get()
    xFE.get()
    xDE.get()
    xWE.get()
    y1E.get()
    RE.get()
    LE.get()
    WE.get()
    αE.grid(row=0,column=1)
    qE.grid(row=1,column=1)
    xFE.grid(row=2,column=1)
    xDE.grid(row=3,column=1)
    xWE.grid(row=4,column=1)
    y1E.grid(row=5,column=1)
    RE.grid(row=6,column=1)
    LE.grid(row=7,column=1)
    WE.grid(row=8,column=1)
    b1=tk.Button(frame,text="开始绘图",relief="raised",bg="lightgreen",command=xyfigure).grid(row=9,column=0,sticky="w")
    b2=tk.Button(frame,text="x-y图显示",relief="raised",bg="lightgreen",command=showfigure).grid(row=9,columnspan=2,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=9,columnspan=2,sticky="e")
    frame.grid(padx=400,pady=30)
    root.config(bg="lightgreen")
    root.mainloop() 
    
def function8():   
    import tkinter as tk 
    import tkinter.ttk as ttk
    import pandas as pd
    import xlwt
    def cZyL():
        N=int(NE.get())
        p顶=float(p顶E.get())
        Δp=float(ΔpE.get())
        n_list=[]
        p_list=[]
        jt_list=pd.read_excel('d:\化工原理课程设计\塔板数计算.xls')['精馏/提馏段']
        for i in range(1,N+1):
            p=p顶-(i-1)*Δp
            p_list.append(p)
            n_list.append(i)
        file=xlwt.Workbook('encoding=utf-8')
        sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
        sheet1.write(0,0,'对应塔板n')
        sheet1.write(0,1,'塔板压降(压力)（KPa）')
        sheet1.write(0,2,'精馏/提馏段')
        for k in range(len(n_list)):
            sheet1.write(k+1,0,n_list[k])
            sheet1.write(k+1,1,p_list[k])
            sheet1.write(k+1,2,jt_list[k])
        file.save('d:\化工原理课程设计\塔板压降（操作压力批量计算).xls')
    def show(): 
        t1=tk.Toplevel()
        t1.title("操作压力计算表格数据")
        data=pd.read_excel("D:\化工原理课程设计\塔板压降（操作压力批量计算).xls")
        table=ttk.Treeview(t1)
        table["columns"]=list(data.columns)
        table["show"]="headings"
        for column in table["columns"]:
            table.heading(column, text=column)
        for row in data.itertuples(index=False):
            table.insert("", "end", values=row)
        table.grid(row=0,column=0,ipadx=x,ipady=y)
        t1.configure(bg="white")
    root=tk.Toplevel()
    root.title("操作压力计算")
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="操作压力计算输入框",background="lightgreen",labelanchor="n")
    Nlabel=tk.Label(frame,text="请输入理论塔板数n",bg="lightgreen").grid(row=0,column=0,sticky="w")
    p顶label=tk.Label(frame,text="请输入塔顶绝对压力p顶（KPa）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    Δplabel=tk.Label(frame,text="请输入请输入单板压降Δp（取0.4~0.7KPa）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    NE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    p顶E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    ΔpE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    NE.get()
    p顶E.get()
    ΔpE.get()
    NE.grid(row=0,column=1)
    p顶E.grid(row=1,column=1)
    ΔpE.grid(row=2,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=cZyL).grid(row=3,column=0,sticky="w")
    b2=tk.Button(frame,text="表格数据查看",relief="raised",bg="lightgreen",command=show).grid(row=3,columnspan=2,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=3,columnspan=2,sticky="e")
    frame.grid(padx=400,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()
  
def function9(): 
    import tkinter as tk 
    import tkinter.ttk as ttk
    import pandas as pd
    import xlwt
    def cZwD():   
        def PlWd(j,k):
            pz=j
            yl=pd.read_excel("D:\数据生成及查询\操作温度计算.xlsx")#根据物相数据整理出来的文件
            x=(pz/1000-yl['压力2（MPa）'])/(yl['压力1（MPa）']-yl['压力2（MPa）'])#泡点方程计算出批量液相对应组成数据
            wd1=yl['温度1（℃）']
            file=xlwt.Workbook('encoding=utf-8')
            sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
            sheet1.write(0,0,'温度1（℃）')
            sheet1.write(0,1,'液相组成x')
            for i in range(len(x)):
                sheet1.write(i+1,0,wd1[i])
                sheet1.write(i+1,1,x[i])
            file.save("D:\数据生成及查询\操作温度计算1.xls")
            wd=pd.read_excel("D:\数据生成及查询\操作温度计算1.xls")
            zc=k
            cz=min(abs(wd['液相组成x']-zc))
            zc1=zc-cz
            zc2=zc+cz
            wd2=wd[(zc1<=wd['液相组成x'])&(wd['液相组成x']<=zc2)]
            cwd=float(wd2['温度1（℃）'].values)
            return cwd
        pz=pd.read_excel('d:\化工原理课程设计\塔板压降（操作压力批量计算).xls')['塔板压降(压力)（KPa）']
        zc=pd.read_excel('d:\化工原理课程设计\塔板数计算.xls')['液相组成xn']
        n_list=pd.read_excel('d:\化工原理课程设计\塔板数计算.xls')['对应塔板数n']
        cz_wdlist=[]
        jt_list=pd.read_excel('d:\化工原理课程设计\塔板数计算.xls')['精馏/提馏段']
        for i in range(len(pz)):
            wd=PlWd(pz[i],zc[i])
            cz_wdlist.append(wd)
        file=xlwt.Workbook('encoding=utf-8')
        sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
        sheet1.write(0,0,'对应塔板n')
        sheet1.write(0,1,'操作温度（℃）')
        sheet1.write(0,2,'精馏/提馏段')
        for l in range(len(cz_wdlist)):
            sheet1.write(l+1,0,float(n_list[l]))
            sheet1.write(l+1,1,float(cz_wdlist[l]))
            sheet1.write(l+1,2,jt_list[l])
        file.save("d:\化工原理课程设计\塔板温度(操作温度批量计算).xls")
    def show(): 
        t1=tk.Toplevel()
        t1.title("操作温度计算表格数据")
        data=pd.read_excel("D:\化工原理课程设计\塔板温度(操作温度批量计算).xls")
        table=ttk.Treeview(t1)
        table["columns"]=list(data.columns)
        table["show"]="headings"
        for column in table["columns"]:
            table.heading(column, text=column)
        for row in data.itertuples(index=False):
            table.insert("", "end", values=row)
        table.grid(row=0,column=0,ipadx=x,ipady=y)
        t1.configure(bg="white")
    root2=tk.Toplevel()
    root2.title("操作温度计算")
    screenWidth=root2.winfo_screenwidth()
    screenHeight=root2.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root2.geometry("%dx%d+%d+%d"%(w,h,x,y))
    pw=tk.PanedWindow(root2,orient="vertical",bg="lightgreen")
    upframe=tk.LabelFrame(pw,text="针对温度计算的一些说明",bg="lightgray",width=500,height=400,labelanchor="n")
    text=tk.Text(upframe,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ")
    text.insert("end","1.为了放方便对温度的读取，在设计程序时选择将每一块塔板所在位置的温度都计算了出来。")
    text.insert("end","\n2.计算的原理是在对应塔板的操作压力下，计算出批量温度-组成数据，据该塔板的组成，确定温度。")
    text.insert("end","\n3.根据计算原理可知，首先要计算操作压力所以千万不可跳过计算操作压力步骤。")
    text.insert("end","\n4.由于内部计算程序需要用到理论塔板计算所得结果，所以需要先进行理论塔板数计算。")
    text.insert("end","\n5.本程序使用的所有物系数据均是来源于官网：https://webbook.nist.gov/chemistry/fluid/ 。")
    text.config(state="disabled")
    text.grid(ipadx=90,ipady=90)
    pw.add(upframe)
    pw.grid(pady=30,padx=224.05)
    b1=tk.Button(root2,text="开始计算",relief="raised",bg="lightgreen",command=cZwD).grid(row=1,column=0,sticky="w",padx=224.05)
    b2=tk.Button(root2,text="表格数据查看",relief="raised",bg="lightgreen",command=show).grid(row=1,sticky="n")
    b3=tk.Button(root2,text="退出程序",bg="lightgreen",command=root2.destroy).grid(row=1,sticky="e",padx=224.05)
    root2.config(bg="lightgreen")
    root2.mainloop()    
  
    
def function10():
    import tkinter as tk 
    import tkinter.ttk as ttk
    import pandas as pd
    import xlwt
    def pJmE():
        y_zc=[]
        y1=float(y1E.get())
        M1=float(M1E.get())
        M2=float(M2E.get())
        n_list=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['对应塔板数n']
        y_zclist=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['气相组成yn+1']
        x_zclist=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['液相组成xn']
        jt_list=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['精馏/提馏段']
        n_list.pop(len(n_list)-1)
        jt_list.pop(len(jt_list)-1)
        x_zclist.pop(len(x_zclist)-1)
        y_zclist.pop(len(y_zclist)-1)
        y_zclist.pop(len(y_zclist)-1)
        y_zc.append(y1)
        for i in y_zclist:
            y_zc.append(i)
        lq_list=[]
        gs_list=[]
        for j in x_zclist:
            ML=j*M1+(1-j)*M2
            lq_list.append(ML)
        for k in y_zc:
            Mg=k*M1+(1-k)*M2
            gs_list.append(Mg)
        file=xlwt.Workbook('encoding=utf-8')
        sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
        sheet1.write(0,0,'对应塔板n')
        sheet1.write(0,1,'液相平均摩尔质量（g/mol）')
        sheet1.write(0,2,'气相平均摩尔质量（g/mol）')
        sheet1.write(0,3,'精馏/提馏段')
        for l in range(len(lq_list)):
            sheet1.write(l+1,0,float(n_list[l]))
            sheet1.write(l+1,1,float(lq_list[l]))
            sheet1.write(l+1,2,gs_list[l])    
            sheet1.write(l+1,3,jt_list[l])
        file.save("d:\化工原理课程设计\平均摩尔质量.xls")
    def show(): 
        t1=tk.Toplevel()
        t1.title("平均摩尔质量计算表格数据")
        data=pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")
        table=ttk.Treeview(t1)
        table["columns"]=list(data.columns)
        table["show"]="headings"
        for column in table["columns"]:
            table.heading(column, text=column)
        for row in data.itertuples(index=False):
            table.insert("", "end", values=row)
        table.grid(row=0,column=0,ipadx=x,ipady=y)
        t1.configure(bg="white")
    root=tk.Toplevel()
    root.title("平均摩尔质量计算")
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="平均摩尔质量计算输入框",background="lightgreen",labelanchor="n")
    y1label=tk.Label(frame,text="请输入y1（塔顶为全凝器时y1=xD）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    M1label=tk.Label(frame,text="请输入轻组分摩尔质量M1",bg="lightgreen").grid(row=1,column=0,sticky="w")
    M2label=tk.Label(frame,text="请输入重组分摩尔质量M2",bg="lightgreen").grid(row=2,column=0,sticky="w")
    y1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    M1E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    M2E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    y1E.get()
    M1E.get()
    M2E.get()
    y1E.grid(row=0,column=1)
    M1E.grid(row=1,column=1)
    M2E.grid(row=2,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=pJmE).grid(row=3,column=0,sticky="w")
    b2=tk.Button(frame,text="表格数据查看",relief="raised",bg="lightgreen",command=show).grid(row=3,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=3,sticky="e")
    frame.grid(padx=475,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()
    
    
def function11():
    import tkinter as tk 
    import tkinter.ttk as ttk
    import pandas as pd
    import xlwt
    def pJmD():
        pm=pd.read_excel("D:\化工原理课程设计\塔板压降（操作压力批量计算).xls")['塔板压降(压力)（KPa）']
        Mm=pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['气相平均摩尔质量（g/mol）']
        Tm=pd.read_excel("D:\化工原理课程设计\塔板温度(操作温度批量计算).xls")['操作温度（℃）']
        w1=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['液相组成xn']
        n_list=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['对应塔板数n']
        jt_list=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['精馏/提馏段']
        n_list.pop(len(n_list)-1)
        jt_list.pop(len(jt_list)-1)
        w1.pop(len(w1)-1)
        md_list1=[]
        md_list2=[]
        ρm_list=[]
        for i in Tm:   
            wd=float(i)
            wx_list=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")#物系数据
            bwd=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")['苯温度/℃']
            jbwd=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")['甲苯温度/℃']
            Δbwd=min(abs(bwd-wd))
            Δjbwd=min(abs(jbwd-wd))
            bwd1=wd-Δbwd
            bwd2=wd+Δbwd
            jbwd1=wd-Δjbwd
            jbwd2=wd+Δjbwd
            md1=wx_list[(bwd1<=wx_list['苯温度/℃'])&(wx_list['苯温度/℃']<=bwd2)]['苯密度/kg·m-3'].values
            md2=wx_list[(jbwd1<=wx_list['甲苯温度/℃'])&(wx_list['甲苯温度/℃']<=jbwd2)]['甲苯密度/kg·m-3'].values
            md_list1.append(float(md1))
            md_list2.append(float(md2))
        w2=1-w1
        ρVm=pm*Mm/(8.3145*(Tm+273.15))
        for j in range(len(md_list1)):
            ρm=1/((w1[j]/md_list1[j])+(w2[j]/md_list2[j]))
            ρm_list.append(ρm)
        file=xlwt.Workbook('encoding=utf-8')
        sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
        sheet1.write(0,0,'对应塔板n')
        sheet1.write(0,1,'液相平均密度（kg/m³）')
        sheet1.write(0,2,'气相平均密度（kg/m³）')
        sheet1.write(0,3,'精馏/提馏段')
        for k in range(len(ρVm)):
            sheet1.write(k+1,0,float(n_list[k]))
            sheet1.write(k+1,1,float(ρm_list[k]))
            sheet1.write(k+1,2,float(ρVm[k]))    
            sheet1.write(k+1,3,jt_list[k])
        file.save("d:\化工原理课程设计\平均密度.xls")
    def show(): 
        t1=tk.Toplevel()
        t1.title("平均密度计算表格数据")
        data=pd.read_excel("D:\化工原理课程设计\平均密度.xls")
        table=ttk.Treeview(t1)
        table["columns"]=list(data.columns)
        table["show"]="headings"
        for column in table["columns"]:
            table.heading(column, text=column)
        for row in data.itertuples(index=False):
            table.insert("", "end", values=row)
        table.grid(row=0,column=0,ipadx=x,ipady=y)
        t1.configure(bg="white")
    root3=tk.Toplevel()
    root3.title("平均密度计算")
    screenWidth=root3.winfo_screenwidth()
    screenHeight=root3.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root3.geometry("%dx%d+%d+%d"%(w,h,x,y))
    pw=tk.PanedWindow(root3,orient="vertical",bg="lightgreen")
    upframe=tk.LabelFrame(pw,text="针对平均密度计算的一些说明",bg="lightgray",width=500,height=400,labelanchor="n")
    text=tk.Text(upframe,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ")
    text.insert("end","1.为了放方便对平均密度的读取，在设计程序时选择将每一块塔板所在位置的平均密度都计算了出来。")
    text.insert("end","\n2.计算的原理是基于已经获得的，塔板压降，平均摩尔质量，操作温度以及液相组成数据，分别根据气液相平均密度计算公式：ρVm=pmMVm/RT，ρLDm=1/（w苯/ρ苯 + w甲苯/ρ甲苯）来计算气液相平均密度。")
    text.insert("end","\n3.根据计算原理可知，要先得到塔板压降，平均摩尔质量，操作温度以及液相组成数据，切不可跳过")
    text.insert("end","\n4.由于用到的数据是经过官网上的物系数据整理得到的，所以数据相对比较丰富，准确度较高，可放心使用。")
    text.insert("end","\n5.本程序使用的所有物系数据均是来源于官网，对应的连接为：https://webbook.nist.gov/chemistry/fluid/ 。")
    text.config(state="disabled")
    text.grid(ipadx=90,ipady=90)
    pw.add(upframe)
    pw.grid(pady=30,padx=224.05)
    b1=tk.Button(root3,text="开始计算",relief="raised",bg="lightgreen",command=pJmD).grid(row=1,column=0,sticky="w",padx=224.05)
    b2=tk.Button(root3,text="表格数据查看",relief="raised",bg="lightgreen",command=show).grid(row=1,sticky="n")
    b3=tk.Button(root3,text="退出程序",bg="lightgreen",command=root3.destroy).grid(row=1,sticky="e",padx=224.05)
    root3.config(bg="lightgreen")
    root3.mainloop() 
    
def function12():  
    import tkinter as tk 
    import tkinter.ttk as ttk
    import pandas as pd
    import xlwt
    import unicodeit as un 
    def yXpJzL():
        Tm=pd.read_excel("D:\化工原理课程设计\塔板温度(操作温度批量计算).xls")['操作温度（℃）']
        x苯=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['液相组成xn']
        n_list=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['对应塔板数n']
        jt_list=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['精馏/提馏段']
        n_list.pop(len(n_list)-1)
        jt_list.pop(len(jt_list)-1)
        x苯.pop(len(x苯)-1)
        σ苯_list=[]
        σ甲苯_list=[]
        σLm_list=[]
        for i in Tm:   
            wd=float(i)
            wx_list=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")#物系数据
            σ苯=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")['苯温度/℃']
            σ甲苯=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")['甲苯温度/℃']
            Δσ苯=min(abs(σ苯-wd))
            Δσ甲苯=min(abs(σ甲苯-wd))
            σ苯1=wd-Δσ苯
            σ苯2=wd+Δσ苯
            σ甲苯1=wd-Δσ甲苯
            σ甲苯2=wd+Δσ甲苯
            σ1=wx_list[(σ苯1<=wx_list['苯温度/℃'])&(wx_list['苯温度/℃']<=σ苯2)]['苯张力/N·m-1'].values
            σ2=wx_list[(σ甲苯1<=wx_list['甲苯温度/℃'])&(wx_list['甲苯温度/℃']<=σ甲苯2)]['甲苯张力/N·m-1'].values
            σ苯_list.append(float(σ1))
            σ甲苯_list.append(float(σ2))
        for j in range(len(σ苯_list)):
            σLm=x苯[j]*σ苯_list[j]+(1-x苯[j])*σ甲苯_list[j]
            σLm_list.append(σLm)    
        file=xlwt.Workbook('encoding=utf-8')
        sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
        sheet1.write(0,0,'对应塔板n')
        sheet1.write(0,1,'液相平均表面张力（N/m）')
        sheet1.write(0,2,'精馏/提馏段')
        for k in range(len(σ苯_list)):
            sheet1.write(k+1,0,float(n_list[k]))
            sheet1.write(k+1,1,float(σLm_list[k]))  
            sheet1.write(k+1,2,jt_list[k])
        file.save("d:\化工原理课程设计\液相平均表面张力.xls")
    def show(): 
        t1=tk.Toplevel()
        t1.title("平均密度计算表格数据")
        data=pd.read_excel("D:\化工原理课程设计\液相平均表面张力.xls")
        table=ttk.Treeview(t1)
        table["columns"]=list(data.columns)
        table["show"]="headings"
        for column in table["columns"]:
            table.heading(column, text=column)
        for row in data.itertuples(index=False):
            table.insert("", "end", values=row)
        table.grid(row=0,column=0,ipadx=x,ipady=y)
        t1.configure(bg="white")
    root4=tk.Toplevel()
    root4.title("液相平均表面张力计算")
    screenWidth=root4.winfo_screenwidth()
    screenHeight=root4.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root4.geometry("%dx%d+%d+%d"%(w,h,x,y))
    pw=tk.PanedWindow(root4,orient="vertical",bg="lightgreen")
    upframe=tk.LabelFrame(pw,text="针对液相平均表面张力计算的一些说明",bg="lightgray",width=500,height=400,labelanchor="n")
    text=tk.Text(upframe,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ")
    text.insert("end","1.为了放方便对平均液相表面张力的读取，在设计程序时选择将每一块塔板所在位置的平均液相表面张力都计算了出来。")
    text.insert("end","\n2.计算的原理是基于已经获得的操作温度，每块塔板苯的液相组成数据，分别根据公式：{}来计算气液相平均密度。".format(un.replace("σ_{lm}=∑x_{i}σ_{i}")))
    text.insert("end","\n3.根据计算原理可知，要先得到操作温度，每块塔板苯的液相组成数据，切不可跳过")
    text.insert("end","\n4.由于用到的数据是经过官网上的物系数据整理得到的，所以数据相对比较丰富，准确度较高，可放心使用。")
    text.insert("end","\n5.本程序使用的所有物系数据均是来源于官网，对应的连接为：https://webbook.nist.gov/chemistry/fluid/ 。")
    text.config(state="disabled")
    text.grid(ipadx=90,ipady=90)
    pw.add(upframe)
    pw.grid(pady=30,padx=224.05)
    b1=tk.Button(root4,text="开始计算",relief="raised",bg="lightgreen",command=yXpJzL).grid(row=1,column=0,sticky="w",padx=224.05)
    b2=tk.Button(root4,text="表格数据查看",relief="raised",bg="lightgreen",command=show).grid(row=1,sticky="n")
    b3=tk.Button(root4,text="退出程序",bg="lightgreen",command=root4.destroy).grid(row=1,sticky="e",padx=224.05)
    root4.config(bg="lightgreen")
    root4.mainloop()
   

def function13():    
    import tkinter as tk 
    import tkinter.ttk as ttk
    import pandas as pd
    import math
    import xlwt
    import unicodeit as un 
    def yXpJnD():   
        Tm=pd.read_excel("D:\化工原理课程设计\塔板温度(操作温度批量计算).xls")['操作温度（℃）']
        x苯=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['液相组成xn']
        n_list=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['对应塔板数n']
        jt_list=pd.read_excel("D:\化工原理课程设计\塔板数计算.xls")['精馏/提馏段']
        n_list.pop(len(n_list)-1)
        jt_list.pop(len(jt_list)-1)
        x苯.pop(len(x苯)-1)
        μ苯_list=[]
        μ甲苯_list=[]
        μm_list=[]
        for i in Tm:   
            wd=float(i)
            wx_list=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")#物系数据
            μ苯=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")['苯温度/℃']
            μ甲苯=pd.read_excel("D:\数据生成及查询\物系数据.xlsx")['甲苯温度/℃']
            Δμ苯=min(abs(μ苯-wd))
            Δμ甲苯=min(abs(μ甲苯-wd))
            μ苯1=wd-Δμ苯
            μ苯2=wd+Δμ苯
            μ甲苯1=wd-Δμ甲苯
            μ甲苯2=wd+Δμ甲苯
            μ1=wx_list[(μ苯1<=wx_list['苯温度/℃'])&(wx_list['苯温度/℃']<=μ苯2)]['苯黏度/μPa·s'].values
            μ2=wx_list[(μ甲苯1<=wx_list['甲苯温度/℃'])&(wx_list['甲苯温度/℃']<=μ甲苯2)]['甲苯黏度/μPa·s'].values
            μ苯_list.append(float(μ1))
            μ甲苯_list.append(float(μ2))
        for j in range(len(μ苯_list)):
           μm=math.pow(10, (x苯[j]*math.log10(μ苯_list[j])+(1-x苯[j])*math.log10(μ甲苯_list[j]))) 
           μm_list.append(μm)
        file=xlwt.Workbook('encoding=utf-8')
        sheet1=file.add_sheet('sheet1',cell_overwrite_ok=True)
        sheet1.write(0,0,'对应塔板n')
        sheet1.write(0,1,'液相平均黏度（μPa·s）')
        sheet1.write(0,2,'精馏/提馏段')
        for k in range(len(μ苯_list)):
            sheet1.write(k+1,0,float(n_list[k]))
            sheet1.write(k+1,1,float(μm_list[k]))  
            sheet1.write(k+1,2,jt_list[k])
        file.save("d:\化工原理课程设计\液相平均黏度.xls")
    def show(): 
        t1=tk.Toplevel()
        t1.title("液相平均黏度计算表格数据")
        data=pd.read_excel("D:\化工原理课程设计\液相平均黏度.xls")
        table=ttk.Treeview(t1)
        table["columns"]=list(data.columns)
        table["show"]="headings"
        for column in table["columns"]:
            table.heading(column, text=column)
        for row in data.itertuples(index=False):
            table.insert("", "end", values=row)
        table.grid(row=0,column=0,ipadx=x,ipady=y)
        t1.configure(bg="white")
    root5=tk.Toplevel()
    root5.title("液相平均黏度计算")
    screenWidth=root5.winfo_screenwidth()
    screenHeight=root5.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root5.geometry("%dx%d+%d+%d"%(w,h,x,y))
    pw=tk.PanedWindow(root5,orient="vertical",bg="lightgreen")
    upframe=tk.LabelFrame(pw,text="针对液相平均黏度计算的一些说明",bg="lightgray",width=500,height=400,labelanchor="n")
    text=tk.Text(upframe,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ")
    text.insert("end","1.为了放方便对液相平均黏度的读取，在设计程序时选择将每一块塔板所在位置的液相平均黏度都计算了出来。")
    text.insert("end","\n2.计算的原理是在对应塔板的操作温度和液相组成条件下，根据公式：{}可以计算出平均液相黏度。".format(un.replace("lgμ_{m}=∑x_{i}lgμ_{i}")))
    text.insert("end","\n3.根据计算原理可知，要先知道操作温度和液相组成，所以切不可随便跳过这些步骤。")
    text.insert("end","\n4.内部数据均是根据官网物系数据处理得到，较为精确，可以放心使用。")
    text.insert("end","\n5.本程序使用的所有物系数据均是来源于官网：https://webbook.nist.gov/chemistry/fluid/ 。")
    text.config(state="disabled")
    text.grid(ipadx=90,ipady=90)
    pw.add(upframe)
    pw.grid(pady=30,padx=224.05)
    b1=tk.Button(root5,text="开始计算",relief="raised",bg="lightgreen",command=yXpJnD).grid(row=1,column=0,sticky="w",padx=224.05)
    b2=tk.Button(root5,text="表格数据查看",relief="raised",bg="lightgreen",command=show).grid(row=1,sticky="n")
    b3=tk.Button(root5,text="退出程序",bg="lightgreen",command=root5.destroy).grid(row=1,sticky="e",padx=224.05)
    root5.config(bg="lightgreen")
    root5.mainloop()  
  
    
def function14():
    import tkinter as tk
    import pandas as pd
    str_list=[]
    def tJlL():
        R=float(RE.get())
        D=float(DE.get())
        q=float(qE.get())
        F=float(FE.get())
        jt=list(pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['精馏/提馏段']).index('进料')#获取进料板的索引值
        Mg1=pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['气相平均摩尔质量（g/mol）'][:jt]
        ρg1=pd.read_excel("D:\化工原理课程设计\平均密度.xls")['气相平均密度（kg/m³）'][:jt]
        Mg2=pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['气相平均摩尔质量（g/mol）'][jt:]
        ρg2=pd.read_excel("D:\化工原理课程设计\平均密度.xls")['气相平均密度（kg/m³）'][jt:]
        ML1=pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['液相平均摩尔质量（g/mol）'][:jt]
        ρL1=pd.read_excel("D:\化工原理课程设计\平均密度.xls")['液相平均密度（kg/m³）'][:jt]
        ML2=pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['液相平均摩尔质量（g/mol）'][jt:]
        ρL2=pd.read_excel("D:\化工原理课程设计\平均密度.xls")['液相平均密度（kg/m³）'][jt:]
        Vj=(R+1)*D
        Vt=Vj-(1-q)*F
        Lj=R*D
        Lt=Lj+q*F
        Mmj=Mg1.mean()#精馏段气相平均摩尔质量
        Mmt=Mg2.mean()#提馏段气相平均摩尔质量
        ρVj=ρg1.mean()#精馏段气相平均密度
        ρVt=ρg2.mean()#提馏段气相平均密度
        Mm_j=ML1.mean()#精馏段液相平均摩尔质量
        Mm_t=ML2.mean()#提馏段液相平均摩尔质量
        ρV_j=ρL1.mean()#精馏段液相平均密度
        ρV_t=ρL2.mean()#提馏段液相平均密度
        Vsj=Vj*Mmj/(3600*ρVj)
        Vst=Vt*Mmt/(3600*ρVt)
        Lsj=Lj*Mm_j/(3600*ρV_j)
        Lst=Lt*Mm_t/(3600*ρV_t)
        with open('D:/化工原理课程设计/输出数据汇总.txt','a',encoding='utf-8') as f:
            f.writelines("\n")
            f.writelines("\n对应的精馏段气相平均摩尔质量Mm为：\n{}g/mol".format(Mmj))
            f.writelines("\n对应的提馏段气相平均摩尔质量Mm’为：\n{}g/mol".format(Mmt))
            f.writelines("\n对应的精馏段气相平均密度ρV为：\n{}kg/m³".format(ρVj))
            f.writelines("\n对应的提馏段气相平均密度ρV’为：\n{}kg/m³".format(ρVt))
            f.writelines("\n对应的精馏段液相平均摩尔质量MmL为：\n{}g/mol".format(Mm_j))
            f.writelines("\n对应的精馏段液相平均摩尔质量MmL’为：\n{}g/mol".format(Mm_t))
            f.writelines("\n对应的精馏段液相平均密度ρL为：\n{}kg/m³".format(ρV_j))
            f.writelines("\n对应的提馏段液相平均密度ρL’为：\n{}kg/m³".format(ρV_t))
            f.writelines("\n对应的精馏段气相体积流量Vs为：\n{}m³/s".format(Vsj))
            f.writelines("\n对应的提馏段气相体积流量Vs’为：\n{}m³/s".format(Vst))
            f.writelines("\n对应的精馏段液相体积流量Ls为：\n{}m³/s".format(Lsj))
            f.writelines("\n对应的提馏段液相体积流量Ls’为：\n{}m³/s".format(Lst))
        f.close()  
        t=tk.Toplevel()
        t.title("体积流量计算结果")
        text=tk.Text(t,height=15,width=40)
        text.insert("end","\n\n对应的精馏段气相平均摩尔质量Mm为：\n{}g/mol\n对应的提馏段气相平均摩尔质量Mm’为：\n{}g/mol\n对应的精馏段气相平均密度ρV为：\n{}kg/m³\n对应的提馏段气相平均密度ρV’为：\n{}kg/m³\n对应的精馏段液相平均摩尔质量MmL为：\n{}g/mol\n对应的精馏段液相平均摩尔质量MmL’为：\n{}g/mol\n对应的精馏段液相平均密度ρL为：\n{}kg/m³\n对应的提馏段液相平均密度ρL’为：\n{}kg/m³\n对应的精馏段气相体积流量Vs为：\n{}m³/s\n对应的提馏段气相体积流量Vs’为：\n{}m³/s\n对应的精馏段液相体积流量Ls为：\n{}m³/s\n对应的提馏段液相体积流量Ls’为：\n{}m³/s"
                    .format(Mmj,Mmt,ρVj,ρVt,Mm_j,Mm_t,ρV_j,ρV_t,Vsj,Vst,Lsj,Lst))
        text.config(state="disabled",font="SongTi",bg="lightgreen")
        text.pack(side="left",fill="both",expand=True)
        str_list.append(Mmj)
        str_list.append(Mmt)
        str_list.append(ρVj)
        str_list.append(ρVt)
        str_list.append(Mm_j)
        str_list.append(Mm_t)
        str_list.append(ρV_j)
        str_list.append(ρV_t)
        str_list.append(Vsj)
        str_list.append(Vst)
        str_list.append(Lsj)
        str_list.append(Lst)
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n对应的精馏段气相平均摩尔质量Mm为：\n{}g/mol\n对应的提馏段气相平均摩尔质量Mm’为：\n{}g/mol\n对应的精馏段气相平均密度ρV为：\n{}kg/m³\n对应的提馏段气相平均密度ρV’为：\n{}kg/m³\n对应的精馏段液相平均摩尔质量MmL为：\n{}g/mol\n对应的精馏段液相平均摩尔质量MmL’为：\n{}g/mol\n对应的精馏段液相平均密度ρL为：\n{}kg/m³\n对应的提馏段液相平均密度ρL’为：\n{}kg/m³\n对应的精馏段气相体积流量Vs为：\n{}m³/s\n对应的提馏段气相体积流量Vs’为：\n{}m³/s\n对应的精馏段液相体积流量Ls为：\n{}m³/s\n对应的提馏段液相体积流量Ls’为：\n{}m³/s".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6],str_list[7],str_list[8],str_list[9],str_list[10],str_list[11])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    root=tk.Toplevel()
    root.title("体积流量计算")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="体积流量计算输入框",background="lightgreen",labelanchor="n")
    Rlabel=tk.Label(frame,text="请输入回流比R",bg="lightgreen").grid(row=0,column=0,sticky="w")
    Dlabel=tk.Label(frame,text="请输入塔顶产品流量D（kmol/h）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    qlabel=tk.Label(frame,text="请输入进料热状态q",bg="lightgreen").grid(row=2,column=0,sticky="w")
    Flabel=tk.Label(frame,text="请输入进料液流量F（kmol/h）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    RE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    DE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    qE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    FE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    RE.get()
    DE.get()
    qE.get()
    FE.get()
    RE.grid(row=0,column=1)
    DE.grid(row=1,column=1)
    qE.grid(row=2,column=1)
    FE.grid(row=3,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=tJlL).grid(row=4,column=0,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=delete).grid(row=4,columnspan=2,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=4,columnspan=2,sticky="e")
    frame.grid(padx=475,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()
     
    
def function15():
    import tkinter as tk
    import pandas as pd
    str_list=[]
    def tJjS():
        R=float(RE.get())
        D=float(DE.get())
        q=float(qE.get())
        F=float(FE.get())
        Δh=float(ΔhE.get())
        yz=float(yzE.get())#对应的多少倍最大气速
        jt=list(pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['精馏/提馏段']).index('进料')#获取进料板的索引值
        Mg1=(pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['气相平均摩尔质量（g/mol）'][:jt]).mean()#精馏段的均值
        ρg1=(pd.read_excel("D:\化工原理课程设计\平均密度.xls")['气相平均密度（kg/m³）'][:jt]).mean()#精馏段的均值
        Mg2=(pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['气相平均摩尔质量（g/mol）'][jt:]).mean()#提馏段的均值
        ρg2=(pd.read_excel("D:\化工原理课程设计\平均密度.xls")['气相平均密度（kg/m³）'][jt:]).mean()#提馏段的均值
        ML1=(pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['液相平均摩尔质量（g/mol）'][:jt]).mean()#精馏段的均值
        ρL1=(pd.read_excel("D:\化工原理课程设计\平均密度.xls")['液相平均密度（kg/m³）'][:jt]).mean()#精馏段的均值
        ML2=(pd.read_excel("D:\化工原理课程设计\平均摩尔质量.xls")['液相平均摩尔质量（g/mol）'][jt:]).mean()#提馏段的均值
        ρL2=(pd.read_excel("D:\化工原理课程设计\平均密度.xls")['液相平均密度（kg/m³）'][jt:]).mean()#提馏段的均值
        σ1=(pd.read_excel("D:\化工原理课程设计\液相平均表面张力.xls")['液相平均表面张力（N/m）'][:jt]).mean()#精馏段的均值
        σ2=(pd.read_excel("D:\化工原理课程设计\液相平均表面张力.xls")['液相平均表面张力（N/m）'][jt:]).mean()#提馏段的均值
        Vj=(R+1)*D
        Vt=Vj-(1-q)*F
        Lj=R*D
        Lt=Lj+q*F
        Vsj=Vj*Mg1/(3600*ρg1)
        Vst=Vt*Mg2/(3600*ρg2)
        Lsj=Lj*ML1/(3600*ρL1)
        Lst=Lt*ML2/(3600*ρL2)
        Lh_list=[Lsj,Lst]
        Vh_list=[Vsj,Vst]
        ρL_list=[ρL1,ρL2]
        ρV_list=[ρg1,ρg2]
        σ_list=[σ1,σ2]
        C20_list=[]
        umax_list=[]
        u_list=[]
        D_list=[]
        zbx_list=[]
        H_T=[0.05,0.10,0.15,0.20,0.25,0.30,0.35,0.40,0.45,0.50,0.55,0.60,0.75]
        if Δh in H_T:
            xs=pd.read_excel("D:\数据生成及查询\史密斯经验关联图数据.xlsx")
            h=format(Δh,'.2f')
            for i in range(len(Lh_list)): 
                zbx=(Lh_list[i]/Vh_list[i])*(ρL_list[i]/ρV_list[i])**(1/2)
                zbx_list.append(zbx)
                mc='{}-（Lh/Vh）·（ρL/ρV）1/2'.format(str(h))
                jg='HT-hL-{}-C20'.format(str(h))
                Δx=min(abs(xs[mc]-zbx))
                x1=zbx-Δx
                x2=zbx+Δx
                C20=xs[(x1<=xs[mc])&(xs[mc]<=x2)]#查询C20 
                C20=float(C20[jg].values)
                umax=C20*(σ_list[i]/0.02)**0.2*((ρL_list[i]-ρV_list[i])/ρV_list[i])**0.5#最大空塔气速
                u=yz*umax
                D=(4*Vh_list[i]/3.1415926535/u)**0.5#塔径
                C20_list.append(C20)
                umax_list.append(umax)
                u_list.append(u)
                D_list.append(D)
        else:
            print("输入有误，请重新输入哟！")
        with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
            f.writelines("\n")
            f.writelines("\n你选取的HT-hL最接近的数值为：\n{}".format(Δh))
            f.writelines("\n你输入的因子所对应的表达式为：\nu={}umax".format(yz))
            f.writelines("\n精馏段的液相表面张力σ为：\n{}N/m".format(σ1))
            f.writelines("\n提馏段的液相表面张力σ’为：\n{}N/m".format(σ2))
            f.writelines("\n你输入的数据在史密斯经验关联图中的横坐标数值为：\n精馏段 (Lh/Vh)*(ρL/ρV)^(1/2)={}   提馏段 (Lh/Vh)*(ρL/ρV)^(1/2)={}".format(zbx_list[0],zbx_list[1]))
            f.writelines("\n对应的经验系数分别为：\n精馏段C20={}   提馏段C20={}".format(C20_list[0],C20_list[1]))
            f.writelines("\n对应的最大空塔气速分别为：\n精馏段umax={}m/s   提馏段umax={}m/s".format(umax_list[0],umax_list[1]))
            f.writelines("\n对应的空塔气速分别为：\n精馏段u={}m/s   提馏段u={}m/s".format(u_list[0],u_list[1]))
            f.writelines("\n对应的塔径分别为：\n精馏段D={}m   提馏段D={}m".format(D_list[0],D_list[1]))
        f.close()
        str_list.append(Δh)
        str_list.append(yz)
        str_list.append(σ1)
        str_list.append(σ2)
        str_list.append(zbx_list[0])
        str_list.append(zbx_list[1])
        str_list.append(C20_list[0])
        str_list.append(C20_list[1])
        str_list.append(umax_list[0])
        str_list.append(umax_list[1])
        str_list.append(u_list[0])
        str_list.append(u_list[1])
        str_list.append(D_list[0])
        str_list.append(D_list[1])
    def dYtJ():
        if len(str_list)==0:
            printEntry.insert(0, "")
        else:
            printEntry.insert(0, "精馏段:D={}m\n提馏段:D={}m".format(str_list[12],str_list[13]))
    def nEwTj():
        D1=float(D1E.get())
        qvv=float(VE.get())
        AT=3.1415926535*D1**2/4#塔截面积计算
        u1=qvv/AT#校核后的空塔气速计算  
        with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
            f.writelines("\n输入的圆整后的塔径D为：\n{}m".format(D1))
            f.writelines("\n对应的塔截面积AT为：\n{}m²".format(AT))
            f.writelines("\n校核后的空塔气速u为：\n{}m/s".format(u1))
            str_list.append(D1)
            str_list.append(AT)
            str_list.append(u1)
            t=tk.Toplevel()
            t.title("塔径及相关参数计算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n你选取的HT-hL最接近的数值为：\n{}\n你输入的因子所对应的表达式为：\nu={}umax\n精馏段的液相表面张力σ为：\n{}N/m\n提馏段的液相表面张力σ’为：\n{}N/m\n你输入的数据在史密斯经验关联图中的横坐标数值为：\n精馏段 (Lh/Vh)*(ρL/ρV)^(1/2)={}   提馏段 (Lh/Vh)*(ρL/ρV)^(1/2)={}\n对应的经验系数分别为：\n精馏段C20={}   提馏段C20={}\n对应的最大空塔气速分别为：\n精馏段umax={}m/s   提馏段umax={}m/s\n对应的空塔气速分别为：\n精馏段u={}m/s   提馏段u={}m/s\n对应的塔径分别为：\n精馏段D={}m   提馏段D={}m\n输入的圆整后的塔径D为：\n{}m\n对应的塔截面积AT为：\n{}m²\n校核后的空塔气速u为：\n{}m/s".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6],str_list[7],str_list[8],str_list[9],str_list[10],str_list[11],str_list[12],str_list[13],str_list[14],str_list[15],str_list[16]))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n你选取的HT-hL最接近的数值为：\n{}\n你输入的因子所对应的表达式为：\nu={}umax\n精馏段的液相表面张力σ为：\n{}N/m\n提馏段的液相表面张力σ’为：\n{}N/m\n你输入的数据在史密斯经验关联图中的横坐标数值为：\n精馏段 (Lh/Vh)*(ρL/ρV)^(1/2)={}   提馏段 (Lh/Vh)*(ρL/ρV)^(1/2)={}\n对应的经验系数分别为：\n精馏段C20={}   提馏段C20={}\n对应的最大空塔气速分别为：\n精馏段umax={}m/s   提馏段umax={}m/s\n对应的空塔气速分别为：\n精馏段u={}m/s   提馏段u={}m/s\n对应的塔径分别为：\n精馏段D={}m   提馏段D={}m\n输入的圆整后的塔径D为：\n{}m\n对应的塔截面积AT为：\n{}m²\n校核后的空塔气速u为：\n{}m/s".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6],str_list[7],str_list[8],str_list[9],str_list[10],str_list[11],str_list[12],str_list[13],str_list[14],str_list[15],str_list[16])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def clearE():
        printEntry.delete (0, tk.END)
    root6=tk.Toplevel()
    root6.title("塔径及相关参数计算")#窗口标题
    screenWidth=root6.winfo_screenwidth()
    screenHeight=root6.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root6.geometry("%dx%d+%d+%d"%(w,h,x,y))
    pw=tk.PanedWindow(root6,orient="vertical",bg="lightgreen")
    upframe=tk.LabelFrame(pw,text="精馏段和提馏段塔径计算",bg="lightgreen",width=500,height=500,labelanchor="n")
    Rlabel=tk.Label(upframe,text="请输入回流比R",bg="lightgreen").grid(row=0,column=0,sticky="w")
    Dlabel=tk.Label(upframe,text="请输入塔顶产品流量D（kmol/h）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    qlabel=tk.Label(upframe,text="请输入进料热状态q",bg="lightgreen").grid(row=2,column=0,sticky="w")
    Flabel=tk.Label(upframe,text="请输入进料液流量F（kmol/h）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Δhlabel=tk.Label(upframe,text="请输入选择的或最接近的HT-hL",bg="lightgreen").grid(row=4,column=0,sticky="w")
    yzlabel=tk.Label(upframe,text="请输入你选择的倍数因子（u=0.6~0.8umax）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    zslabel=tk.Label(upframe,text="注：HT-hL（可取0.05、0.10、0，15、0.20、0.25、0.30、0.35、0.40、0.45、0.50、0.55、0.60、0.75）",bg="lightgreen",fg="blue").grid(row=6,column=0,sticky="n")
    RE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    DE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    qE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    FE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    ΔhE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    yzE=tk.Entry(upframe,relief="solid",cursor="hand2",bg="lightgreen")
    RE.get()
    DE.get()
    qE.get()
    FE.get()
    ΔhE.get()
    yzE.get()
    RE.grid(row=0,column=1)
    DE.grid(row=1,column=1)
    qE.grid(row=2,column=1)
    FE.grid(row=3,column=1)
    ΔhE.grid(row=4,column=1)
    yzE.grid(row=5,column=1)
    b1=tk.Button(upframe,text="开始计算",relief="raised",bg="lightgreen",command=tJjS).grid(row=7,columnspan=2,sticky="n")
    pw.add(upframe)
    downframe=tk.LabelFrame(pw,text="圆整后的塔径计算",bg="lightgreen",width=500,height=500,labelanchor="n")
    b2=tk.Button(downframe,text="查看精馏段和提馏段塔径计算结果",relief="raised",bg="lightgreen",command=dYtJ).grid(row=0,column=0,sticky="w")
    printEntry=tk.Entry(downframe,relief="groove",cursor="hand2",bg="lightgreen")
    D1label=tk.Label(downframe,text="请输入对应圆整后的塔径D（m）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    Vlabel=tk.Label(downframe,text="请输入精馏段和提馏段的平均气相体积流量（m³/s）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    D1E=tk.Entry(downframe,relief="solid",cursor="hand2",bg="lightgreen")
    VE=tk.Entry(downframe,relief="solid",cursor="hand2",bg="lightgreen")
    D1E.get()
    VE.get()
    D1E.grid(row=2,column=1,ipadx=150)
    VE.grid(row=3,column=1,ipadx=150)
    printEntry.grid(row=0,column=1,ipadx=150)
    b2=tk.Button(downframe,text="开始计算",relief="raised",bg="lightgreen",command=nEwTj).grid(row=4,column=0,sticky="w")
    b3=tk.Button(downframe,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=lambda:[delete(),clearE()]).grid(row=4,columnspan=3,sticky="n")
    b4=tk.Button(downframe,text="退出程序",bg="lightgreen",command=root6.destroy).grid(row=4,columnspan=3,sticky="e")
    pw.add(downframe)
    pw.grid(sticky="n",padx=300,pady=30)
    root6.config(bg="lightgreen")
    root6.mainloop()      
        
      
def function16():
    import tkinter as tk
    import pandas as pd
    str_list=[]
    def yXgD():
        μL=pd.read_excel("D:\化工原理课程设计\液相平均黏度.xls")['液相平均黏度（μPa·s）'].mean()/1000
        α=float(αE.get())
        NT精=float(NT精E.get())
        NT提=float(NT提E.get())
        HT=float( HTE.get())
        n间隔=float(n间隔E.get())
        H人孔=float(H人孔E.get())
        ET=0.49*(α*μL)**(-0.245)
        Np精=int(NT精/ET)
        Np提=int(NT提/ET)
        Np=Np精+Np提
        H精=format((Np精-1)*HT,'.10f')
        H提=format((Np提-1)*HT,'.10f')
        H有效=format((Np-(Np//n间隔)-1)*HT+(Np//n间隔)*H人孔,'.10f')
        with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
            f.writelines("\n")
            f.writelines("\n全塔的液相平均黏度μL为：\n{}mPa·s".format(μL))
            f.writelines("\n选取的塔板间距为：\nHT={}m".format(HT))
            f.writelines("\n你选择的人孔布置为:\n每隔{}块塔板设置一个人孔".format(n间隔))
            f.writelines("\n你选取的人孔高度为：\n{}m".format(H人孔))
            f.writelines("\n该条件下的全塔效率为：\nET={}".format(ET))
            f.writelines("\n实际精馏段板数Np精为：\n{}块".format(Np精))
            f.writelines("\n实际提馏段板数Np提为：\n{}块".format(Np提))
            f.writelines("\n实际全塔板数Np为：\n{}块".format(Np))
            f.writelines("\n精馏段的有效高度H精为：\n{}m".format(H精))
            f.writelines("\n提馏段的有效高度H提为：\n{}m".format(H提))
            f.writelines("\n精馏塔的有效高度H有效为：\n{}m".format(H有效))
        f.close()
        t=tk.Toplevel()
        t.title("精馏塔有效高度计算结果")
        text=tk.Text(t,height=15,width=40)
        text.insert("end","\n\n全塔的液相平均黏度μL为：\n{}mPa·s\n选取的塔板间距为：\nHT={}m\n你选择的人孔布置为:\n每隔{}块塔板设置一个人孔\n你选取的人孔高度为：\n{}m\n该条件下的全塔效率为：\nET={}\n实际精馏段板数Np精为：\n{}块\n实际提馏段板数Np提为：\n{}块\n实际全塔板数Np为：\n{}块\n精馏段的有效高度H精为：\n{}m\n提馏段的有效高度H提为：\n{}m\n精馏塔的有效高度H有效为：\n{}m"
                    .format(μL,HT,n间隔,H人孔,ET,Np精,Np提,Np,H精,H提,H有效))
        text.config(state="disabled",font="SongTi",bg="lightgreen")
        text.pack(side="left",fill="both",expand=True)
        str_list.append(μL)
        str_list.append(HT)
        str_list.append(n间隔)
        str_list.append(H人孔)
        str_list.append(ET)
        str_list.append(Np精)
        str_list.append(Np提)
        str_list.append(Np)
        str_list.append(H精)
        str_list.append(H提)
        str_list.append(H有效)
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n全塔的液相平均黏度μL为：\n{}mPa·s\n选取的塔板间距为：\nHT={}m\n你选择的人孔布置为:\n每隔{}块塔板设置一个人孔\n你选取的人孔高度为：\n{}m\n该条件下的全塔效率为：\nET={}\n实际精馏段板数Np精为：\n{}块\n实际提馏段板数Np提为：\n{}块\n实际全塔板数Np为：\n{}块\n精馏段的有效高度H精为：\n{}m\n提馏段的有效高度H提为：\n{}m\n精馏塔的有效高度H有效为：\n{}m".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6],str_list[7],str_list[8],str_list[9],str_list[10])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    root=tk.Toplevel()
    root.title("精馏塔有效高度计算")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="精馏塔有效高度计算输入框",background="lightgreen",labelanchor="n")
    αlabel=tk.Label(frame,text="请输入相对挥发度αm",bg="lightgreen").grid(row=0,column=0,sticky="w")
    NT精label=tk.Label(frame,text="请输入精馏段理论板数NT精",bg="lightgreen").grid(row=1,column=0,sticky="w")
    NT提label=tk.Label(frame,text="请输入提留段理论板数NT提",bg="lightgreen").grid(row=2,column=0,sticky="w")
    HTlabel=tk.Label(frame,text="请输入选取的塔板间距HT（m）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    n间隔label=tk.Label(frame,text="请输入人孔设置板层间隔数",bg="lightgreen").grid(row=4,column=0,sticky="w")
    H人孔label=tk.Label(frame,text="请输入人孔高度（一般≥600mm）（m）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    zslabel=tk.Label(frame,text="注：一般每隔10-20层板设置一个人孔,所以间隔数取10-20之间的整数；板间距HT与塔径的关系为：D=0.3~0.5m→HT=200~300mm；D=0.5~0.8m→HT=250~350mm；D=0.8~1.6m→HT=350~450mm；D=1.6~2.0m→HT=450~600mm。",bg="lightgreen",fg="blue",wraplength=500).grid(row=6,column=0,sticky="w")
    αE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    NT精E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    NT提E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    HTE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    n间隔E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    H人孔E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    αE.get()
    NT精E.get()
    NT提E.get()
    HTE.get()
    n间隔E.get()
    H人孔E.get()
    αE.grid(row=0,column=1)
    NT精E.grid(row=1,column=1)
    NT提E.grid(row=2,column=1)
    HTE.grid(row=3,column=1)
    n间隔E.grid(row=4,column=1)
    H人孔E.grid(row=5,column=1)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=yXgD).grid(row=7,columnspan=2,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=delete).grid(row=7,columnspan=2,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=7,columnspan=2,sticky="e")
    frame.grid(padx=350,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()


def function17():  
    import tkinter as tk
    import pandas as pd
    str_list=[]
    def yLzZ():
        Ez=pd.read_excel("D:\数据生成及查询\液流收缩系数.xlsx")
        D=float(DE.get())
        n=float(nE.get())
        Ls=float(LsE.get())
        Lst=float(LstE.get())
        HT=float(HTE.get())
        HT_hL=float(HT_hLE.get())
        Lh=((Ls+Lst)/2)*3600
        hL=HT-HT_hL
        bt1='{}-Lw/D'.format(str(format(n,'.1f')))
        bt2='E{}'.format(str(format(n,'.1f')))
        #print(bt)
        Lw=n*D
        x=Lh/(Lw)**(2.5)
        Δx=min(abs(Ez[bt1]-x))
        x1=x-Δx
        x2=x+Δx
        E=Ez[(x1<=Ez[bt1])&(Ez[bt1]<=x2)]
        E=float(E[bt2].values)
        how=2.84*E*(10**(-3))*(Lh/Lw)**(2/3)
        hw=hL-how
        if 0.006<=how<=0.07:
            printEntry.insert(0, "满足一般平直堰的要求!")
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n根据输入数据可知堰长与塔径的确定表达式为：\nLw={}D".format(n))
                f.writelines("\n精馏段和提馏段的平均液相流量L为：\nL={}m³/h={}m³/s".format(Lh,Lh/3600))
                f.writelines("\n对应的液流收缩系数E为：\n{}".format(E))
                f.writelines("\n对应的堰长Lw为：\n{}m".format(Lw))
                f.writelines("\n对应堰上清液层高度how为：\n{}m".format(how))
                f.writelines("\n对应堰高hw为：\n{}m".format(hw))
                str_list.append(n)
                str_list.append(Lh)
                str_list.append(Lh/3600)
                str_list.append(E)
                str_list.append(Lw)
                str_list.append(how)
                str_list.append(hw)
            f.close()
            t=tk.Toplevel()
            t.title("溢流装置及相关参数计算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n根据输入数据可知堰长与塔径的确定表达式为：\nLw={}D\n精馏段和提馏段的平均液相流量L为：\nL={}m³/h={}m³/s\n对应的液流收缩系数E为：\n{}\n对应的堰长Lw为：\n{}m\n对应堰上清液层高度how为：\n{}m\n对应堰高hw为：\n{}m"
                        .format(n,Lh,Lh/3600,E,Lw,how,hw))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        else:
            printEntry.insert(0, "不满足一般平直堰的要求哟！")
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n根据输入数据可知堰长与塔径的确定表达式为：\nLw={}D\n精馏段和提馏段的平均液相流量L为：\nL={}m³/h={}m³/s\n对应的液流收缩系数E为：\n{}\n对应的堰长Lw为：\n{}m\n对应堰上清液层高度how为：\n{}m\n对应堰高hw为：\n{}m".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def clearE():
        printEntry.delete (0, tk.END)
    root=tk.Toplevel()
    root.title("溢流装置及相关参数计算")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="溢流装置及相关参数计算输入框",background="lightgreen",labelanchor="n")
    Dlabel=tk.Label(frame,text="请输入塔径D（m）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    nlabel=tk.Label(frame,text="请输入求取堰长Lw所需倍数[Lw=(0.6-0.8)D]（m）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    Lslabel=tk.Label(frame,text="请输入精馏段液相流量Ls（m³/s）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    Lstlabel=tk.Label(frame,text="请输入提馏段液相流量Ls’（m³/s）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    HTlabel=tk.Label(frame,text="请输入塔板间距HT（m）",bg="lightgreen").grid(row=4,column=0,sticky="w")
    HT_hLlabel=tk.Label(frame,text="请输入你选择的HT-hL值",bg="lightgreen").grid(row=5,column=0,sticky="w")
    DE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    nE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    LsE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    LstE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    HTE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    HT_hLE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    printEntry=tk.Entry(frame,relief="groove",cursor="hand2",bg="lightgreen",fg="blue")
    DE.get()
    nE.get()
    LsE.get()
    LstE.get()
    HTE.get()
    HT_hLE.get()
    DE.grid(row=0,column=1)
    nE.grid(row=1,column=1)
    LsE.grid(row=2,column=1)
    LstE.grid(row=3,column=1)
    HTE.grid(row=4,column=1)
    HT_hLE.grid(row=5,column=1)
    printEntry.grid(row=7,column=0,ipadx=100)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=yLzZ).grid(row=8,columnspan=2,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=lambda:[delete(),clearE()]).grid(row=8,columnspan=2,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=8,columnspan=2,sticky="e")
    frame.grid(padx=400,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()       
       

def function18():    
    import tkinter as tk
    import pandas as pd
    str_list=[]
    def gXjY():
        yz=pd.read_excel("D:\数据生成及查询\弓形降液管参数.xlsx")
        Lw=float(LwE.get())
        D=float(DE.get())
        AT = float(ATE.get())
        HT=float(HTE.get())
        Ls=float(LsE.get())
        u0=float(u0E.get())
        bz = Lw/D
        Δbz1=min(abs(yz['lw/D-1']-bz))
        Δbz2=min(abs(yz['lw/D-2']-bz))
        bz1=bz-Δbz1
        bz2=bz+Δbz1
        bz3=bz-Δbz2
        bz4=bz+Δbz2
        yz1=yz[(bz1<=yz['lw/D-1'])&(yz['lw/D-1']<=bz2)]
        yz2=yz[(bz3<=yz['lw/D-2'])&(yz['lw/D-2']<=bz4)]
        wd_D=float(yz1['Wd/D'].values)
        Af_AT=float(yz2['Af/AT'].values)
        Wd=wd_D*D
        Af=Af_AT*AT
        τ=Af*HT/Ls
        ho=Ls/(Lw*u0)
        str_list.append(u0)
        str_list.append(wd_D)
        str_list.append(Af_AT)
        str_list.append(Wd)
        str_list.append(Af)
        str_list.append(τ)
        str_list.append(ho)
        if τ > 5:
            printEntry.insert(0, "τ值满足条件！")
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n你选择的液体通过降液管底隙时的流速为：\nu0={}m/s".format(u0))
                f.writelines("\n对应Wd/D的比值为：\n{}".format(wd_D))
                f.writelines("\n对应Af/AT的比值为：\n{}".format(Af_AT))
                f.writelines("\n对应的弓形降液管宽度Wd为：\n{}m".format(Wd))
                f.writelines("\n对应的弓形降液管截面积Af为：\n{}m²".format(Af))
                f.writelines("\n对应的停留时间τ为：\n{}s".format(τ))
                f.writelines("\n对应的降液管底隙高度ho为：\n{}m".format(ho))
            f.close()
            t=tk.Toplevel()
            t.title("弓形降液管参数计算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n你选择的液体通过降液管底隙时的流速为：\nu0={}m/s\n对应Wd/D的比值为：\n{}\n对应Af/AT的比值为：\n{}\n对应的弓形降液管宽度Wd为：\n{}m\n对应的弓形降液管截面积Af为：\n{}m²\n对应的停留时间τ为：\n{}s\n对应的降液管底隙高度ho为：\n{}m"
                        .format(u0,wd_D,Af_AT,Wd,Af,τ,ho))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        elif τ > 3 :
            printEntry.insert(0, "τ值满足条件！")
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n你选择的液体通过降液管底隙时的流速为：\nu0={}m/s".format(u0))
                f.writelines("\n对应Wd/D的比值为：\n{}".format(wd_D))
                f.writelines("\n对应Af/AT的比值为：\n{}".format(Af_AT))
                f.writelines("\n对应的弓形降液管宽度Wd为：\n{}m".format(Wd))
                f.writelines("\n对应的弓形降液管截面积Af为：\n{}m²".format(Af))
                f.writelines("\n对应的停留时间τ为：\n{}s".format(τ))
                f.writelines("\n对应的降液管底隙高度ho为：\n{}m".format(ho))
            f.close()
            t=tk.Toplevel()
            t.title("弓形降液管参数计算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n你选择的液体通过降液管底隙时的流速为：\nu0={}m/s\n对应Wd/D的比值为：\n{}\n对应Af/AT的比值为：\n{}\n对应的弓形降液管宽度Wd为：\n{}m\n对应的弓形降液管截面积Af为：\n{}m²\n对应的停留时间τ为：\n{}s\n对应的降液管底隙高度ho为：\n{}m"
                        .format(u0,wd_D,Af_AT,Wd,Af,τ,ho))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        else:
            printEntry.insert(0, "τ值不满足条件！请大佬调整可调输入的参数！")
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n你选择的液体通过降液管底隙时的流速为：\nu0={}m/s\n对应Wd/D的比值为：\n{}\n对应Af/AT的比值为：\n{}\n对应的弓形降液管宽度Wd为：\n{}m\n对应的弓形降液管截面积Af为：\n{}m²\n对应的停留时间τ为：\n{}s\n对应的降液管底隙高度ho为：\n{}m".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def clearE():
        printEntry.delete (0, tk.END)
    root=tk.Toplevel()
    root.title("弓形降液管参数的确定")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="弓形降液管参数计算输入框",background="lightgreen",labelanchor="n")
    Lwlabel=tk.Label(frame,text="请输入堰长Lw（m）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    Dlabel=tk.Label(frame,text="请输入塔径D（m）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    ATlabel=tk.Label(frame,text="请输入精馏塔的截面积AT（m²）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    HTlabel=tk.Label(frame,text="请输入精馏塔板间距HT（m）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Lslabel=tk.Label(frame,text="请输入精馏塔的平均液相流量L（m³/s）",bg="lightgreen").grid(row=4,column=0,sticky="w")
    u0Llabel=tk.Label(frame,text="请输入液体通过底隙时的流速u0’（取0.07~0.25m/s）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    LwE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    DE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    ATE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    HTE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    LsE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    u0E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    printEntry=tk.Entry(frame,relief="groove",cursor="hand2",bg="lightgreen",fg="blue")
    LwE.get()
    DE.get()
    ATE.get()
    HTE.get()
    LsE.get()
    u0E.get()
    LwE.grid(row=0,column=1)
    DE.grid(row=1,column=1)
    ATE.grid(row=2,column=1)
    HTE.grid(row=3,column=1)
    LsE.grid(row=4,column=1)
    u0E.grid(row=5,column=1)
    printEntry.grid(row=6,column=0,ipadx=100)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=gXjY).grid(row=7,columnspan=2,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=lambda:[delete(),clearE()]).grid(row=7,columnspan=2,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=7,columnspan=2,sticky="e")
    frame.grid(padx=400,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()    
       

def function19():  
    import tkinter as tk
    import math
    str_list=[]
    def tBsK():
        Wc=float(WcE.get())#转化为国际单位（下同）
        Ws=float(WsE.get())
        D=float(DE.get())
        Wd=float(WdE.get())
        d0=float(d0E.get())
        txs=float(txsE.get())
        t1=int(txs*d0*1000)/1000
        x=D/2-(Wd+Ws)
        r=D/2-Wc
        Aa=2*(x*(r**(2)-x**(2))**(1/2)+r**(2)*math.asin(x/r))
        φ=0.907*(d0/t1)**(2)
        n=int(φ*Aa/(0.785*d0**(2)))
        if    0.08<=  φ  <=0.15:
            printEntry.insert(0, "符合一般开孔率0.08~0.15的范围，可用！")
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8')  as  f:
                f.writelines("\n")
                f.writelines("\n你所选取的边缘区宽度为：\nWc={}m".format(Wc))
                f.writelines("\n你所选取的安定区宽度为：\nWs={}m".format(Ws))
                f.writelines("\n你所选取的筛孔直径为：\nd0={}m".format(d0))
                f.writelines("\n你所选取的系数以及对应的孔中心距离为：\nt={}d0≈{}m".format(txs,t1))
                f.writelines("\n该条件下对应的有效传质面积Aa为：\n{}m²".format(Aa))
                f.writelines("\n该条件下对应的开孔率φ为：\n{}".format(φ))
                f.writelines("\n该条件下对应的筛孔数目n为：\n{}个".format(n))
                str_list.append(Wc)
                str_list.append(Ws)
                str_list.append(d0)
                str_list.append(txs)
                str_list.append(t1)
                str_list.append(Aa)
                str_list.append(φ)
                str_list.append(n)
            f.close()
            t=tk.Toplevel()
            t.title("塔板布置及筛孔参数计算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n你所选取的边缘区宽度为：\nWc={}m\n你所选取的安定区宽度为：\nWs={}m\n你所选取的筛孔直径为：\nd0={}m\n你所选取的系数以及对应的孔中心距离为：\nt={}d0≈{}m\n该条件下对应的有效传质面积Aa为：\n{}m²\n该条件下对应的开孔率φ为：\n{}\n该条件下对应的筛孔数目n为：\n{}个"
                        .format(Wc,Ws,d0,txs,t1,Aa,φ,n))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        else:
            printEntry.insert(0, "您可以调整一下可调参数，使其符合0.08~0.15的常规范围哟！")
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n你所选取的边缘区宽度为：\nWc={}m\n你所选取的安定区宽度为：\nWs={}m\n你所选取的筛孔直径为：\nd0={}m\n你所选取的系数以及对应的孔中心距离为：\nt={}d0≈{}m\n该条件下对应的有效传质面积Aa为：\n{}m²\n该条件下对应的开孔率φ为：\n{}\n该条件下对应的筛孔数目n为：\n{}个".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6],str_list[7])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def clearE():
        printEntry.delete (0, tk.END)
    root=tk.Toplevel()
    root.title("塔板布置及筛孔参数计算")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="塔板布置及筛孔参数计算输入框",background="lightgreen",labelanchor="n")
    Wclabel=tk.Label(frame,text="请输入边缘区宽度Wc（50~70mm）（m）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    Wslabel=tk.Label(frame,text="请输入安定区宽度Ws（m）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    Dlabel=tk.Label(frame,text="请输入塔径D（m）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    Wdlabel=tk.Label(frame,text="请输入弓形降液管宽度Wd（m）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    d0label=tk.Label(frame,text="请输入筛孔直径d0（3~8mm）（m）",bg="lightgreen").grid(row=4,column=0,sticky="w")
    txsLlabel=tk.Label(frame,text="请输入孔中心距对应系数（取2.5~5）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    zslabel=tk.Label(frame,text="注：安定区宽度Ws在D<1.5时取值为60~75mm;当D>1.5时取值为80~110mm。",bg="lightgreen",fg="blue",wraplength=660).grid(row=6,column=0,sticky="w")
    WcE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    WsE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    DE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    WdE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    d0E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    txsE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    printEntry=tk.Entry(frame,relief="groove",cursor="hand2",bg="lightgreen",fg="red")
    WcE.get()
    WsE.get()
    DE.get()
    WdE.get()
    d0E.get()
    txsE.get()
    WcE.grid(row=0,column=1)
    WsE.grid(row=1,column=1)
    DE.grid(row=2,column=1)
    WdE.grid(row=3,column=1)
    d0E.grid(row=4,column=1)
    txsE.grid(row=5,column=1)
    printEntry.grid(row=7,column=0,ipadx=100)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=tBsK).grid(row=8,columnspan=2,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=lambda:[delete(),clearE()]).grid(row=8,columnspan=2,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=8,columnspan=2,sticky="e")
    frame.grid(padx=400,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()       
       
    
       
    
def function20():    
    import tkinter as tk
    import pandas as pd
    str_list=[]
    def jYgLtYs():#降液管流体力学验算
        C0=pd.read_excel("D:\数据生成及查询\孔流系数查询.xlsx")
        β=pd.read_excel("D:\数据生成及查询\充气系数查询.xlsx")
        ρV=pd.read_excel("D:\化工原理课程设计\平均密度.xls")['气相平均密度（kg/m³）'].mean()
        ρL=pd.read_excel("D:\化工原理课程设计\平均密度.xls")['液相平均密度（kg/m³）'].mean()
        σ=pd.read_excel("D:\化工原理课程设计\液相平均表面张力.xls")['液相平均表面张力（N/m）'].mean()
        Lw=float(LwE.get())
        HT=float(HTE.get())
        d0=float(d0E.get())
        δ=float(δE.get())
        Vs=float(VsE.get())
        Vst=float(VstE.get())
        L=float(LE.get())
        AT=float(ATE.get())
        Af=float(AfE.get())
        hw=float(hwE.get())
        how=float(howE.get())
        ho=float(hoE.get())
        n=float(nE.get())
        Φ=float(ΦE.get())
        V=(Vs+Vst)/2
        C0x=d0/δ
        βx=(V/(AT-2*Af))*(ρV)**(1/2)
        ΔC0x=min(abs(C0['d0/δ']-C0x))#Fa计算
        Δβx=min(abs(β['Fa']-βx))
        C0x1=C0x-ΔC0x
        C0x2=C0x+ΔC0x
        βx1=βx-Δβx
        βx2=βx+Δβx
        C0Sz=C0[(C0x1<=C0['d0/δ'])&(C0['d0/δ']<=C0x2)]
        βSz=β[(βx1<=β['Fa'])&(β['Fa']<=βx2)]
        C0=float(C0Sz['C0'].values)
        β=float(βSz['β'].values)
        hc=(1/(2*9.8))*(ρV/ρL)*(4*V/(C0*n*3.1415926535*((d0/1000)**(2))))**(2)
        hl=β*(hw+how)
        hσ=4*σ/(d0*ρL*9.8/1000)
        hp=hc+hl+hσ
        Δp=ρL*9.8*hp
        hd=0.153*(L/(Lw*ho))**(2)
        Hd=hw+how+hp+hd
        if 265<= Δp <=530:
            printEntry.insert(0, "压力符合265~530Pa的要求！\n压力核验通过！")
        else:
            printEntry.insert(0, "压力不符合265~530Pa的要求！\n压力核验不通过！")
        if Hd <= Φ*(HT+hw):
            printEntry.insert(0, "Hd满足不发生淹塔现象Hd≤Φ*(HT+hw)的条件！\n降液管内液体高度核算过关！")
        else:
            printEntry.insert(0, "Hd不满足不发生淹塔现象Hd≤Φ*(HT+hw)的条件！\n降液管内液体高度核算不过关！")
        if 265<= Δp <=530  and   Hd <= Φ*(HT+hw):
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8')  as  f:
                f.writelines("\n")
                f.writelines("\n你所输入的钢板厚度为：\nδ={}mm".format(δ))
                f.writelines("\n你所输入的相对泡沫密度为：\nΦ={}".format(Φ))
                f.writelines("\n对应的气相平均流量为：\nV={}m³/s".format(V))
                f.writelines("\n对应的孔流系数C0为：\n{}".format(C0))
                f.writelines("\n对应的充气系数β为：\n{}".format(β))
                f.writelines("\n对应的干板阻力hc为：\n{}m".format(hc))
                f.writelines("\n对应的板上充气液层阻力hl为：\n{}m".format(hl))
                f.writelines("\n对应的液相表面张力产生的阻力hσ为：\n{}m".format(hσ))
                f.writelines("\n对应气相通过塔板的压降hp为：\n{}m".format(hp))
                f.writelines("\n气相通过塔板压降hp转化为国际单位为：\n{}Pa".format(Δp))
                f.writelines("\n对应液体流出降液管压降hd为：\n{}m".format(hd))
                f.writelines("\n对应降液管中清液层高度Hd为：\n{}m".format(Hd))
                str_list.append(δ)
                str_list.append(Φ)
                str_list.append(V)
                str_list.append(C0)
                str_list.append(β)
                str_list.append(hc)
                str_list.append(hl)
                str_list.append(hσ)
                str_list.append(hp)
                str_list.append(Δp)
                str_list.append(hd)
                str_list.append(Hd)
            f.close()
            t=tk.Toplevel()
            t.title("压力与降液管内液体高度验算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n你所输入的钢板厚度为：\nδ={}mm\n你所输入的相对泡沫密度为：\nΦ={}\n对应的气相平均流量为：\nV={}m³/s\n对应的孔流系数C0为：\n{}\n对应的充气系数β为：\n{}\n对应的干板阻力hc为：\n{}m\n对应的板上充气液层阻力hl为：\n{}m\n对应的液相表面张力产生的阻力hσ为：\n{}m\n对应气相通过塔板的压降hp为：\n{}m\n气相通过塔板压降hp转化为国际单位为：\n{}Pa\n对应液体流出降液管压降hd为：\n{}m\n对应降液管中清液层高度Hd为：\n{}m"
                        .format(δ,Φ,V,C0,β,hc,hl,hσ,hp,Δp,hd,Hd))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
    def delete():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list)==0:
                a=""
            else:          
                a="\n\n你所输入的钢板厚度为：\nδ={}mm\n你所输入的相对泡沫密度为：\nΦ={}\n对应的气相平均流量为：\nV={}m³/s\n对应的孔流系数C0为：\n{}\n对应的充气系数β为：\n{}\n对应的干板阻力hc为：\n{}m\n对应的板上充气液层阻力hl为：\n{}m\n对应的液相表面张力产生的阻力hσ为：\n{}m\n对应气相通过塔板的压降hp为：\n{}m\n气相通过塔板压降hp转化为国际单位为：\n{}Pa\n对应液体流出降液管压降hd为：\n{}m\n对应降液管中清液层高度Hd为：\n{}m".format(str_list[0],str_list[1],str_list[2],str_list[3],str_list[4],str_list[5],str_list[6],str_list[7],str_list[8],str_list[9],str_list[10],str_list[11])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def clearE():
        printEntry.delete (0, tk.END)
    root=tk.Toplevel()
    root.title("压力与降液管内液体高度验算")#窗口标题
    screenWidth=root.winfo_screenwidth()
    screenHeight=root.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    frame=tk.LabelFrame(root,text="压力与降液管内液体高度验算输入框",background="lightgreen",labelanchor="n")
    Lwlabel=tk.Label(frame,text="请输入堰长Lw（m）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    HTlabel=tk.Label(frame,text="请输入板间距HT（m）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    d0label=tk.Label(frame,text="请输入筛孔直径d0（mm）(mm)",bg="lightgreen").grid(row=2,column=0,sticky="w")
    δlabel=tk.Label(frame,text="请输入钢板（碳钢）厚度δ（3~4mm）（mm）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Vslabel=tk.Label(frame,text="请输入精馏段气相体积流量Vs（m³/s）",bg="lightgreen").grid(row=4,column=0,sticky="w")
    Vstlabel=tk.Label(frame,text="请输入提馏段气相体积流量Vs’（m³/s）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    Llabel=tk.Label(frame,text="请输入液相平均体积流量L（m³/s）",bg="lightgreen").grid(row=6,column=0,sticky="w")
    ATlabel=tk.Label(frame,text="请输入精馏塔截面积AT（m²）",bg="lightgreen").grid(row=7,column=0,sticky="w")
    Aflabel=tk.Label(frame,text="请输入弓形降液管截面积Af（m²）",bg="lightgreen").grid(row=8,column=0,sticky="w")
    hwlabel=tk.Label(frame,text="请输入堰高hw（m）",bg="lightgreen").grid(row=9,column=0,sticky="w")
    howlabel=tk.Label(frame,text="请输入堰上清液层高度how（m）",bg="lightgreen").grid(row=10,column=0,sticky="w")
    holabel=tk.Label(frame,text="请输入降液管底隙高度ho（m）",bg="lightgreen").grid(row=11,column=0,sticky="w")
    nlabel=tk.Label(frame,text="请输入对应的筛孔数目n",bg="lightgreen").grid(row=12,column=0,sticky="w")
    Φlabel=tk.Label(frame,text="请输入相对泡沫密度Φ",bg="lightgreen").grid(row=13,column=0,sticky="w")
    zslabel=tk.Label(frame,text="注：相对泡沫密度对一般物系 Φ=0.5；不易发泡物系 Φ=0.6~0.7；容易发泡物系 Φ=0.3~0.4",bg="lightgreen",fg="blue",wraplength=660).grid(row=14,column=0,sticky="w")
    LwE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    HTE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    d0E=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    δE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    VsE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    VstE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    LE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    ATE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    AfE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    hwE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    howE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    hoE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    nE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    ΦE=tk.Entry(frame,relief="solid",cursor="hand2",bg="lightgreen")
    printEntry=tk.Entry(frame,relief="groove",cursor="hand2",bg="lightgreen",fg="red")
    LwE.get()
    HTE.get()
    d0E.get()
    δE.get()
    VsE.get()
    VstE.get()
    LE.get()
    ATE.get()
    AfE.get()
    hwE.get()
    howE.get()
    hoE.get()
    nE.get()
    ΦE.get()
    LwE.grid(row=0,column=1)
    HTE.grid(row=1,column=1)
    d0E.grid(row=2,column=1)
    δE.grid(row=3,column=1)
    VsE.grid(row=4,column=1)
    VstE.grid(row=5,column=1)
    LE.grid(row=6,column=1)
    ATE.grid(row=7,column=1)
    AfE.grid(row=8,column=1)
    hwE.grid(row=9,column=1)
    howE.grid(row=10,column=1)
    hoE.grid(row=11,column=1)
    nE.grid(row=12,column=1)
    ΦE.grid(row=13,column=1)
    printEntry.grid(row=15,column=0,ipadx=300)
    b1=tk.Button(frame,text="开始计算",relief="raised",bg="lightgreen",command=jYgLtYs).grid(row=16,columnspan=2,sticky="w")
    b2=tk.Button(frame,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=lambda:[delete(),clearE()]).grid(row=16,columnspan=2,sticky="n")
    b3=tk.Button(frame,text="退出程序",bg="lightgreen",command=root.destroy).grid(row=16,columnspan=2,sticky="e")
    frame.grid(padx=200,pady=30)
    root.config(bg="lightgreen")
    root.mainloop()
        
       
def function21():
    import tkinter as tk
    import tkinter.ttk as ttk
    import pandas as pd
    from PIL import Image,ImageTk
    str_list1=[]
    str_list2=[]
    str_list3=[]
    def jLwMjd():#精馏段和提馏段雾沫夹带核算
        tB_jl=[1.200,0.910,0.610,0.450,0.300]#塔板间距
        Δbt_list=[]
        CF=pd.read_excel("D:\数据生成及查询\泛点负荷系数查询.xlsx")
        jt=jtE1.get()
        HT=float(HTE1.get())
        ρV=float(ρVE1.get())
        ρL=float(ρLE1.get())
        Vs=float(VsE1.get())
        Ls=float(LsE1.get())
        D=float(DE1.get())
        Wd=float(WdE1.get())
        AT=float(ATE1.get())
        Af=float(AfE1.get())
        K=float(KE1.get())
        for i in tB_jl:
            cz=abs( i - HT)
            Δbt_list.append(cz)
        Δjl=min(Δbt_list)
        jl=HT+Δjl
        if jl in tB_jl:
            bt1='{}-ρV/kg·m-3'.format(str(format(jl,'.3f')))
            bt2='{}-CF'.format(str(format(jl,'.3f')))
        else:
            bt1='{}-ρV/kg·m-3'.format(str(format(HT-Δjl,'.3f')))
            bt2='{}-CF'.format(str(format(HT-Δjl,'.3f')))
        ΔρV=min(abs(CF[bt1]-ρV))
        ρV1=ρV-ΔρV
        ρV2=ρV+ΔρV
        C_F=CF[(ρV1<=CF[bt1])&(CF[bt1]<=ρV2)]
        CF=float(C_F[bt2].values)
        Z=D-2*Wd
        Ab=AT-2*Af
        F=(100*Vs*(ρV/(ρL-ρV))**(1/2)+136*Ls*Z)/(Ab*CF*K)
        if D>=0.9 and F <80:
            printEntry1.insert(0, "泛点百分率满足大塔D>0.9m时F<80%的要求！\n核算通过！")
            textp1.insert("end",printEntry1.get() )
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n这是{}的雾沫夹带计算数据".format(jt))
                f.writelines("\n对应条件下的系统因数K为：\n{}".format(K))
                f.writelines("\n对应条件下板上液流长度Z为：\n{}m".format(Z))
                f.writelines("\n对应条件下的泛点负荷系数CF为：\n{}".format(CF))
                f.writelines("\n对应公式中的面积Ab为：\n{}m²".format(Ab))
                f.writelines("\n对应条件下的泛点百分率F为：\n{}%".format(F))
            f.close()
            str_list1.append(jt)
            str_list1.append(K)
            str_list1.append(Z)
            str_list1.append(CF)
            str_list1.append(Ab)
            str_list1.append(F)
            t=tk.Toplevel()
            t.title("精馏段雾沫夹带核算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%"
                        .format(jt,K,Z,CF,Ab,F))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        elif D<=0.9 and F <70:
            printEntry1.insert(0, "泛点百分率满足小塔D<0.9m时F<70%的要求！\n核算通过！")
            textp1.insert("end",printEntry1.get() )
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n这是{}的雾沫夹带计算数据".format(jt))
                f.writelines("\n对应条件下的系统因数K为：\n{}".format(K))
                f.writelines("\n对应条件下板上液流长度Z为：\n{}m".format(Z))
                f.writelines("\n对应条件下的泛点负荷系数CF为：\n{}".format(CF))
                f.writelines("\n对应公式中的面积Ab为：\n{}m²".format(Ab))
                f.writelines("\n对应条件下的泛点百分率F为：\n{}%".format(F))
            f.close()
            str_list1.append(jt)
            str_list1.append(K)
            str_list1.append(Z)
            str_list1.append(CF)
            str_list1.append(Ab)
            str_list1.append(F)
            t=tk.Toplevel()
            t.title("精馏段雾沫夹带核算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%"
                        .format(jt,K,Z,CF,Ab,F))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        else:
            printEntry1.insert(0, "不满足相关要求，核算未通过，请重新调整参数使得核算过关！")
            textp1.insert("end",printEntry1.get() )
    def tLwMhS():
        tB_jl=[1.200,0.910,0.610,0.450,0.300]#塔板间距
        Δbt_list=[]
        CF=pd.read_excel("D:\数据生成及查询\泛点负荷系数查询.xlsx")
        jt=jtE2.get()
        HT=float(HTE2.get())
        ρV=float(ρVE2.get())
        ρL=float(ρLE2.get())
        Vs=float(VsE2.get())
        Ls=float(LsE2.get())
        D=float(DE2.get())
        Wd=float(WdE2.get())
        AT=float(ATE2.get())
        Af=float(AfE2.get())
        K=float(KE2.get())
        for i in tB_jl:
            cz=abs( i - HT)
            Δbt_list.append(cz)
        Δjl=min(Δbt_list)
        jl=HT+Δjl
        if jl in tB_jl:
            bt1='{}-ρV/kg·m-3'.format(str(format(jl,'.3f')))
            bt2='{}-CF'.format(str(format(jl,'.3f')))
        else:
            bt1='{}-ρV/kg·m-3'.format(str(format(HT-Δjl,'.3f')))
            bt2='{}-CF'.format(str(format(HT-Δjl,'.3f')))
        ΔρV=min(abs(CF[bt1]-ρV))
        ρV1=ρV-ΔρV
        ρV2=ρV+ΔρV
        C_F=CF[(ρV1<=CF[bt1])&(CF[bt1]<=ρV2)]
        CF=float(C_F[bt2].values)
        Z=D-2*Wd
        Ab=AT-2*Af
        F=(100*Vs*(ρV/(ρL-ρV))**(1/2)+136*Ls*Z)/(Ab*CF*K)
        if D>=0.9 and F <80:
            printEntry2.insert(0, "泛点百分率满足大塔D>0.9m时F<80%的要求！\n核算通过！")
            textp2.insert("end",printEntry2.get() )
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n这是{}的雾沫夹带计算数据".format(jt))
                f.writelines("\n对应条件下的系统因数K为：\n{}".format(K))
                f.writelines("\n对应条件下板上液流长度Z为：\n{}m".format(Z))
                f.writelines("\n对应条件下的泛点负荷系数CF为：\n{}".format(CF))
                f.writelines("\n对应公式中的面积Ab为：\n{}m²".format(Ab))
                f.writelines("\n对应条件下的泛点百分率F为：\n{}%".format(F))
            f.close()
            str_list2.append(jt)
            str_list2.append(K)
            str_list2.append(Z)
            str_list2.append(CF)
            str_list2.append(Ab)
            str_list2.append(F)
            t=tk.Toplevel()
            t.title("提馏段雾沫夹带核算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%"
                        .format(jt,K,Z,CF,Ab,F))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        elif D<=0.9 and F <70:
            printEntry2.insert(0, "泛点百分率满足小塔D<0.9m时F<70%的要求！\n核算通过！")
            textp2.insert("end",printEntry2.get() )
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n这是{}的雾沫夹带计算数据".format(jt))
                f.writelines("\n对应条件下的系统因数K为：\n{}".format(K))
                f.writelines("\n对应条件下板上液流长度Z为：\n{}m".format(Z))
                f.writelines("\n对应条件下的泛点负荷系数CF为：\n{}".format(CF))
                f.writelines("\n对应公式中的面积Ab为：\n{}m²".format(Ab))
                f.writelines("\n对应条件下的泛点百分率F为：\n{}%".format(F))
            f.close()
            str_list2.append(jt)
            str_list2.append(K)
            str_list2.append(Z)
            str_list2.append(CF)
            str_list2.append(Ab)
            str_list2.append(F)
            t=tk.Toplevel()
            t.title("提馏段雾沫夹带核算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%"
                        .format(jt,K,Z,CF,Ab,F))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        else:
            printEntry2.insert(0, "不满足相关要求，核算未通过，请重新调整参数使得核算过关！")
            textp2.insert("end",printEntry2.get() )
    def qTwMhS():
        tB_jl=[1.200,0.910,0.610,0.450,0.300]#塔板间距
        Δbt_list=[]
        CF=pd.read_excel("D:\数据生成及查询\泛点负荷系数查询.xlsx")
        ρV=pd.read_excel("D:\化工原理课程设计\平均密度.xls")['气相平均密度（kg/m³）'].mean()
        ρL=pd.read_excel("D:\化工原理课程设计\平均密度.xls")['液相平均密度（kg/m³）'].mean()
        qt=qtE.get()
        HT=float(HTE.get())
        V=float(VsE.get())
        L=float(LsE.get())
        D=float(DE.get())
        Wd=float(WdE.get())
        AT=float(ATE.get())
        Af=float(AfE.get())
        K=float(KE.get())
        for i in tB_jl:
            cz=abs( i - HT)
            Δbt_list.append(cz)
        Δjl=min(Δbt_list)
        jl=HT+Δjl
        if jl in tB_jl:
            bt1='{}-ρV/kg·m-3'.format(str(format(jl,'.3f')))
            bt2='{}-CF'.format(str(format(jl,'.3f')))
        else:
            bt1='{}-ρV/kg·m-3'.format(str(format(HT-Δjl,'.3f')))
            bt2='{}-CF'.format(str(format(HT-Δjl,'.3f')))
        ΔρV=min(abs(CF[bt1]-ρV))
        ρV1=ρV-ΔρV
        ρV2=ρV+ΔρV
        C_F=CF[(ρV1<=CF[bt1])&(CF[bt1]<=ρV2)]
        CF=float(C_F[bt2].values)
        Z=D-2*Wd
        Ab=AT-2*Af
        F=(100*V*(ρV/(ρL-ρV))**(1/2)+136*L*Z)/(Ab*CF*K)
        if D>=0.9 and F <80:
            printEntry3.insert(0, "泛点百分率满足大塔D>0.9m时F<80%的要求！\n核算通过！")
            textp3.insert("end",printEntry3.get() )
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n这是{}的雾沫夹带计算数据".format(qt))
                f.writelines("\n对应条件下的系统因数K为：\n{}".format(K))
                f.writelines("\n对应条件下板上液流长度Z为：\n{}m".format(Z))
                f.writelines("\n对应条件下的泛点负荷系数CF为：\n{}".format(CF))
                f.writelines("\n对应公式中的面积Ab为：\n{}m²".format(Ab))
                f.writelines("\n对应条件下的泛点百分率F为：\n{}%".format(F))
            f.close()
            str_list3.append(qt)
            str_list3.append(K)
            str_list3.append(Z)
            str_list3.append(CF)
            str_list3.append(Ab)
            str_list3.append(F)
            t=tk.Toplevel()
            t.title("全塔雾沫夹带核算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%"
                        .format(qt,K,Z,CF,Ab,F))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        elif D<=0.9 and F <70:
            printEntry3.insert(0, "泛点百分率满足小塔D<0.9m时F<70%的要求！\n核算通过！")
            textp3.insert("end",printEntry3.get() )
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as f:
                f.writelines("\n")
                f.writelines("\n这是{}的雾沫夹带计算数据".format(qt))
                f.writelines("\n对应条件下的系统因数K为：\n{}".format(K))
                f.writelines("\n对应条件下板上液流长度Z为：\n{}m".format(Z))
                f.writelines("\n对应条件下的泛点负荷系数CF为：\n{}".format(CF))
                f.writelines("\n对应公式中的面积Ab为：\n{}m²".format(Ab))
                f.writelines("\n对应条件下的泛点百分率F为：\n{}%".format(F))
            f.close()
            str_list3.append(qt)
            str_list3.append(K)
            str_list3.append(Z)
            str_list3.append(CF)
            str_list3.append(Ab)
            str_list3.append(F)
            t=tk.Toplevel()
            t.title("全塔雾沫夹带核算结果")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%"
                        .format(qt,K,Z,CF,Ab,F))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        else:
            printEntry3.insert(0, "不满足相关要求，核算未通过，请重新调整参数使得核算过关！")
            textp3.insert("end",printEntry3.get() )
    def delete1():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list1)==0:
                a=""
            else:          
                a="\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%".format(str_list1[0],str_list1[1],str_list1[2],str_list1[3],str_list1[4],str_list1[5])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def delete2():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list2)==0:
                a=""
            else:          
                a="\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%".format(str_list2[0],str_list2[1],str_list2[2],str_list2[3],str_list2[4],str_list2[5])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def delete3():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list3)==0:
                a=""
            else:          
                a="\n\n这是{}的雾沫夹带计算数据\n对应条件下的系统因数K为：\n{}\n对应条件下板上液流长度Z为：\n{}m\n对应条件下的泛点负荷系数CF为：\n{}\n对应公式中的面积Ab为：\n{}m²\n对应条件下的泛点百分率F为：\n{}%".format(str_list3[0],str_list3[1],str_list3[2],str_list3[3],str_list3[4],str_list3[5])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def clearE1():
        printEntry1.delete (0, tk.END)
        textp1.delete("1.0","end")
    def clearE2():
        printEntry2.delete (0, tk.END)
        textp2.delete("1.0","end")
    def clearE3():
        printEntry3.delete (0, tk.END)
        textp3.delete("1.0","end")
    root7=tk.Toplevel()
    root7.title("雾沫夹带核算")
    screenWidth=root7.winfo_screenwidth()
    screenHeight=root7.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root7.geometry("%dx%d+%d+%d"%(w,h,x,y))
    nootebook=ttk.Notebook(root7)
    frame1=tk.Frame(bg="lightgreen",relief="raised",master=nootebook)
    text2=tk.Text(frame1,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=20,width=30)
    jt1label=tk.Label(text2,text="你计算的是",bg="lightgreen").grid(row=0,column=0,sticky="w")
    HT1label=tk.Label(text2,text="请输入塔板间距HT（m）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    ρV1label=tk.Label(text2,text="请输入气相密度（kg/m³）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    ρL1label=tk.Label(text2,text="请输入液相密度（kg/m³）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Vs1label=tk.Label(text2,text="请输入气相体积流量（m³/s）",bg="lightgreen").grid(row=4,column=0,sticky="w")
    Ls1label=tk.Label(text2,text="请输入液相体积流量（m³/s）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    D1label=tk.Label(text2,text="请输入塔径D（m）",bg="lightgreen").grid(row=6,column=0,sticky="w")
    Wd1label=tk.Label(text2,text="请输入弓形降液管宽度Wd（m）",bg="lightgreen").grid(row=7,column=0,sticky="w")
    AT1label=tk.Label(text2,text="请输入精馏塔截面积AT（m²）",bg="lightgreen").grid(row=8,column=0,sticky="w")
    Af1label=tk.Label(text2,text="请输入弓形降液管截面积Af（m²）",bg="lightgreen").grid(row=9,column=0,sticky="w")
    K1label=tk.Label(text2,text="请输入系统因数K",bg="lightgreen").grid(row=10,column=0,sticky="w")
    pd1label=tk.Label(text2,text="核算结果(下框为右框放大)",bg="lightgreen").grid(row=11,column=0,sticky="w")
    jtE1=tk.Entry(text2,relief="flat",cursor="hand2",bg="lightgreen")
    jtE1.insert(0, "精馏段")
    HTE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    ρVE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    ρLE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    VsE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    LsE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    DE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    WdE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    ATE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    AfE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    KE1=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    printEntry1=tk.Entry(text2,relief="groove",cursor="hand2",bg="lightgreen")
    jtE1.get()
    jtE1.config(state="readonly",readonlybackground="lightgreen")
    HTE1.get()
    ρVE1.get()
    ρLE1.get()
    VsE1.get()
    LsE1.get()
    DE1.get()
    WdE1.get()
    ATE1.get()
    AfE1.get()
    KE1.get()
    jtE1.grid(row=0,column=1)
    HTE1.grid(row=1,column=1)
    ρVE1.grid(row=2,column=1)
    ρLE1.grid(row=3,column=1)
    VsE1.grid(row=4,column=1)
    LsE1.grid(row=5,column=1)
    DE1.grid(row=6,column=1)
    WdE1.grid(row=7,column=1)
    ATE1.grid(row=8,column=1)
    AfE1.grid(row=9,column=1)
    KE1.grid(row=10,column=1)
    textp1=tk.Text(text2,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=5,width=30)
    textp1.config(bg="lightgreen")
    textp1.grid(row=12,column=0,sticky="w")
    printEntry1.grid(row=11,column=1)
    text2.config(state="disabled",bg="lightgreen")
    text2.grid(ipady=50)
    b1=tk.Button(text2,text="开始计算",relief="raised",bg="lightgreen",command=jLwMjd).grid(row=13,column=0,sticky="w")
    b2=tk.Button(text2,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=lambda:[delete1(),clearE1()]).grid(row=13,sticky="e")
    frame2=tk.Frame(bg="lightgreen",relief="raised",master=nootebook)
    text3=tk.Text(frame2,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=20,width=30)
    jt2label=tk.Label(text3,text="你计算的是",bg="lightgreen").grid(row=0,column=0,sticky="w")
    HT2label=tk.Label(text3,text="请输入塔板间距HT（m）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    ρV2label=tk.Label(text3,text="请输入气相密度（kg/m³）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    ρL2label=tk.Label(text3,text="请输入液相密度（kg/m³）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Vs2label=tk.Label(text3,text="请输入气相体积流量（m³/s）",bg="lightgreen").grid(row=4,column=0,sticky="w")
    Ls2label=tk.Label(text3,text="请输入液相体积流量（m³/s）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    D2label=tk.Label(text3,text="请输入塔径D（m）",bg="lightgreen").grid(row=6,column=0,sticky="w")
    Wd2label=tk.Label(text3,text="请输入弓形降液管宽度Wd（m）",bg="lightgreen").grid(row=7,column=0,sticky="w")
    AT2label=tk.Label(text3,text="请输入精馏塔截面积AT（m²）",bg="lightgreen").grid(row=8,column=0,sticky="w")
    Af2label=tk.Label(text3,text="请输入弓形降液管截面积Af（m²）",bg="lightgreen").grid(row=9,column=0,sticky="w")
    K2label=tk.Label(text3,text="请输入系统因数K",bg="lightgreen").grid(row=10,column=0,sticky="w")
    pd2label=tk.Label(text3,text="核算结果(下框为右框放大)",bg="lightgreen").grid(row=11,column=0,sticky="w")
    jtE2=tk.Entry(text3,relief="flat",cursor="hand2",bg="lightgreen")
    jtE2.insert(0, "提馏段")
    HTE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    ρVE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    ρLE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    VsE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    LsE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    DE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    WdE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    ATE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    AfE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    KE2=tk.Entry(text3,relief="solid",cursor="hand2",bg="lightgreen")
    printEntry2=tk.Entry(text3,relief="groove",cursor="hand2",bg="lightgreen")
    jtE2.get()
    jtE2.config(state="readonly",readonlybackground="lightgreen")
    HTE2.get()
    ρVE2.get()
    ρLE2.get()
    VsE2.get()
    LsE2.get()
    DE2.get()
    WdE2.get()
    ATE2.get()
    AfE2.get()
    KE2.get()
    jtE2.grid(row=0,column=1)
    HTE2.grid(row=1,column=1)
    ρVE2.grid(row=2,column=1)
    ρLE2.grid(row=3,column=1)
    VsE2.grid(row=4,column=1)
    LsE2.grid(row=5,column=1)
    DE2.grid(row=6,column=1)
    WdE2.grid(row=7,column=1)
    ATE2.grid(row=8,column=1)
    AfE2.grid(row=9,column=1)
    KE2.grid(row=10,column=1)
    textp2=tk.Text(text3,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=5,width=30)
    textp2.config(bg="lightgreen")
    textp2.grid(row=12,column=0,sticky="w")
    printEntry2.grid(row=11,column=1)
    text3.config(state="disabled",bg="lightgreen")
    text3.grid(ipady=50)
    b3=tk.Button(text3,text="开始计算",relief="raised",bg="lightgreen",command=tLwMhS).grid(row=13,column=0,sticky="w")
    b4=tk.Button(text3,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=lambda:[delete2(),clearE2()]).grid(row=13,sticky="e")
    text3.config(state="disabled",bg="lightgreen")
    text3.grid()
    frame3=tk.Frame(bg="lightgreen",relief="raised",master=nootebook)
    text4=tk.Text(frame3,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=50,width=30)
    qtlabel=tk.Label(text4,text="你计算的是",bg="lightgreen").grid(row=0,column=0,sticky="w")
    HTlabel=tk.Label(text4,text="请输入塔板间距HT（m）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    Vslabel=tk.Label(text4,text="请输入气相平均体积流量V（m³/s）",bg="lightgreen").grid(row=2,column=0,sticky="w")
    Lslabel=tk.Label(text4,text="请输入液相平均体积流量（m³/s）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Dlabel=tk.Label(text4,text="请输入塔径D（m）",bg="lightgreen").grid(row=4,column=0,sticky="w")
    Wdlabel=tk.Label(text4,text="请输入弓形降液管宽度Wd（m）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    ATlabel=tk.Label(text4,text="请输入精馏塔截面积AT（m²）",bg="lightgreen").grid(row=6,column=0,sticky="w")
    Aflabel=tk.Label(text4,text="请输入弓形降液管截面积Af（m²）",bg="lightgreen").grid(row=7,column=0,sticky="w")
    Klabel=tk.Label(text4,text="请输入系统因数K",bg="lightgreen").grid(row=8,column=0,sticky="w")
    pdlabel=tk.Label(text4,text="核算结果(下框为右框放大)",bg="lightgreen").grid(row=9,column=0,sticky="w")
    qtE=tk.Entry(text4,relief="flat",cursor="hand2",bg="lightgreen")
    qtE.insert(0, "全塔")
    HTE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    ρVE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    ρLE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    VsE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    LsE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    DE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    WdE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    ATE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    AfE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    KE=tk.Entry(text4,relief="solid",cursor="hand2",bg="lightgreen")
    printEntry3=tk.Entry(text4,relief="groove",cursor="hand2",bg="lightgreen")
    qtE.get()
    qtE.config(state="readonly",readonlybackground="lightgreen")
    HTE.get()
    VsE.get()
    LsE.get()
    DE.get()
    WdE.get()
    ATE.get()
    AfE.get()
    KE.get()
    qtE.grid(row=0,column=1)
    HTE.grid(row=1,column=1)
    VsE.grid(row=2,column=1)
    LsE.grid(row=3,column=1)
    DE.grid(row=4,column=1)
    WdE.grid(row=5,column=1)
    ATE.grid(row=6,column=1)
    AfE.grid(row=7,column=1)
    KE.grid(row=8,column=1)
    textp3=tk.Text(text4,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=5,width=30)
    textp3.config(bg="lightgreen")
    textp3.grid(row=10,column=0,sticky="e")
    printEntry3.grid(row=9,column=1)
    text4.config(state="disabled",bg="lightgreen")
    text4.grid()
    b5=tk.Button(text4,text="开始计算",relief="raised",bg="lightgreen",command=qTwMhS).grid(row=11,column=0,sticky="w")
    b6=tk.Button(text4,text="删除已经写好的文件",relief="raised",bg="lightgreen",command=lambda:[delete3(),clearE3()]).grid(row=11,column=1,sticky="e")
    text4.config(state="disabled",bg="lightgreen")
    text4.grid(ipady=50)
    frame4=tk.Frame(bg="lightgreen",relief="raised",master=nootebook)
    text1=tk.Text(frame4,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=20,width=37)
    img=Image.open("D:\\数据生成及查询\\系统因数.jpg")
    resized_img=img.resize((500,150))
    figure=ImageTk.PhotoImage(resized_img)
    text1.image_create("end", image=figure)
    text1.config(state="disabled",bg="lightgreen")
    text1.grid(ipadx=103)
    nootebook.add(frame1,text="精馏段雾沫夹带核算")
    nootebook.add(frame2,text="提馏段雾沫夹带核算")
    nootebook.add(frame3,text="全塔雾沫夹带核算")
    nootebook.add(frame4,text="系统因数查询表")
    nootebook.grid(padx=357,pady=30)
    b7=tk.Button(root7,text="退出程序",bg="lightgreen",command=root7.destroy).grid(sticky="n")
    root7.config(bg="lightgreen")
    root7.mainloop()
         
def function22():      
    import matplotlib.pyplot as plt
    import matplotlib
    import numpy as np
    import sympy
    import os
    import tkinter as tk 
    import tkinter.ttk as ttk
    from PIL import Image,ImageTk
    str_list1=[]
    str_list2=[]
    str_list3=[]
    def getxy():
        Af=float(AfE.get())
        ρV=float(ρVE.get())
        ρL=float(ρLE.get())
        Φ=float(ΦE.get())
        HT=float(HTE.get())
        hw=float(hwE.get())
        d0=float(d0E.get())
        C0=float(C0E.get())
        n=float(nE.get())
        β=float(βE.get())
        τ1=float(τ1E.get())
        d=5.34*(ρV/ρL)*(1/(2*9.8))*(4/(3.1415926535*C0*n*(d0)**(2)))**(2)
        f=(1+β)*hw
        h=Φ*(HT+hw)
        Lsmax=Af*HT/τ1
        Vs0=((h-f)/d)**(1/2)
        printEntry1.insert(0, "对应的液相负荷上限Lsmax为：\n{}m³/s\n在Ls=0时，液泛线中的Vs为：\n{}m³/s".format(Lsmax, Vs0))
        textp1.insert("end",printEntry1.get() )
    def fHxNt():#负荷性能图
        Ls=sympy.symbols('Ls')
        Vs=sympy.symbols('Vs')
        matplotlib.rc("font", family='FangSong')#设置中文字体为仿宋
        matplotlib.rcParams['axes.unicode_minus']=False#设置负号显示正常
        plt.rcParams['xtick.direction']='in'
        plt.rcParams['ytick.direction']='in'
        jtp=jtpE.get()
        F=float(FE.get())
        K=float(KE.get())
        CF=float(CFE.get())
        Ab=float(AbE.get())
        Af=float(AfE.get())
        Z=float(ZE.get())
        ρV=float(ρVE.get())
        ρL=float(ρLE.get())
        Φ=float(ΦE.get())
        HT=float(HTE.get())
        hw=float(hwE.get())
        d0=float(d0E.get())
        C0=float(C0E.get())
        n=float(nE.get())
        Lw=float(LwE.get())
        ho=float(hoE.get())
        β=float(βE.get())
        E=float(EE.get())
        τ1=float(τ1E.get())
        how=float(howE.get())
        V=float(VE.get())
        L=float(LE.get())
        a=F*K*CF*Ab
        b=1.36*Z
        c=(ρV/(ρL-ρV))**(1/2)
        d=5.34*(ρV/ρL)*(1/(2*9.8))*(4/(3.1415926535*C0*n*(d0)**(2)))**(2)
        e=0.153/(Lw*ho)**(2)
        f=(1+β)*hw
        g=(1+β)*(2.84/1000)*E*(3600/Lw)**(2/3)
        h=Φ*(HT+hw)
        Lsmax=Af*HT/τ1
        Lsmin=(Lw/3600)*(how*1000/(2.84*E))**(3/2)
        Vsmin=(3.1415926535/4)*(d0)**(2)*(n)*(5/(ρV)**(1/2))
        Vs0=((h-f)/d)**(1/2)
        yj_list=[]
        xj1=sympy.solve((V/L)*Ls-((a/c)-(b/c)*Ls),Ls)
        print(xj1)
        xj2=sympy.solve((V/L)*Ls-((h-f)/d-(e/d)*Ls**(2)-(g/d)*Ls**(2/3))**(1/2),Ls)
        xj_list=xj1+xj2
        xj_list.append(Lsmax)
        xj_list.append(Lsmin)
        xj_list.append(Vsmin/(V/L))
        print(xj2)
        for i in range(len(xj1)):
            yj1=(V/L)*xj1[i]
            yj_list.append(yj1)
        for j in range(len(xj2)):
            yj2=(V/L)*xj2[j]
            yj_list.append(yj2)
        yj_list.append((V/L)*Lsmax) 
        yj_list.append((V/L)*Lsmin)  
        yj_list.append(Vsmin)
        xmax=float(xmaxE.get())
        ymax=float(ymaxE.get())
        Ls=np.linspace(0, xmax,2000)
        Vs1=(a/c)-(b/c)*Ls
        Vs2=(((h-f)/d)-(g/d)*Ls**(2/3)-(e/d)*Ls**(2))**(1/2)
        Vs=(V/L)*Ls
        plt.plot(Ls,Vs1,'red',Ls,Vs2,'blue',Ls,Vs,'purple')
        plt.title("气液负荷性能图")
        plt.xlabel("$L_{s}/(m^{3}/s)$")
        plt.ylabel("$V_{s}/(m^{3}/s)$")
        plt.xlim(0,xmax)
        plt.ylim(0,ymax)
        plt.vlines(Lsmin, 0, ymax, 'yellow')
        plt.vlines(Lsmax, 0, ymax, 'green')
        plt.hlines(Vsmin, 0,xmax, 'pink')
        for k in range(len(xj_list)):
            if Lsmin<=xj_list[k]<=Lsmax and Vsmin<=yj_list[k]<=ymax:        
               plt.text(xj_list[k], yj_list[k], (round(xj_list[k],4), round(yj_list[k],4)),color='black')
        plt.legend(labels=["雾沫夹带线","液泛线","操作线","液相下限","液相上限","漏液线"],loc=2,bbox_to_anchor=(1,1),borderaxespad=0)
        figure_save_path="D:\化工原理课程设计"
        if jtp=="精馏":     
            if not os.path.exists(figure_save_path):
                os.makedirs(figure_save_path)
            plt.savefig(os.path.join(figure_save_path,'精馏段塔板负荷性能图.jpg'),bbox_inches="tight")
        if jtp=="提馏":
            if not os.path.exists(figure_save_path):
                os.makedirs(figure_save_path)
            plt.savefig(os.path.join(figure_save_path,'提馏段塔板负荷性能图.jpg'),bbox_inches="tight")
        if jtp=="全塔":
            if not os.path.exists(figure_save_path):
                os.makedirs(figure_save_path)
            plt.savefig(os.path.join(figure_save_path,'全塔塔板负荷性能图.jpg'),bbox_inches="tight")
        plt.show()
        if jtp=="精馏":     
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as file:
                file.writelines("\n")
                file.writelines("\n这是{}的负荷性能图数据".format(jtp))
                file.writelines("\n你选择的停留时间最小值为：\nτ1={}s".format(τ1))
                file.writelines("\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}".format(a,b,c))
                file.writelines("\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}".format(d,e,f,g,h))
                file.writelines("\n对应的雾沫夹带线为：\n Vs={} - {}Ls".format(a/c,b/c))
                file.writelines("\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔".format(h,d,e,f,g))
                file.writelines("\n对应的液相负荷上限Lsmax为：\n{}m³/s".format(Lsmax))
                file.writelines("\n对应的液相负荷下限Lsmin为：\n{}m³/s".format(Lsmin))
                file.writelines("\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s".format(Vsmin))
                str_list1.append(jtp)
                str_list1.append(τ1)
                str_list1.append(a)
                str_list1.append(b)
                str_list1.append(c)
                str_list1.append(d)
                str_list1.append(e)
                str_list1.append(f)
                str_list1.append(g)
                str_list1.append(h)
                str_list1.append(a/c)
                str_list1.append(b/c)
                str_list1.append(h)
                str_list1.append(d)
                str_list1.append(e)
                str_list1.append(f)
                str_list1.append(g)
                str_list1.append(Lsmax)
                str_list1.append(Lsmin)
                str_list1.append(Vsmin)
            file.close()
            t=tk.Toplevel()
            t.title("精馏段负荷性能图数据")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的负荷性能图数据\n你选择的停留时间最小值为：\nτ1={}s\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}\n对应的雾沫夹带线为：\n Vs={} - {}Ls\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔\n对应的液相负荷上限Lsmax为：\n{}m³/s\n对应的液相负荷下限Lsmin为：\n{}m³/s\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s"
                        .format(jtp,τ1,a,b,c,d,e,f,g,h,a/c,b/c,h,d,e,f,g,Lsmax,Lsmin,Vsmin))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        if jtp=="提馏":
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as file:
                file.writelines("\n")
                file.writelines("\n这是{}的负荷性能图数据".format(jtp))
                file.writelines("\n你选择的停留时间最小值为：\nτ1={}s".format(τ1))
                file.writelines("\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}".format(a,b,c))
                file.writelines("\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}".format(d,e,f,g,h))
                file.writelines("\n对应的雾沫夹带线为：\n Vs={} - {}Ls".format(a/c,b/c))
                file.writelines("\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔".format(h,d,e,f,g))
                file.writelines("\n对应的液相负荷上限Lsmax为：\n{}m³/s".format(Lsmax))
                file.writelines("\n对应的液相负荷下限Lsmin为：\n{}m³/s".format(Lsmin))
                file.writelines("\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s".format(Vsmin))
                str_list2.append(jtp)
                str_list2.append(τ1)
                str_list2.append(a)
                str_list2.append(b)
                str_list2.append(c)
                str_list2.append(d)
                str_list2.append(e)
                str_list2.append(f)
                str_list2.append(g)
                str_list2.append(h)
                str_list2.append(a/c)
                str_list2.append(b/c)
                str_list2.append(h)
                str_list2.append(d)
                str_list2.append(e)
                str_list2.append(f)
                str_list2.append(g)
                str_list2.append(Lsmax)
                str_list2.append(Lsmin)
                str_list2.append(Vsmin)
            file.close()
            t=tk.Toplevel()
            t.title("提馏段负荷性能图数据")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的负荷性能图数据\n你选择的停留时间最小值为：\nτ1={}s\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}\n对应的雾沫夹带线为：\n Vs={} - {}Ls\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔\n对应的液相负荷上限Lsmax为：\n{}m³/s\n对应的液相负荷下限Lsmin为：\n{}m³/s\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s"
                        .format(jtp,τ1,a,b,c,d,e,f,g,h,a/c,b/c,h,d,e,f,g,Lsmax,Lsmin,Vsmin))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
        if jtp=="全塔":
            with open("D:\化工原理课程设计\输出数据汇总.txt",'a',encoding='utf-8') as file:
                file.writelines("\n")
                file.writelines("\n这是{}的负荷性能图数据".format(jtp))
                file.writelines("\n你选择的停留时间最小值为：\nτ1={}s".format(τ1))
                file.writelines("\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}".format(a,b,c))
                file.writelines("\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}".format(d,e,f,g,h))
                file.writelines("\n对应的雾沫夹带线为：\n Vs={} - {}Ls".format(a/c,b/c))
                file.writelines("\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔".format(h,d,e,f,g))
                file.writelines("\n对应的液相负荷上限Lsmax为：\n{}m³/s".format(Lsmax))
                file.writelines("\n对应的液相负荷下限Lsmin为：\n{}m³/s".format(Lsmin))
                file.writelines("\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s".format(Vsmin))
                str_list3.append(jtp)
                str_list3.append(τ1)
                str_list3.append(a)
                str_list3.append(b)
                str_list3.append(c)
                str_list3.append(d)
                str_list3.append(e)
                str_list3.append(f)
                str_list3.append(g)
                str_list3.append(h)
                str_list3.append(a/c)
                str_list3.append(b/c)
                str_list3.append(h)
                str_list3.append(d)
                str_list3.append(e)
                str_list3.append(f)
                str_list3.append(g)
                str_list3.append(Lsmax)
                str_list3.append(Lsmin)
                str_list3.append(Vsmin)
            file.close()
            t=tk.Toplevel()
            t.title("全塔负荷性能图数据")
            text=tk.Text(t,height=15,width=40)
            text.insert("end","\n\n这是{}的负荷性能图数据\n你选择的停留时间最小值为：\nτ1={}s\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}\n对应的雾沫夹带线为：\n Vs={} - {}Ls\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔\n对应的液相负荷上限Lsmax为：\n{}m³/s\n对应的液相负荷下限Lsmin为：\n{}m³/s\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s"
                        .format(jtp,τ1,a,b,c,d,e,f,g,h,a/c,b/c,h,d,e,f,g,Lsmax,Lsmin,Vsmin))
            text.config(state="disabled",font="SongTi",bg="lightgreen")
            text.pack(side="left",fill="both",expand=True)
    def delete1():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list1)==0:
                a=""
            else:          
                a="\n\n这是{}的负荷性能图数据\n你选择的停留时间最小值为：\nτ1={}s\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}\n对应的雾沫夹带线为：\n Vs={} - {}Ls\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔\n对应的液相负荷上限Lsmax为：\n{}m³/s\n对应的液相负荷下限Lsmin为：\n{}m³/s\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s".format(str_list1[0],str_list1[1],str_list1[2],str_list1[3],str_list1[4],str_list1[5],str_list1[6],str_list1[7],str_list1[8],str_list1[9],str_list1[10],str_list1[11],str_list1[12],str_list1[13],str_list1[14],str_list1[15],str_list1[16],str_list1[17],str_list1[18],str_list1[19])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def delete2():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list2)==0:
                a=""
            else:          
                a="\n\n这是{}的负荷性能图数据\n你选择的停留时间最小值为：\nτ1={}s\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}\n对应的雾沫夹带线为：\n Vs={} - {}Ls\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔\n对应的液相负荷上限Lsmax为：\n{}m³/s\n对应的液相负荷下限Lsmin为：\n{}m³/s\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s".format(str_list2[0],str_list2[1],str_list2[2],str_list2[3],str_list2[4],str_list2[5],str_list2[6],str_list2[7],str_list2[8],str_list2[9],str_list2[10],str_list2[11],str_list2[12],str_list2[13],str_list2[14],str_list2[15],str_list2[16],str_list2[17],str_list2[18],str_list2[19])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def delete3():#对写好的文件进行删除操作
        with open("D:\化工原理课程设计\输出数据汇总.txt","r",encoding="utf-8") as f:
            if len(str_list3)==0:
                a=""
            else:          
                a="\n\n这是{}的负荷性能图数据\n你选择的停留时间最小值为：\nτ1={}s\n对应的雾沫夹带线系数为：\n a={}  b={}  c={}\n对应的液泛线系数为：\n d={}  e={}  f={} g={} h={}\n对应的雾沫夹带线为：\n Vs={} - {}Ls\n对应的液泛线为：\n {}= {}Vs² + {}Ls² + {} + {}Ls⅔\n对应的液相负荷上限Lsmax为：\n{}m³/s\n对应的液相负荷下限Lsmin为：\n{}m³/s\n对应的漏液限（气相下限）Vsmin为：\n{}m³/s".format(str_list3[0],str_list3[1],str_list3[2],str_list3[3],str_list3[4],str_list3[5],str_list3[6],str_list3[7],str_list3[8],str_list3[9],str_list3[10],str_list3[11],str_list3[12],str_list3[13],str_list3[14],str_list3[15],str_list3[16],str_list3[17],str_list3[18],str_list3[19])
            content=f.read()
            content=content.replace(a, "")
        with open("D:\化工原理课程设计\输出数据汇总.txt","w",encoding="utf-8") as f:
            f.write(content)
    def clearE1():
        printEntry1.delete (0, tk.END)
        textp1.delete("1.0","end")
    def showfigure1():
        if len(str_list1)!=0 : 
            if str_list1[0]=="精馏": 
                t1=tk.Toplevel()
                t1.title("精馏段负荷性能图显示")
                img=Image.open("D:\\化工原理课程设计\\精馏段塔板负荷性能图.jpg")
                resized_img=img.resize((900,600))
                figure=ImageTk.PhotoImage(resized_img)
                text=tk.Text(t1,height=400,width=500)
                text.image_create("end", image=figure)
                text.config(state="disabled",bg="white")
                text.grid(ipadx=x,ipady=y)
                t1.mainloop()
        else:
            t4=tk.Toplevel()
            t4.title("没有相关图片")
            img=Image.open("D:\\数据生成及查询\\没有相关图片.jpg")
            resized_img=img.resize((900,600))
            figure=ImageTk.PhotoImage(resized_img)
            text=tk.Text(t4,height=100,width=100)
            text.image_create("end", image=figure)
            text.config(state="disabled",bg="white")
            text.grid(ipadx=x,ipady=y)
            t4.mainloop()
            img=Image.open("D:\\数据生成及查询\\没有相关图片.jpg")
    def showfigure2():
        if len(str_list2)!=0 : 
            if str_list2[0]=="提馏":
                t2=tk.Toplevel()
                t2.title("提馏段负荷性能图显示")
                img=Image.open("D:\\化工原理课程设计\\提馏段塔板负荷性能图.jpg")
                resized_img=img.resize((900,600))
                figure=ImageTk.PhotoImage(resized_img)
                text=tk.Text(t2,height=100,width=100)
                text.image_create("end", image=figure)
                text.config(state="disabled",bg="white")
                text.grid(ipadx=x,ipady=y)
                t2.mainloop()
        else:
            t4=tk.Toplevel()
            t4.title("没有相关图片")
            img=Image.open("D:\\数据生成及查询\\没有相关图片.jpg")
            resized_img=img.resize((900,600))
            figure=ImageTk.PhotoImage(resized_img)
            text=tk.Text(t4,height=100,width=100)
            text.image_create("end", image=figure)
            text.config(state="disabled",bg="white")
            text.grid(ipadx=x,ipady=y)
            t4.mainloop()
            img=Image.open("D:\\数据生成及查询\\没有相关图片.jpg")
    def showfigure3():
        if len(str_list3)!=0 : 
            if str_list3[0]=="全塔":
                t3=tk.Toplevel()
                t3.title("全塔负荷性能图显示")
                img=Image.open("D:\\化工原理课程设计\\全塔塔板负荷性能图.jpg")
                resized_img=img.resize((900,600))
                figure=ImageTk.PhotoImage(resized_img)
                text=tk.Text(t3,height=100,width=100)
                text.image_create("end", image=figure)
                text.config(state="disabled",bg="white")
                text.grid(ipadx=x,ipady=y)
                t3.mainloop()
        else:
            t4=tk.Toplevel()
            t4.title("没有相关图片")
            img=Image.open("D:\\数据生成及查询\\没有相关图片.jpg")
            resized_img=img.resize((900,600))
            figure=ImageTk.PhotoImage(resized_img)
            text=tk.Text(t4,height=100,width=100)
            text.image_create("end", image=figure)
            text.config(state="disabled",bg="white")
            text.grid(ipadx=x,ipady=y)
            t4.mainloop()
            img=Image.open("D:\\数据生成及查询\\没有相关图片.jpg")

    root8=tk.Toplevel()
    root8.title("负荷性能图")
    screenWidth=root8.winfo_screenwidth()
    screenHeight=root8.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root8.geometry("%dx%d+%d+%d"%(w,h,x,y))
    nootebook=ttk.Notebook(root8)
    frame1=tk.Frame(bg="lightgreen",relief="raised",master=nootebook)
    text1=tk.Text(frame1,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=20,width=37)
    img=Image.open("D:\\数据生成及查询\\雾沫夹带及液泛线方程.jpg")
    resized_img=img.resize((600,400))
    figure=ImageTk.PhotoImage(resized_img)
    text1.image_create("end", image=figure)
    text1.insert("end", "注：所画图中X轴的上限值，可根据Lsmax来选定，稍大为宜;y轴的上限值，可根据液泛线在Ls=0时的值来选定。")
    text1.config(state="disabled",bg="lightgreen")
    text1.grid(ipadx=190,ipady=100)
    frame2=tk.Frame(bg="lightgreen",relief="raised",master=nootebook)
    text2=tk.Text(frame2,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=20,width=30)
    Flabel=tk.Label(text2,text="请输入泛点百分率F（小数）",bg="lightgreen").grid(row=0,column=0,sticky="w")
    Klabel=tk.Label(text2,text="请输入系统因数K",bg="lightgreen").grid(row=1,column=0,sticky="w")
    CFlabel=tk.Label(text2,text="请输入泛点负荷系数CF",bg="lightgreen").grid(row=2,column=0,sticky="w")
    Ablabel=tk.Label(text2,text="请输入对应公式中的面积Ab（m²）",bg="lightgreen").grid(row=3,column=0,sticky="w")
    Aflabel=tk.Label(text2,text="请输入弓形降液管截面积Af（m²）",bg="lightgreen").grid(row=4,column=0,sticky="w")
    Zlabel=tk.Label(text2,text="请输入板上液流长度Z（m）",bg="lightgreen").grid(row=5,column=0,sticky="w")
    ρVlabel=tk.Label(text2,text="请输入气相密度ρV（kg/m³）",bg="lightgreen").grid(row=6,column=0,sticky="w")
    ρLlabel=tk.Label(text2,text="请输入液相密度ρL（kg/m³）",bg="lightgreen").grid(row=7,column=0,sticky="w")
    Φlabel=tk.Label(text2,text="请输入相对泡沫密度Φ",bg="lightgreen").grid(row=8,column=0,sticky="w")
    HTlabel=tk.Label(text2,text="请输入塔板间距HT（m）",bg="lightgreen").grid(row=9,column=0,sticky="w")
    hwlabel=tk.Label(text2,text="请输入堰高hw（m）",bg="lightgreen").grid(row=10,column=0,sticky="w")
    d0label=tk.Label(text2,text="请输入筛孔直径d0（m）",bg="lightgreen").grid(row=11,column=0,sticky="w")
    C0label=tk.Label(text2,text="请输入对应的孔流系数C0",bg="lightgreen").grid(row=12,column=0,sticky="w")
    nlabel=tk.Label(text2,text="请输入对应的筛孔数目n",bg="lightgreen").grid(row=0,column=2,sticky="w")
    Lwlabel=tk.Label(text2,text="请输入堰长Lw（m）",bg="lightgreen").grid(row=1,column=2,sticky="w")
    holabel=tk.Label(text2,text="请输入降液管底隙高度ho（m）",bg="lightgreen").grid(row=2,column=2,sticky="w")
    βlabel=tk.Label(text2,text="请输入对应的充气系数β",bg="lightgreen").grid(row=3,column=2,sticky="w")
    Elabel=tk.Label(text2,text="请输入对应的液流收缩系数E",bg="lightgreen").grid(row=4,column=2,sticky="w")
    τ1label=tk.Label(text2,text="请输入停留时间最小值τ1（取3~5s）",bg="lightgreen").grid(row=5,column=2,sticky="w")
    howlabel=tk.Label(text2,text="请输入堰上清液层高度how（m）",bg="lightgreen").grid(row=6,column=2,sticky="w")
    Vlabel=tk.Label(text2,text="请输入气相体积流量Vs（m³/s）",bg="lightgreen").grid(row=7,column=2,sticky="w")
    Llabel=tk.Label(text2,text="请输入液相体积流量Ls（m³/s）",bg="lightgreen").grid(row=8,column=2,sticky="w")
    xmaxlabel=tk.Label(text2,text="请输入所画图中X轴的上限值",bg="lightgreen").grid(row=9,column=2,sticky="w")
    ymaxlabel=tk.Label(text2,text="请输入所画图中y轴的上限值",bg="lightgreen").grid(row=10,column=2,sticky="w")
    jtplabel=tk.Label(text2,text="你所绘制的是（精馏/提馏/全塔）",bg="lightgreen").grid(row=11,column=2,sticky="w")
    printlabel=tk.Label(text2,text="x轴和y轴上限值参考数据",bg="lightgreen").grid(row=12,column=2,sticky="w")
    FE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    KE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    CFE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    AbE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    AfE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    ZE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    ρVE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    ρLE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    ΦE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    HTE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    hwE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    d0E=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    C0E=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    nE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    LwE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    hoE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    βE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    EE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    τ1E=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    howE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    VE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    LE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    xmaxE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    ymaxE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    jtpE=tk.Entry(text2,relief="solid",cursor="hand2",bg="lightgreen")
    printEntry1=tk.Entry(text2,relief="groove",cursor="hand2",bg="lightgreen")
    FE.get()
    KE.get()
    CFE.get()
    AbE.get()
    AfE.get()
    ZE.get()
    ρVE.get()
    ρLE.get()
    ΦE.get()
    HTE.get()
    hwE.get()
    d0E.get()
    C0E.get()
    nE.get()
    LwE.get()
    hoE.get()
    βE.get()
    EE.get()
    τ1E.get()
    howE.get()
    VE.get()
    LE.get()
    xmaxE.get()
    ymaxE.get()
    jtpE.get()
    FE.grid(row=0,column=1)
    KE.grid(row=1,column=1)
    CFE.grid(row=2,column=1)
    AbE.grid(row=3,column=1)
    AfE.grid(row=4,column=1)
    ZE.grid(row=5,column=1)
    ρVE.grid(row=6,column=1)
    ρLE.grid(row=7,column=1)
    ΦE.grid(row=8,column=1)
    HTE.grid(row=9,column=1)
    hwE.grid(row=10,column=1)
    d0E.grid(row=11,column=1)
    C0E.grid(row=12,column=1)
    nE.grid(row=0,column=3)
    LwE.grid(row=1,column=3)
    hoE.grid(row=2,column=3)
    βE.grid(row=3,column=3)
    EE.grid(row=4,column=3)
    τ1E.grid(row=5,column=3)
    howE.grid(row=6,column=3)
    VE.grid(row=7,column=3)
    LE.grid(row=8,column=3)
    xmaxE.grid(row=9,column=3)
    ymaxE.grid(row=10,column=3)
    jtpE.grid(row=11,column=3)
    textp1=tk.Text(text2,wrap="word",bg="lightgray",fg="blue",font="KaiTi 12 ",height=8,width=25)
    textp1.config(bg="lightgreen")
    textp1.grid(row=13,column=2,sticky="w")
    printEntry1.grid(row=12,column=3)
    b1=tk.Button(text2,text="获取x轴y轴参考值",relief="raised",bg="lightgreen",command=getxy).grid(row=14,column=0,sticky="w")
    b2=tk.Button(text2,text="开始计算并绘图",relief="raised",bg="lightgreen",command=fHxNt).grid(row=14,column=1,sticky="n")
    b3=tk.Button(text2,text="查看精馏段负荷性能图",relief="raised",bg="lightgreen",command=showfigure1).grid(row=14,column=2,sticky="e")
    b4=tk.Button(text2,text="查看提馏段负荷性能图",relief="raised",bg="lightgreen",command=showfigure2).grid(row=15,column=0,sticky="w",pady=10)
    b5=tk.Button(text2,text="查看全塔负荷性能图",relief="raised",bg="lightgreen",command=showfigure3).grid(row=15,column=1,sticky="n",pady=10)
    b6=tk.Button(text2,text="删除精馏段已写数据",relief="raised",bg="lightgreen",command=lambda:[delete1(),clearE1()]).grid(row=15,column=2,sticky="e",pady=10)
    b7=tk.Button(text2,text="删除提馏段已写数据",relief="raised",bg="lightgreen",command=lambda:[delete2(),clearE1()]).grid(row=16,column=0,sticky="w",pady=10)
    b8=tk.Button(text2,text="删除全塔已写数据",relief="raised",bg="lightgreen",command=lambda:[delete3(),clearE1()]).grid(row=16,column=1,sticky="n",pady=10)
    b9=tk.Button(text2,text="退出程序",relief="raised",bg="lightgreen",command=root8.destroy).grid(row=16,column=2,sticky="e",pady=10)
    text2.config(state="disabled",bg="lightgreen")
    text2.grid(ipady=50)
    nootebook.add(frame1,text="雾沫夹带及液泛线方程参数查看")
    nootebook.add(frame2,text="负荷性能图绘制参数输入")
    nootebook.grid(padx=357,pady=30)
    root8.config(bg="lightgreen")
    root8.mainloop()
            

def function23():
    import tkinter as tk
    import os
    import shutil
    def makefile():   
        state=stateE.get()
        name=nameE.get()
        file_path="{}:\\{}".format(state, name)
        fullnameE.insert(0, file_path)
        if not os.path.exists(file_path):
            os.makedirs(file_path)
        return file_path
    def copyfile():
        name1=os.listdir("D:\化工原理课程设计")
        for i in range(len(name1)):
            src_path = "D:\化工原理课程设计\{}".format(name1[i])
            dst_path = fullnameE.get()
            shutil.copy(src_path, dst_path)
    def openfile():   
        os.startfile(fullnameE.get())
    def deletefile():   
        key=len(os.listdir(fullnameE.get()))
        if key==0:  
            os.removedirs(fullnameE.get())
        else:
            shutil.rmtree(fullnameE.get())
    def clear():
        fullnameE.delete(0,tk.END)
    root9=tk.Toplevel()
    root9.title("文件保存")
    screenWidth=root9.winfo_screenwidth()
    screenHeight=root9.winfo_screenheight()
    w=500
    h=400
    x=(screenWidth-w)/2
    y=(screenHeight-h)/2
    root9.geometry("%dx%d+%d+%d"%(w,h,x,y))
    pw=tk.PanedWindow(root9,background="lightgreen",orient="horizontal")
    frame1=tk.LabelFrame(pw,text="计算结果与文件",background="lightgreen",labelanchor="n",width=50,height=50)
    text=tk.Text(frame1,background="lightgreen",font="KaiTi 12",wrap="word",fg="blue")
    text.insert("end", "1.在进行数据保存的时候，需要创建一个新的文件夹来进行操作。\n2.在没有创建新的文件夹时，按动按钮不会有任何反应。\n3.在保证输入框（位置和文件名）中有内容时，按动“创建文件”，这时会在输出框（文件地址）出现创建的文件地址。\n")
    text.insert("end", "4.确保所有框中均有内容时，即可按动“打开文件”，可用于检查文件是否创建成功（此时文件夹为空）。\n5.文件创建成功，即可按动“数据导入”（建议先关掉上一步打开的文件夹），当按钮恢复后，表明导入成功，这时再按“打开文件”即可查看所有数据。\n")
    text.insert("end", "6.如果想修改文件名，要先点击“删除文件”将旧文件删除后，修改文件名框中内容，再次依据上述操作即可。\n7.当不希望进行其他操作时，点击“退出程序”即可结束程序。")
    label=tk.Label(frame1,text="请输入希望保存的位置（D/C）",bg="lightgreen").grid(row=1,column=0,sticky="w")
    label=tk.Label(frame1,text="请输入文件名",bg="lightgreen").grid(row=2,column=0,sticky="w")
    label=tk.Label(frame1,text="你所创建的文件地址为",bg="lightgreen").grid(row=3,column=0,sticky="w")
    stateE=tk.Entry(frame1,relief="solid",cursor="hand2",bg="lightgreen")
    nameE=tk.Entry(frame1,relief="solid",cursor="hand2",bg="lightgreen")
    fullnameE=tk.Entry(frame1,relief="groove",cursor="hand2",bg="lightgreen")
    stateE.get()
    nameE.get()
    fullnameE.get()
    stateE.grid(row=1,column=1)
    nameE.grid(row=2,column=1)
    fullnameE.grid(row=3,column=1)
    b1=tk.Button(frame1,text="创建文件",bg="lightgreen",font="KaiTi 12",command=makefile).grid(row=4,column=0,sticky="w")
    b2=tk.Button(frame1,text="数据导入",bg="lightgreen",font="KaiTi 12",command=copyfile).grid(row=4,column=1,sticky="w")
    b3=tk.Button(frame1,text="打开文件",bg="lightgreen",font="KaiTi 12",command=openfile).grid(row=4,column=2,sticky="w")
    b4=tk.Button(frame1,text="删除文件",bg="lightgreen",font="KaiTi 12",command=lambda:[deletefile(),clear()]).grid(row=4,column=3,sticky="w")
    b5=tk.Button(frame1,text="退出程序",bg="lightgreen",font="KaiTi 12",command=root9.destroy).grid(row=4,column=4,sticky="e")
    text.grid(row=0,columnspan=5)
    pw.add(frame1)
    pw.grid(padx=295,pady=30)
    root9.config(bg="lightgreen")
    root9.mainloop()    
            
def function24():
    import tkinter as tk
    with open("D:\数据生成及查询\需要输入的参数对照表.txt","r",encoding="utf-8") as f:
        content=f.read()
    root=tk.Toplevel()
    root.title("输入参数查看")
    text=tk.Text(root,height=400,width=500,bg="lightgray",font="KaiTi 11")
    text.insert("end", content)
    mark_list1=['1.0','4.0','14.0','23.0','39.0','81.0']
    mark_list2=['1.2','11.0','15.0','29.0','43.0','82.0']
    mark_list3=['1.15','21.0','33.0','46.0','57.0','68.0','74.0','80.0','104.0','111.0','119.0','123.0','134.0','143.0','153.0','163.0','178.0','183.0','190.0','200.0','202.0','205.0','209.0','15.0']
    mark_list4=['1.17','23.0','36.0','53.0','65.0','73.0','77.0','81.0','108.0','115.0','120.0','126.0','136.0','146.0','154.0','172.0','182.0','187.0','198.0','201.0','204.0','208.0','212.0','18.0']
    for i in range(len(mark_list1)):
        n1=2*i+1
        n2=2*i
        text.mark_set("mark{}".format(n2), mark_list1[i])
        text.mark_set("mark{}".format(n1), mark_list2[i])
        text.tag_add("tag{}".format(i), "mark{}".format(n2),"mark{}".format(n1))
        text.tag_config("tag{}".format(i),foreground="blue")
    for i in range(len(mark_list3)):
        n1=2*i+1
        n2=2*i
        text.mark_set("marks{}".format(n2), mark_list3[i])
        text.mark_set("marks{}".format(n1), mark_list4[i])
        text.tag_add("tags{}".format(i), "marks{}".format(n2),"marks{}".format(n1))
        text.tag_config("tags{}".format(i),foreground="purple")
    text.mark_set("mar1", '118.0')
    text.mark_set("mar2", '119.0')
    text.mark_set("mar3", '1.39')
    text.mark_set("mar4", '1.41')
    text.tag_add("ta1", "mar1","mar2")
    text.tag_add("ta2", "mar3","mar4")
    text.tag_config("ta1",foreground="green")
    text.tag_config("ta2",foreground="green")
    text.config(state="disabled")
    text.pack()
    root.mainloop()                 





import tkinter as tk
window=tk.Tk()
window.title("总选框")
screenWidth=window.winfo_screenwidth()
screenHeight=window.winfo_screenheight()
w=500
h=400
x=(screenWidth-w)/2
y=(screenHeight-h)/2
window.geometry("%dx%d+%d+%d"%(w,h,x,y))
pw=tk.PanedWindow(window,orient="horizontal",bg="lightgreen")
frame1=tk.LabelFrame(pw,text="操作选项按钮",background="lightgreen",height=400,width=500,labelanchor="n")
text1=tk.Text(frame1,height=40,width=50,bg="lightgreen")
b1=tk.Button(text1,text="1.物料衡算               ",bg="lightgreen",fg="black",font="KaiTi",command=function1).grid(row=0,column=0,sticky="w")
b2=tk.Button(text1,text="2.温度求取               ",bg="lightgreen",fg="black",font="KaiTi",command=function2).grid(row=1,column=0,sticky="w")
b3=tk.Button(text1,text="3.相对挥发度计算         ",bg="lightgreen",fg="black",font="KaiTi",command=function3).grid(row=2,column=0,sticky="w")
b4=tk.Button(text1,text="4.回流比R与进料热状态确定",bg="lightgreen",fg="black",font="KaiTi",command=function4).grid(row=3,column=0,sticky="w")
b5=tk.Button(text1,text="5.操作线方程确定         ",bg="lightgreen",fg="black",font="KaiTi",command=function5).grid(row=4,column=0,sticky="w")
b6=tk.Button(text1,text="6.理论塔板数计算         ",bg="lightgreen",fg="black",font="KaiTi",command=function6).grid(row=5,column=0,sticky="w")
b7=tk.Button(text1,text="7.x-y图绘制              ",bg="lightgreen",fg="black",font="KaiTi",command=function7).grid(row=6,column=0,sticky="w")
b8=tk.Button(text1,text="8.操作压力计算           ",bg="lightgreen",fg="black",font="KaiTi",command=function8).grid(row=7,column=0,sticky="w")
b9=tk.Button(text1,text="9.操作温度计算           ",bg="lightgreen",fg="black",font="KaiTi",command=function9).grid(row=8,column=0,sticky="w")
b10=tk.Button(text1,text="10.平均摩尔质量计算      ",bg="lightgreen",fg="black",font="KaiTi",command=function10).grid(row=9,column=0,sticky="w")
b11=tk.Button(text1,text="11.平均密度计算          ",bg="lightgreen",fg="black",font="KaiTi",command=function11).grid(row=10,column=0,sticky="w")
b12=tk.Button(text1,text="12.液相平均表面张力计算  ",bg="lightgreen",fg="black",font="KaiTi",command=function12).grid(row=11,column=0,sticky="w")
b13=tk.Button(text1,text="13.液相平均黏度计算          ",bg="lightgreen",fg="black",font="KaiTi",command=function13).grid(row=0,column=1,sticky="w")
b14=tk.Button(text1,text="14.体积流量计算              ",bg="lightgreen",fg="black",font="KaiTi",command=function14).grid(row=1,column=1,sticky="w")
b15=tk.Button(text1,text="15.塔径计算                  ",bg="lightgreen",fg="black",font="KaiTi",command=function15).grid(row=2,column=1,sticky="w")
b16=tk.Button(text1,text="16.精馏塔有效高度计算        ",bg="lightgreen",fg="black",font="KaiTi",command=function16).grid(row=3,column=1,sticky="w")
b17=tk.Button(text1,text="17.溢流装置参数计算          ",bg="lightgreen",fg="black",font="KaiTi",command=function17).grid(row=4,column=1,sticky="w")
b18=tk.Button(text1,text="18.弓形降液管参数计算        ",bg="lightgreen",fg="black",font="KaiTi",command=function18).grid(row=5,column=1,sticky="w")
b19=tk.Button(text1,text="19.塔板布置及筛孔参数计算    ",bg="lightgreen",fg="black",font="KaiTi",command=function19).grid(row=6,column=1,sticky="w")
b20=tk.Button(text1,text="20.压力与降液管内液体高度验算",bg="lightgreen",fg="black",font="KaiTi",command=function20).grid(row=7,column=1,sticky="w")
b21=tk.Button(text1,text="21.雾沫夹带核算              ",bg="lightgreen",fg="black",font="KaiTi",command=function21)
b21.grid(row=8,column=1,sticky="w")
b22=tk.Button(text1,text="22.塔板负荷性能图绘制        ",bg="lightgreen",fg="black",font="KaiTi",command=function22).grid(row=9,column=1,sticky="w")
b23=tk.Button(text1,text="23.文件保存                  ",bg="lightgreen",fg="black",font="KaiTi",command=function23).grid(row=10,column=1,sticky="w")
b24=tk.Button(text1,text="24.参数查看                  ",bg="lightgreen",fg="black",font="KaiTi",command=function24).grid(row=11,column=1,sticky="w")
b25=tk.Button(text1,text="退出程序",bg="lightgreen",fg="black",font="KaiTi",command=window.destroy).grid(row=12,column=0,columnspan=2,sticky="n",ipadx=100)
text1.grid()
frame2=tk.LabelFrame(pw,text="程序操作说明",background="lightgreen",height=40,width=500,labelanchor="n")
text2=tk.Text(frame2,height=40,width=70,bg="lightgreen",wrap="word",font="KaiTi 12")
text2.insert("end", "1.本程序根据本校化工原理课程设计要求，依次将化工原理设计任务分成多个计算步骤，实现数据输出。其中一些原始数据，比如物系数据已经在相关参考文献和网站中有所收录并经过了初步处理，以作为程序内部原始数据。\n")
text2.insert("end", "2.本程序需要使用者准备的数据有:")
text2.insert("end", "轻组分摩尔质量M1、重组分摩尔质量M2、设计任务（吨/年）、一年中实际生产天数（天）、xD，xF，xW所对应的质量分数、塔顶总压力（绝对压力）、甲苯和苯Antoine方程中的常数A，B，C、当进料热状态q≠1时，还需要查询汽化潜热r，平均比热容Cp。","1")
text2.insert("end", "以上是需要程序获取的原始输入参数，在程序进行计算过程中会需要使用者提前准备好\n")
text2.insert("end", "3.程序在运行过程中，需要使用者注意输入一些中间参数，这些中间参数由原始数据计算所得，会输出在对应的文件中。不过由于不便于查看，所以将本程序所需要的所有输入数据整理在一份txt文件中，可点击操作按钮中")
text2.insert("end","“参数查看”","1")
text2.insert("end", "进行查找。希望使用者在程序运行过程中注意在输出框中获取对应的参数并整理好（建议整理成一份txt文件并保存到自己知道的位置，方便查看）。\n")
text2.insert("end", "4.在计算塔径的时候，首先是根据已经获得的数据，计算出精馏段和提馏段的塔径，然后进行比较，两者接近，即可根据两者数据进行圆整（塔径不是整数时）。圆整可以查表，也可以遵循我国压力容器公称直径标准：")
text2.insert("end", "直径在1m以下间隔为100mm；直径在1m以上间隔为200mm","1")
text2.insert("end", "比如计算出的塔径是精馏段0.98，提馏段0.95，可圆整为1m或者0.9m；若计算出的塔径是精馏段1.38，提馏段1.29，可圆整为1.2m或者1.4m。")
text2.tag_config("1",foreground="blue")
text2.grid()
pw.add(frame1)
pw.add(frame2)
pw.grid(padx=100)
window.config(bg="lightgreen")
window.mainloop()   

            
