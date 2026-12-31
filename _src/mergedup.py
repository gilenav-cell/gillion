#!/usr/bin/env python3
# python3 mergedup.py <ds> "<keep display>" "<duplicate display>" : delete the duplicate line in the list's block and add its
# name and spellings as extra spellings of the kept line (aliascmp allows added spellings).
import sys,glob
ds,keep,dup=sys.argv[1:4]
for f in glob.glob('extra_topics*.py'):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        if f"'{ds}'" in l and '"""' in l and (l.startswith('simple') or l.startswith('_rare_turn')):
            e=next(k for k in range(i+1,len(L)) if L[k].startswith('"""'))
            ki=[k for k in range(i+1,e) if L[k].split('|')[0].strip()==keep]; di=[k for k in range(i+1,e) if L[k].split('|')[0].strip()==dup]
            if len(ki)!=1 or len(di)!=1: print('NOT FOUND',ds,keep,len(ki),dup,len(di)); sys.exit(1)
            have=[x.strip().lower() for x in L[ki[0]].split('|')]
            extra=[x.strip().lower() for x in L[di[0]].split('|') if x.strip().lower() not in have]
            L[ki[0]]=L[ki[0]]+''.join('|'+x for x in extra)
            del L[di[0]]; open(f,'w').write('\n'.join(L)); print('merged',ds,L[ki[0] if ki[0]<di[0] else ki[0]-1][:120]); sys.exit(0)
print('BLOCK NOT FOUND',ds); sys.exit(1)
