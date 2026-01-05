from pyscript import display, document

def getting_info(e):
    sub1 = float(document.getElementById("sci").value)
    sub2 = float(document.getElementById("eng").value)
    sub3 = float(document.getElementById("ict").value)
    sub4 = float(document.getElementById("math").value)
    sub5 = float(document.getElementById("fili").value)
    sub6 = float(document.getElementById("pe").value)

    sci = 5
    eng = 5
    ict = 2
    math = 5
    fili = 3
    pe = 1

    total_average = sci + eng + ict + math + fili + pe
    calculate = ((sub1*sci)+(sub2*eng)+(sub3*ict)+(sub4*math)+(sub5*fili)+(sub6*pe)) / (total_average) 

    display(calculate, target="output")

    if total_average <= 75:
            display(f'You passed!', target='output')
    else:
            display(f'You failed!', target='output')
