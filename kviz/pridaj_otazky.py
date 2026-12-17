# Použitie: python3 kviz/pridaj_otazky.py kviz/index.html nove.txt
# nove.txt: riadky vo formáte [kat, otázka, správna, [3 nesprávne], vysvetlenie], ako v poli Q.
# Skript odmietne duplicitné otázky.
import sys,re
p=sys.argv[1];new=open(sys.argv[2]).read().strip().rstrip(',')
s=open(p).read()
anchor="\n];\n"
assert s.count(anchor)==1
qs=re.findall(r"^\['[a-z]{2}','(.*?)',",s,re.M)
for q in re.findall(r"^\['[a-z]{2}','(.*?)',",new,re.M):
    assert q not in qs, 'duplicate: '+q
s=s.replace(anchor,",\n"+new+anchor)
open(p,'w').write(s)
print('ok', len(re.findall(r"^\['[a-z]{2}',",s,re.M)))
