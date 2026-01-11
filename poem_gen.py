#nonsense poem generator
from unicodedata import *
from collections import Counter
from random import *
from getpass import *
print("Xin vui lòng đợi, chương trình đang khởi tạo những thứ cần thiết...")
def is_huyen(s):
    s=normalize("NFD",s)
    return any(c=="\u0300" for c in s)

def collapse_suffix(s):
    s=s.replace("iên", "ên").replace("yên", "ên").replace("uyên", "ên")
    
    s=s.replace("uân", "ân")
    s=s.replace("uôn", "ôn").replace("oan", "ôn")
    s=s.replace("ang", "ang").replace("oang", "ang").replace("uang", "ang")
    s=s.replace("ương", "ang").replace("iêng", "ang")
    s=s.replace("uông", "ương")
    s=s.replace("ong", "ong").replace("ông", "ong").replace("ung", "ong")
    s=s.replace("ă", "a")
    s=s.replace("y", "i")
    s=s.replace("oa", "a").replace("oe", "e")
    s=s.replace("uê", "ê").replace("uy", "i").replace("uây", "ây")
    s=s.replace("ia", "i").replace("ya", "i")
    s=s.replace("ưa", "ư").replace("ua", "u")
                                   
    return s

def bang_trac(s):
    s=normalize("NFD",s)
    for i in s:
        if i=="\u0300":
            return "bang"
        if i in ["\u0301","\u0309","\u0303","\u0323"]:
            return "trac"
    return "bang"

def rhyme(a,b):
    a=collapse_suffix(a)
    b=collapse_suffix(b)
    prefix1=""
    prefix2=""
    for i in range(len(a)-1,-1,-1):
        prefix1+=normalize("NFD",a[i])[0]
        if normalize("NFD",a[i])[0] in "aăâeêioôơuưy":
            break
    for i in range(len(b)-1,-1,-1):
        prefix2+=normalize("NFD",b[i])[0]
        if normalize("NFD",b[i])[0] in "aăâeêioôơuưy":
            break
    return prefix1==prefix2 and bang_trac(a)==bang_trac(b)

line=[]
def search(lenline,prevline):
    global line
    if len(line)==lenline:
        if len(prevline)==0 or rhyme(prevline[-1],line[5]):
            if bang_trac(line[5])=="bang" and (lenline==6 or bang_trac(line[7])=="bang") and bang_trac(line[3])=="trac":
                if lenline==6 or ((is_huyen(line[5]) and not is_huyen(line[7])) or (not is_huyen(line[5]) and is_huyen(line[7]))):
                    if not line[-1] in unrhymable:
                        return True
        return False
    else:
        if line!=[]:
            if prevline!=[] and len(line)==5:
                intersection=list(Counter(rhymelist[prevline[-1]])&Counter(successor[line[-1]]))
            else:
                intersection=successor[line[-1]]
            shuffle(intersection)
            for i in intersection:
                if len(line)==3 and bang_trac(i)=="bang":continue
                if len(line)==5 and bang_trac(i)=="trac":continue
                if len(line)==7 and bang_trac(i)=="trac":continue
                if len(line)>=6 and prevline!=[] and not rhyme(prevline[-1],line[5]):continue
                if len(line)==8 and not ((is_huyen(line[5]) and not is_huyen(line[7])) or (not is_huyen(line[5]) and is_huyen(line[7]))):continue
                line.append(i)
                tmp=search(lenline,prevline)
                if tmp:
                    return True
                line.pop()
            return False
        else:
            another_tmp=list(successor.keys())
            shuffle(another_tmp)
            for i in another_tmp:
                line.append(i)
                tmp=search(lenline,prevline)
                if tmp:
                    return True
                line.pop()
            return False

with open("data.txt","r",encoding="utf-8") as f:
    data=f.read()
data=data.split("\n")
successor=dict()
for i in data:
    word=i.split(" ")
    word=[(i.strip(".,?! -'\"")).lower() for i in word]
    for j in range(len(word)-1):
        if word[j] in successor:
            successor[word[j]].append(word[j+1])
        else:
            successor[word[j]]=[word[j+1]]
    if not word[-1] in successor:
        successor[word[-1]]=[]
unrhymable=[]
rhymelist=dict()
words=list(successor.keys())
for i in words:
    c=False
    tmp=[]
    for j in words:
        if rhyme(j,i):c|=i!=j;tmp.append(j)
    if not c:
        unrhymable.append(i)
    else:
        rhymelist[i]=tmp.copy()

t=0
prev=[]
print("\nKhởi tạo xong")
print("\nHãy nhấn Enter để chương trình tạo ra dòng tiếp theo\n")

while True:
    line=[]
    tmp=search(6+t*2,prev)
    if tmp:
        getpass((" ".join(line)).capitalize())
    else:
        break
    prev=line.copy()
    t+=1
    t%=2
print("\nChương trình kết thúc vì không thể tạo thêm dòng")