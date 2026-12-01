import re
def quotes(l):
    l=quotes0(l)
    if '"' not in l: return l
    o=False;r=[];i=0
    while i<len(l):
        if l.startswith('’’',i): o=True;r.append('’’');i+=2
        elif l.startswith('‘‘',i): o=False;r.append('‘‘');i+=2
        elif l[i]=='"': r.append('‘‘' if o else '’’');o=not o;i+=1
        else: r.append(l[i]);i+=1
    return ''.join(r)
def quotes0(l):
    l=re.sub(r'[”“]([^”“\n]*)[”“]',lambda m:'’’'+m.group(1)+'‘‘',l)
    if '’’' in l or '‘‘' in l: return re.sub(r'"([^"]*)"',lambda m:'’'+m.group(1)+'‘',l)
    n=l.count('"')
    if not n: return l
    if n%2==0: return re.sub(r'"([^"]*)"',lambda m:'’’'+m.group(1)+'‘‘',l)
    if l.startswith('"'): return '’’'+re.sub(r'"([^"]*)"',lambda m:'’'+m.group(1)+'‘',l[1:])
    if l.rstrip('()0123456789 ').endswith('"'):
        i=l.rindex('"');return re.sub(r'"([^"]*)"',lambda m:'’'+m.group(1)+'‘',l[:i])+'‘‘'+l[i+1:]
    return l.replace('"','‘‘')
