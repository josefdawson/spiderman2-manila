p=r"C:\Users\josef\spiderman-ph\index.html"
s=open(p,encoding='utf-8').read()
s=s.replace('<div class="hud">','<div class="hud" style="display:none;">',1)
s=s.replace('<div class="help">','<div class="help" style="display:none;">',1)
s=s.replace('<div class="top-right">','<div class="top-right" style="display:none;">',1)
open(p,'w',encoding='utf-8').write(s)
print('ok')
