from random import random
class Matrix:
    def __add__(self, other):
        return self.Add(other)
    def __sub__(self, other):
        return self.Subtract(other)
    def __mul__(self, other):
        return self.MatMul(other) if type(other)==Matrix else self.ScaMul(other)
    def __rmul__(self, other):
        return self.ScaMul(other)
    def __str__(self):
        return "\n".join(" ".join(f"{self.Matrix[a]:>5.3f}" for a in range(r*self.column,(r+1)*self.column)) for r in range(self.row))
    def __init__(self,row=2,column=2):
        self.row=row
        self.column=column
        self.Matrix=[0 for i in range(self.column*self.row)]
    def RandomMatrix(self,digits=2):
        for i in range(self.row*self.column):
            self.Matrix[i]=int(random()*10**digits)
    def MakeMatrix(self):
        for i in range(self.row*self.column):
            self.Matrix[i]=int(input(f"Element M[{1+i//self.column}][{1+i%self.column}]: "))
    def FromStr(self,string):
        for j in ("[","]",","):
            string=string.replace(j," ")
        string=string.split()
        for j in range(len(string)):
            self.Matrix[j]=int(string[j])
    def Display(self):
        return print(self)
    def Transpose(self):
        Matrix1=Matrix(self.column,self.row)
        for i in range(self.row*self.column):
            Matrix1.Matrix[i]=self.Matrix[i//self.row+(self.column)*(i%self.row)]
        return Matrix1
    def Add(self,other):
        if(self.row!=other.row or self.column!=other.column): return print("Value DNE!")
        Matrix1=Matrix(self.row,self.column)
        for i in range(self.row*self.column):
            Matrix1.Matrix[i]=self.Matrix[i]+other.Matrix[i]
        return Matrix1
    def Subtract(self,other):
        if(self.row!=other.row or self.column!=other.column): return print("Value DNE!")
        Matrix1=Matrix(self.row,self.column)
        for i in range(self.row*self.column):
            Matrix1.Matrix[i]=self.Matrix[i]-other.Matrix[i]
        return Matrix1
    def MatMul(self,other):
        if(self.column!=other.row): return print("Value DNE!")
        Matrix1=Matrix(self.row,other.column)
        for i in range(self.row):
            for j in range(other.column):
                val=0
                for k in range(self.column):
                    val+=self.Matrix[i*self.column+k]*other.Matrix[other.column*k+j]
                Matrix1.Matrix[i*other.column+j]=val
        return Matrix1
    def ScaMul(self,val):
        Matrix1=Matrix(self.row,self.column)
        for i in range(self.row*self.column):
            Matrix1.Matrix[i]=val*self.Matrix[i]
        return Matrix1
    def Trace(self):
        if(self.row!=self.column): return print("Value DNE!")
        trace=0
        for i in range(self.row):
            trace+=self.Matrix[i*(self.row+1)]
        return trace
    def Det(self): #Works for non-zero entries on the diagonal#
        if(self.row!=self.column): return print("Value DNE!")
        Det=self.Matrix[::]
        for i in range(self.row-1,0,-1):
            for j in range(i):
                for k in range(i+1):
                    Det[j*self.column+k]-=Det[j*self.column+i]*Det[i*self.column+k]/Det[i*(self.column+1)]
        det=1
        for i in range(self.row):
            det*=Det[i*(self.row+1)]
        return round(det,5)
    def Minor(self,row,column):
        Matrix1=Matrix(self.row-1,self.column-1)
        j=0
        for i in range(self.row*self.column):
            if(i%self.column!=column-1 and i//self.column!=row-1):
                Matrix1.Matrix[j]=self.Matrix[i]
                j+=1
        return Matrix1.Det()
    def Cofactor(self,row,column):
        return self.Minor(row,column)*(-1)**(row+column)
    def Adjoint(self):
        if(self.row!=self.column): return print("Value DNE!")
        Matrix1=Matrix(self.row,self.column)
        for i in range(self.row*self.column):
            Matrix1.Matrix[i]=self.Cofactor(1+i//self.column,1+i%self.column)
        return Matrix1.Transpose()
    def Inverse(self):
        d=self.Det()
        if(d is None): return
        if(d==0): return print("Value DNE!")
        return self.Adjoint().ScaMul(1/d)