import random, sys, os
c='<'
def R():
    return range(ord('A'), ord('Z')+1)
def r():
    return range(ord('a'), ord('z')+1)
def m():
    s=list(R())
    random.shuffle(s)
    print(f"""{c}!DOCTYPE html>
{c}html>
    {c}head>
        {c}title>Name?{c}/title>
    {c}/head>
    {c}body>
        {c}div>
            {c}b>What is your name?{c}/b>
        {c}/div>
        {c}div>""")
    for l in R():
        l=chr(l)
        ll=chr(s.pop())
        print(f'            {c}a href="{l}/ScaryCode.html" title={l}>{ll}{c}/a>')
    print(f"""        {c}/div>
    {c}/body>
{c}/html>""")
def mm(n):
    s=list(r())
    random.shuffle(s)
    print(f"""{c}!DOCTYPE html>
{c}html>
    {c}head>
        {c}title>Name?{c}/title>
    {c}/head>
    {c}body>
        {c}div>""")
    for l in r():
        l=chr(l)
        ll=chr(s.pop())
        print(f'            {c}a href="{l}/ScaryCode.html" title={l}>{ll}{c}/a>')
    print(f"""        {c}/div>
    {c}/body>
{c}/html>""")
def mmm(n):
    print(f"""{c}!DOCTYPE html>
{c}html>
    {c}head>
        {c}title>Hello, {n}!{c}/title>
    {c}/head>
    {c}body>
        {c}div>
            {c}b>Hello, {n}!{c}/b>
        {c}/div>
    {c}/body>
{c}/html>""")
def mr(d, n):
    l=len(n)
    if d > l:
        os.makedirs("/".join(n), exist_ok=True)
        with open("/".join(n)+"/ScaryCode.html", "w", encoding="utf-8") as sys.stdout:
            mm(n)
        for l in r():
            mr(d, n+chr(l))
    elif d == l:
        os.makedirs("/".join(n), exist_ok=True)
        with open("/".join(n)+"/ScaryCode.html", "w", encoding="utf-8") as sys.stdout:
            mmm(n)
with open("ScaryCode.html", "w", encoding="utf-8") as sys.stdout:
    m()
[mr(3, chr(l)) for l in R()]
