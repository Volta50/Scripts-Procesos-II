
import math
D_c=12 #mm Diametro Broca
v_c=85 #m*min^-1 Velocidad de corte
f_n=0.19 #mm Avance por rotación
m_c=0.41 #constante adimensional
k_c1 =750  #N*mm^-2 Fuerza de corte específica normalizada
nz = 1 # Número de filos
kappa = 88 # degrees 
y_0 =15 # degrees Ángulo de desprendimiento


n_t=0 #min^-1 frecuencia por rotación broca
v_f=0 #mm*min^-1 velocidad de avance 
a_c=0 #mm espesor de viruta no deformada
F_f=0 #N fuerza de avance
P_c=0 #kW Potencia de corte
M_c=0 #N*m Torque de corte
z_w=0 #mm^3*min^-1 Tasa de remoción de material
k_c=0 #N*mm^-2 Fuerza específica de corte 
f_z = f_n/nz # mm Avance por filo


def get_n_t():
    global n_t 
    n_t = (v_c*1000)/(D_c*math.pi)
    print("n_t= " + str(n_t) + " min^-1\n")

def get_v_f():
    global v_f 
    v_f = f_n*n_t 
    print("v_f= " +str(v_f) + " mm*min^-1\n")
    
def get_a_c():
    global a_c 
    a_c = f_z*math.sin(kappa*(math.pi/180))
    print("a_c= " +str(a_c) + " mm\n")

def get_z_w():
    global z_w
    z_w = math.pi*(math.pow(D_c,2)*v_f)/4
    print("z_w= " +str(z_w) + " mm^3*min^-1\n")


def get_k_c():
    global k_c
    k_c = k_c1*math.pow(a_c,-1*m_c)*(1-y_0/100)
    print("k_c= " + str(k_c) + " N/mm^2\n")   
    
    

def get_F_f():
    global F_f
    F_f = 0.5*k_c*(D_c/2)*f_n*math.sin(kappa*(math.pi/180))
    print("F_f= " + str(F_f) + " N\n")   
    
    
def get_P_c():
    global P_c
    P_c = k_c*f_n*D_c*v_c/(240*1000)
    print("P_c= " + str(P_c) + " N\n")   
    
def get_M_c():
    global M_c
    M_c = P_c*30*1000/(math.pi*n_t)
    print("M_c= " + str(M_c) + " Nm\n")   
    
def main():
    get_n_t()
    get_v_f()
    get_a_c()
    get_z_w()
    get_k_c()
    get_F_f()
    get_P_c()
    get_M_c()
main()






