
import re
def check_js(src):
    stack=[];i=0;n=len(src);line=1;prev='';errs=[]
    pairs={')':'(',']':'[','}':'{'}
    while i<n:
        c=src[i]
        if c=='\n': line+=1;i+=1;continue
        if c=='/' and i+1<n and src[i+1]=='/':
            j=src.find('\n',i);i=n if j<0 else j;continue
        if c=='/' and i+1<n and src[i+1]=='*':
            j=src.find('*/',i+2);end=n if j<0 else j;line+=src.count('\n',i,end);i=n if j<0 else j+2;continue
        if c=='"' or c=="'":
            q=c;i+=1
            while i<n:
                if src[i]=='\\': i+=2;continue
                if src[i]==q: break
                if src[i]=='\n': errs.append((line,'newline in string'));break
                i+=1
            i+=1;prev='x';continue
        if c=='`':
            i+=1;depth=0
            while i<n:
                ch=src[i]
                if ch=='\\': i+=2;continue
                if ch=='\n': line+=1
                if ch=='`' and depth==0: break
                if ch=='$' and i+1<n and src[i+1]=='{': depth+=1;i+=2;continue
                if ch=='}' and depth>0: depth-=1
                i+=1
            i+=1;prev='x';continue
        if c=='/' and prev in '=([{,;:!&|?+-*%<>~^':
            i+=1;inclass=False
            while i<n:
                ch=src[i]
                if ch=='\\': i+=2;continue
                if ch=='[': inclass=True
                elif ch==']': inclass=False
                elif ch=='/' and not inclass: break
                elif ch=='\n': errs.append((line,'newline in regex'));break
                i+=1
            i+=1
            while i<n and src[i].isalpha(): i+=1
            prev='x';continue
        if c in '([{': stack.append((c,line));prev=c;i+=1;continue
        if c in ')]}':
            if not stack or stack[-1][0]!=pairs[c]: errs.append((line,'mismatch '+c))
            else: stack.pop()
            prev=c;i+=1;continue
        if not c.isspace(): prev=c
        i+=1
    for t,l in stack: errs.append((l,'unclosed '+t))
    return errs
def check_html(html):
    out=[]
    for m in re.finditer(r'<script([^>]*)>(.*?)</script>',html,re.S):
        attrs,body=m.group(1),m.group(2)
        if 'src=' in attrs or 'importmap' in attrs: continue
        e=check_js(body)
        if e: out.append((attrs.strip() or 'classic', e[:8]))
    return out
