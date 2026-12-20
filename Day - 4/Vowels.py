def cnt_vow(str):
    cnt=0
    for i in range(len(str)):
        st="aeiou"
        if str[i] in st:
            cnt+=1

    return cnt

Str = input("Enter String:").lower()
print(cnt_vow(Str))