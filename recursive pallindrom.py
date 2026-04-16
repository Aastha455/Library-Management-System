def is_palindrom(s):
    if len(s)<=1:
        return True
    elif s[0]!= s[len(s)-1]:
        return False
    else:
        return is_palindrom(s[1:len(s)-1])
# print('is aba a pallindron?',is_palindrom('aba'))