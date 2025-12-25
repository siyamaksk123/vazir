def vazir(n):

    def safe(r,c):
        for i in range(r):
            if b[i] == c or abs(b[i] - c) == abs(i - r):
                return 0
        return 1
    
    def result(r):
        if r == n:
            all.append(b[:])
            return
        for c in range(n):
            if safe(r,c):
                b[r] = c
                result(r + 1)
                b[r] = -1
    
    def symmetry(s):
        s1 = tuple(s)
        rs = []
        for i in range(n):
            rs.append(n - 1 - s[i])
        # s2 = tuple(rs)
        r90 = [-1]*n
        r180 = [-1]*n
        r270 = [-1]*n
        m1 = [-1]*n
        m2 = [-1]*n
        d1 = [-1]*n
        d2 = [-1]*n
        for i in range(n):
            r90[s[i]] = n - 1 - i
            r180[n - 1 - i] = n - 1 - s[i]
            r270[n - 1 - s[i]] = i
            m1[i] = n - 1 - s[i]
            m2[n - 1 - i] = s[i]
            d1[s[i]] = i
            d2[n - 1 - s[i]] = n - 1 - i
        return {s1,tuple(r90),tuple(r180),tuple(r270),
                tuple(m1),tuple(m2),tuple(d1),tuple(d2)}
    
    all = []
    b = [-1]*n
    result(0)
    
    seen = set()
    cnt = 0
    for s in all:
        t = tuple(s)
        if t not in seen:
            cnt += 1
            seen.update(symmetry(s))
    return cnt

print(f"unique solutions : {vazir(8)}")
