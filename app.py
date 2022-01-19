import math
import re
from flask import Flask, render_template, url_for, request, redirect
from werkzeug.wrappers import response
app = Flask(__name__)


def nzd_rek(a, b):
    if a == 0:
        return b
    return int(nzd_rek(b % a, a))


def upper(matrix):
    while(matrix[0][0] != 0 and matrix[1][0] != 0):
        if(matrix[0][0] >= matrix[1][0]):
            q = int(matrix[0][0]/matrix[1][0])
            matrix[0][0] = matrix[0][0]-q*matrix[1][0]
            matrix[0][1] = matrix[0][1]-q*matrix[1][1]
            matrix[0][2] = matrix[0][2]-q*matrix[1][2]
        else:
            r = int(matrix[1][0]/matrix[0][0])
            matrix[1][0] = matrix[1][0]-r*matrix[0][0]
            matrix[1][1] = matrix[1][1]-r*matrix[0][1]
            matrix[1][2] = matrix[1][2]-r*matrix[0][2]
    print(matrix)


@app.route("/")
def home():
    return render_template('index.html')

# if __name__ == "__main__":
#     app.run(debug=True)


@app.route("/modadd", methods=['POST'])
def modadd():
    if request.method == "POST":

        num1 = int(request.form['num1'])
        num2 = int(request.form['num2'])
        mod = int(request.form['mod'])
        if num1 > 0 and num2 > 0 and mod > 0:
         result = (num1+num2) % mod
        else:
         result = "NaN"
    return render_template('index.html', res1=result)


@app.route("/modsub", methods=['POST'])
def modsub():
    if request.method == "POST":

        num1 = int(request.form['num1'])
        num2 = int(request.form['num2'])
        mod = int(request.form['mod'])
        if num1 > 0 and num2 > 0 and mod > 0:
         result = (num1-num2) % mod
        else:
         result = "NaN"
    return render_template('index.html', res2=result)


@app.route("/modmul", methods=['POST'])
def modmul():
    if request.method == "POST":

        num1 = int(request.form['num1'])
        num2 = int(request.form['num2'])
        mod = int(request.form['mod'])
        if num1 > 0 and num2 > 0 and mod > 0:
         result = (int(num1)*int(num2)) % int(mod)
        else:
         result = "NaN"
    return render_template('index.html', res3=result)


@app.route("/nzs", methods=['POST'])
def nzs():
    if request.method == "POST":

        x = int(request.form['num1'])
        y = int(request.form['num2'])
        if x > 0 and y > 0:
         if x > y:
            greater = x
         else:
            greater = y

         while(True):
            if((greater % x == 0) and (greater % y == 0)):
                lcm = greater
                break
            greater += 1
        else:
         result = "NaN"

    return render_template('index.html', res4=lcm)


@app.route("/nzd", methods=['POST'])
def nzd():
    if request.method == "POST":

        x = int(request.form['num1'])
        y = int(request.form['num2'])
        if x > 0 and y > 0:
         result = math.gcd(x, y)
        else:
         result = "NaN"
        return render_template('index.html', res5=result)


@app.route("/euler", methods=['POST'])
def euler():
    if request.method == "POST":
        n = int(request.form['num1'])
        if(n > 1000012337 or n < 1):
            num = "NaN"
        else:
            i = 1
            num = 0
            while(n+1 != i):
                if(nzd_rek(n, i) == 1):
                    num = num+1
                i = i+1

            return render_template('index.html', res6=num)


@app.route("/inverse", methods=['POST'])
def inverse():
    if request.method == "POST":
        x = int(request.form['num1'])
        m = int(request.form['mod'])
        for i in range(1, m):
         if (((x%m) * (i%m)) % m == 1):
            result = i
    return render_template('index.html', res7=result)

@app.route("/kongruencija", methods=['POST'])
def kongruencija():
    if request.method == "POST":
        x = int(request.form['num1'])
        y = int(request.form['num2'])
        m = int(request.form['mod'])
        nzd = nzd_rek(x, m)
        a = x/nzd
        b = y/nzd
        mod = m/nzd

        if nzd_rek(a, mod) != 1 or m < 1 or y < 1 or x < 1:
            result = "NnN"
        else:
            if a >= b:
                matrix = [[a, 1, 0], [mod, 0, 1]]
            else:
                matrix = [[mod, 0, 1], [a, 1, 0]]
                upper(matrix)
            if matrix[0][0] > 0:
                result = (matrix[0][1]*(y/nzd)) % m
            else:
                result = (matrix[1][1]*(y/nzd)) % m

    return render_template('index.html', res8=result)

@app.route("/blankship", methods=['POST'])

def blankship():
     if request.method == "POST":
        a = int(request.form['num1'])
        b = int(request.form['num2'])
        matrix = [[a,1,0],[b,0,1]]
        upper(matrix)
        if matrix[0][0]>0 :
             result = "b_result_1", str(matrix[0][0])+'='+'('+str(matrix[0][1])+')'+''+str(a)+'+'+'('+str(matrix[0][2])+')'+''+str(b)
        else: 
            result = "b_result_1", str(matrix[1][0])+'='+'('+str(matrix[1][1])+')'+''+str(a)+'+'+'('+str(matrix[1][2])+')'+''+str(b)

     return render_template('index.html', res9=result)