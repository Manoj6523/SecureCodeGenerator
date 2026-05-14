def NewLang(b,c):
    a = {'a': '@', 'b': '-', 'c': '?', 'd':'/', 'e': '(','f':'()', 'g': '&', 'h': 8,'i':'%', 'j':'#', 
        'k': '^', 'l': '$', 'm': '👌', 'n': '[', 'o': '❤️', 'p': ']', 'q': '<', 'r': '>', 's': '=', 
        't': ';', 'u': ',', 'v': 22, 'w': '_', 'x': '😒', 'y': '🤦‍♂️', 'z': '😁',' ':'108','A':'🚎',
        'B':'🚗','C':'🙂','D':'🎆','E':'🎈','F':'💝','G':'℃','H':'🥵','I':'😶‍🌫️','J':'👾','K':'👺',
        'L':'🛵','M':'🎅',"N":'🪱','O':'🙈','P':'🙉','Q':'🐦‍🔥','R':'🧑‍🦯‍➡️','S':'🐃','T':65,'U':23,'V':'⇱',"W":
        '🦴','X':'🧜‍♀️','Y':'☄️','Z':'⛑️','1':'|','2':';)','3':':D','4':';-)','5':'¬_¬','6':':-O','7':
        ':[','8':'=)','9':'=_=','0':'U_U','@':45,'_':92,'&':78,'{':12,'}':13,'*':68,'%':152,'#':'௹',';'
        :'🍔','<':55,'>':59,'.':2003,'(':'🍖',')':'🔱','-':':-*','/':'Y.Y','"':'ℳ',"'":'⌀',
        ":":'⁖','+':'‿','`':'⨨','[':'↮',']':'∬',',':"Ÿ",'?':'ě','~':1,'|':206,',':309,'—':9090,'^':17,'=':'XII'}
    l=[]
    m=[]
    flag1=False
    flag=False
    j=0
    #b = str(input("Enter The Name:")).strip()
    #c = str(input('Enter code(if string) or decode(if number):'))
    if c == 'code':
        for j in b:
            if j in a:
                l.append(a[j])
                flag1=True
    if c=='decode':
        j=''.join(str(i) for i in list(b))
        for t in j.split(' '):
            for k,v in a.items():
                if str(v)==str(t):
                    m.append(k)
                    flag = True
    if(flag1):
        #print(*l)
        return l
        #print("Coded MSG: ",*l)
            
    elif(flag):
        #print('Decode MSG: ',end='')
        q=''.join(str(i) for i in m)
        #print(q)
        return q
    elif(b=='♂️'):
        pass
    else:
        #print("check the code and decode option or Enter Name correctly")
        return "check the code and decode option or Enter Name correctly"
if __name__ == "__main__":
    for i in range(1):
        v=str(input("Enter The Name:")).strip()
        s=str(input('Enter code(if string) or decode(if number):'))
        NewLang(v,s)
