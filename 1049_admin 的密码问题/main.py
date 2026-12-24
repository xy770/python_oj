import sys

n = int(input())
mod_pair = {'1':'@','0':'%','l':'L','O':'o'}
result = []
for i in range(n):
    name, pwd = input().split()
    mod = False
    for k, v in mod_pair.items():
        if k in pwd:
            mod = True
        pwd = pwd.replace(k, v)
    if mod:
        result.append(f'{name} {pwd}')
if len(result) == 0:
    if n == 1:
        print('There is 1 account and no account is modified')
    else:
        print(f'There are {n} accounts and no account is modified')
    sys.exit()
print(len(result))
print('\n'.join(result))
