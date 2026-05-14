import uniquelang as ul
import re
with open(r'C:\Users\manoj\OneDrive\Desktop\Sc-generatar\reciveDetails.txt','r',encoding='utf-8') as file:
    ans = file.readlines()
with open(r'C:\Users\manoj\OneDrive\Desktop\Sc-generatar\decodedtext.txt','w',encoding='utf-8') as file1:
    for i in ans:
        res = ul.NewLang(str(i),'decode')
        if isinstance(res, str):
            file1.write(res.strip() + '\n')
        else:
            for line in res:
                file1.write(str(line).strip() + '\n')