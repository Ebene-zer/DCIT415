# legacy_fees.py  –  DCIT 415 Assignment IV (do not change behaviour) 
def calc(s, m, l, h, sc): 
    # s=student type, m=payment method, l=level, h=hostel?, sc=scholarship % 
    t = 0 
    if s == "local": 
        t = 4500 
    elif s == "intl": 
        t = 4500 * 3.5 
    else: 
        t = 4500 
    if l == 400: 
        t = t + 500 
    if h == True: 
        t = t + 2200 
    if sc > 0: 
        t = t - (t * sc / 100)
    if m == "momo": 
        f = t * 0.01 
        if f > 50: f = 50 
        t = t + f 
    elif m == "card": 
        t = t + t * 0.025 
    elif m == "bank":
        t = t + 10 
    return round(t, 2)

