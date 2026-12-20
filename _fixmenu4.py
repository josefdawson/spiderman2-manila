p=r"C:\Users\josef\spiderman-ph\index.html"
s=open(p,encoding='utf-8').read()
s=s.replace(
'''  <div id="mainMenu" style="position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;z-index:70;color:#fff;background:linear-gradient(to bottom, rgba(0,0,0,0.25), rgba(0,0,0,0.05) 35%, rgba(0,0,0,0.35));">''',
'''  <div id="mainMenu" style="position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;z-index:9999;color:#fff;background:linear-gradient(to bottom, rgba(10,18,30,0.92), rgba(10,18,30,0.75) 35%, rgba(10,18,30,0.95));pointer-events:auto;">''')
open(p,'w',encoding='utf-8').write(s)
print('ok')
