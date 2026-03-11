#!/usr/bin/env python3
"""tree_simple - Simple directory tree. Zero deps."""
import sys,os
def tree(path,prefix='',depth=3,level=0):
    if level>=depth:return
    try:entries=sorted(os.listdir(path))
    except:return
    dirs=[e for e in entries if os.path.isdir(os.path.join(path,e)) and not e.startswith('.')]
    files=[e for e in entries if not os.path.isdir(os.path.join(path,e)) and not e.startswith('.')]
    items=dirs+files
    for i,name in enumerate(items):
        last=i==len(items)-1;conn='└── ' if last else '├── '
        full=os.path.join(path,name);isdir=os.path.isdir(full)
        print(f'{prefix}{conn}{name}{"/ " if isdir else ""}')
        if isdir:tree(full,prefix+('    ' if last else '│   '),depth,level+1)
def main():
    path=sys.argv[1] if len(sys.argv)>1 else '.'
    depth=int(sys.argv[2]) if len(sys.argv)>2 else 3
    print(path);tree(path,depth=depth)
if __name__=='__main__':main()
