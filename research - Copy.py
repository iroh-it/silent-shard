#########################
######## imports ########
#########################
from math import sqrt as root
from time import sleep as wait
from datetime import datetime as tim
########################\
######   Credits   #####|
################# 0_x ##/

inspects = [
    "Shh-User // iroh-it"
    ]
def left(string,adjust=None): #string adjust
    string = str(string)
    if adjust is None:
        adjust = len(string)
    aText = " "* ( adjust-len(string) )
    newString = string+aText
    return newString
def right(string,adjust=None): #string adjust
    string = str(string)
    if adjust is None:
        adjust = len(string)
    aText = " "* ( adjust-len(string) )
    newString = aText+string
    return newString

def tribute():
    print("Credits:")
    i = 1
    for user in inspects:
        print("[",right(i,3),"]",":",user)
    return
#########################
### Rooting Functions ###
#########################

def root_iT(myInt):
    if not isinstance(myInt,int):
        print("(e) <> not an int")
        print(f"(e)  |  {myInt}")
        return False
    else:
        steps = [myInt]; i = 1
        ans = myInt
        rem = []
        while ans > 1.00000000000000001: # 16
            ans = root(ans)
            #    print(ans)
            steps.append(ans)
            i += 1
        Ra = steps[51]; step = i
        Ra = (Ra)
        return [Ra, [step,steps]]
def Ra(num): #root depth limit cross point
    return root_iT(num)[0]
def depth(num): #number root depth constant
    return root_iT(num)[1][0]
def steps(num,inc=True): #list array steps
    if inc:
        return root_iT(num)[1][1]
    else:
        return root_iT(num)[1][1][1:]
#########################
##### mathFunctions #####
#########################
def mean(lst):
    l = len(lst)
    m = sum(lst)/l
    return m
def med(numbers):
    ## googleGrab;;
    ## not gonna rewrite stats or require a pip
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
 
    if n % 2 == 1:
        median = sorted_numbers[n // 2]
    else:
        mid1 = sorted_numbers[n // 2 - 1]
        mid2 = sorted_numbers[n // 2]
        median = (mid1 + mid2) / 2
    return median

## wouldnt let me iterate the values list while it was in the dict smh
## but i swear it was letting me at first,, didnt want to import json
def deco(dic):
    aDict = []
    for key in dic:
        aDict.append(
            dic[key]
            )
    return aDict

#########################
#### Root T.  Review ####
#########################
oDict = {}
def display(find=None):
    if find is not None:
        v = oDict[find]
        q = deco(v)
        print(
            right(find,5),
            right(len(v),10),
            left( mean(q), 20),
            left( med(q), 20)
            )
    elif find is None:
        for item in oDict:
            v = oDict[item]
            q = deco(v)
            print(
                right(item,5),
                right(len(v),10),
                left( mean(q), 20),
                left( med(q), 20)
                )
def grab(): #so we can pick back up on incroments
    if oDict == {}:
        oDict[depth(2)] = {
                2: Ra(2)
                }
    keys = []; lValues = []
    for key in oDict:
        keys.append(key)
    key = keys[ len(keys)-1 ]
    lKey =key
    for value in oDict[key]:
        lValues.append(value)
    lValue = lValues[ len(lValues)-1 ]
    return [lKey,lValue]
storeDepth = 52; getTo = 8886106
def incro(incroment=1): #so we can incroment in post review for next review
    global storeDepth
    last = grab()[1]
    lastIncroment = last + incroment
    i = last
    while i < lastIncroment:
        i += 1
        dim = root_iT(i)
        d = dim[1][0]
        r = dim[0]
        try:
            oDict[d]
            found = True
        except:
            oDict[d] = {
                i: r
                }
            found = False
        if found:
            oDict[d][i] = Ra(i)
        if storeDepth < d:
            display(d-1)
            storeDepth = d
    display(storeDepth)

#########################
####  IDLE DISPLAY   ####
#########################
def header():
    print(
        left("Depth",5),
        right("Width",10),
        left("Mean",20),
        left("Median",20)
        )
def command():
    txt1 = "Base value"
    txt2 = "finds Depth"
    length = max( len(txt1), len(txt2) )
    print(">>")
    print(">>",f"running to seat")
    print(">>", right( txt1,length ),":",getTo )
    print(">>", right( txt2,length ),":",depth(getTo) )
    print(">>")


#########################
#### when i say  RUN ####
#########################    
### complete first 5 depths
### at 16 bit(*) / sig. figures
tribute()
command()
startTime = tim.now(); print("@",startTime)
header()
incro(getTo) # +1
stopTime = tim.now()
print("Took",":",stopTime-startTime)

    

    
