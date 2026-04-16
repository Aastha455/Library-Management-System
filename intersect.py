def interset (seq_1,seq_2):
    res=[]
    for x in seq_1:
        if x in seq_2:
            res.append (x)
    return res
if __name__ == '__main__':
    s1 = 'SPAM'
    s2 = 'SCAM'
    print (interset (s1,s2))
    