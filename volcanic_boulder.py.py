#Computational Project 2.3
import matplotlib.pyplot as plt
import numpy as np

def case1():
    u=50 #m/s
    y_list=[]
    t_list=[]
    v_list=[]
    g=9.8  #m/s^2
    tmax=(2*u)/g
    for t in np.arange(0,tmax,0.5):
        y=u*t-0.5*g*t**2
        v=u-g*t
        y_list.append(y)
        t_list.append(t)
        v_list.append(v)

    plot_graph(t_list,y_list,'t (s)','y (m)','Position-time graph',3,3,1)
    plot_graph(t_list,v_list,'t (s)','v (m/s)','Velocity-time graph',3,3,2)




def case2():
    u=50 #m/s
    x_list=[]
    y_list=[]
    t_list=[]
    vx_list=[]
    vy_list=[]
    g=9.8  #m/s^2
    theta=np.radians(10)
    tmax=(2*u*np.cos(theta))/g

    for t in np.arange(0,tmax,0.5):
        x=u*np.sin(theta)*t
        y=u*np.cos(theta)-0.5*g*t**2
        vx=u*np.sin(theta)
        vy=u*np.cos(theta)-g*t
        x_list.append(x)
        y_list.append(y)
        t_list.append(t)
        vx_list.append(vx)
        vy_list.append(vy)

    plot_graph(t_list,x_list,'t (s)','x (m)','x-t graph',3,3,3)
    plot_graph(t_list,y_list,'t (s)','y (m)','y-t graph',3,3,4)
    plot_graph(t_list,vx_list,'t (s)','vx(m/s)','vx-t graph',3,3,5)
    plot_graph(t_list,vy_list,'t (s)','vy (m/s)','vy-t graph',3,3,6)
    plot_graph(x_list,y_list,'x (m)','y (m)','x-y graph',3,3,7)



def plot_graph(x,y,xlabel,ylabel,title,rows,cols,n):
    plt.subplot(rows,cols,n)
    plt.plot(x,y,'r-')
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(True)
    
    

    
case1()
case2()
plt.show()
