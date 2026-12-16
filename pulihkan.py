import os,glob,re
# Jalankan di folder hasil ekstrak: python pulihkan.py  -> hasil di folder "asli"
def tulis(n,d):
    p=os.path.join('asli',n)
    assert os.path.abspath(p).startswith(os.path.abspath('asli')+os.sep)
    os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,'wb').write(d)
for f in glob.glob('[123]_*/*.txt'):
    s=open(f,'rb').read().decode('utf-8')
    a=re.split(r'^@@@FILE ([01]) (.+)\n',s,flags=re.M)
    for i in range(1,len(a),3):
        t=a[i+2]
        if a[i]=='1': t=t[:-1]
        tulis(a[i+1],t.encode('utf-8'))
for f in glob.glob('[45]_*/*'):
    tulis(os.path.basename(f).replace('__','/'),open(f,'rb').read())
