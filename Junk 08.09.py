gr = [[0, 0, 0, 1, 1, 1, 0, 0],
     [0, 0, 0, 0, 0, 0, 1, 1],
     [0, 0, 0, 1, 0, 0, 1, 1],
     [1, 0, 1, 0, 0, 0, 0, 0],
     [1, 0, 0, 0, 0, 1, 0, 1],
     [1, 0, 0, 0, 1, 0, 0, 0],
     [0, 1, 1, 0, 0, 0, 0, 0],
     [0, 1, 1, 0, 1, 0, 0, 0]]
l = ['AD', 'DF', 'FB', 'BE', 'EH', 'HC', 'CG', 'GA', 'BD', 'EG']
free = list(range(8)) + [-1]
for ai in range(8):
    a = free[ai]
    del free[ai]
    for bi in range(7):
        b = free[bi]
        del free[bi]
        for ci in range(6):
            c = free[ci]
            del free[ci]
            for di in range(5):
                d = free[di]
                del free[di]
                for ei in range(4):
                    e = free[ei]
                    del free[ei]
                    for fi in range(3):
                        f = free[fi]
                        del free[fi]
                        for gi in range(2):
                            g = free[gi]
                            del free[gi]
                            h = free[0]
                            good = True
                            s = [a, b, c, d, e, f, g, h]
                            for i in l:
                                if gr[s[ord(i[0]) - ord('A')]][s[ord(i[1]) - ord('A')]] == 0:
                                    good = False
                                    break
                            if good:
                                print(s)
                            free = free[:gi] + [g] + free[gi:]
                        free = free[:fi] + [f] + free[fi:]
                    free = free[:ei] + [e] + free[ei:]
                free = free[:di] + [d] + free[di:]
            free = free[:ci] + [c] + free[ci:]
        free = free[:bi] + [b] + free[bi:]
    free = free[:ai] + [a] + free[ai:]