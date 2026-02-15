s = "vaishnavi"

 # 1)Positive Index + Positive Index

print(s[0:3])   #vai
print(s[1:4])   #ais
print(s[2:6])   #ishn
print(s[3:8])   #shnav
print(s[4:9])   #hnavi

# 2)Negative Index + Negative Index
print(s[-9:-6]) #vai
print(s[-8:-4]) #aish
print(s[-7:-3]) #ishna
print(s[-6:-2]) #shnav
print(s[-5:-1]) #hnavi

# 3)Positive Index + Negative Index

print(s[0:-1]) #vaishnav
print(s[1:-1]) #aishnav
print(s[2:-2]) #ishna
print(s[3:-3]) #shn
print(s[4:-1]) #hnav

# 4)Negative Index+ Positive Index

print(s[-9:5]) # vaish
print(s[-8:6]) # aishn
print(s[-7:7]) # ishna
print(s[-6:8]) # shnav
print(s[-5:9]) # hnavi

# 5) Positive Step Size(1,2,3,4,5)
print(s[0:9:1]) #vaishnavi
print(s[0:9:2]) #vihai
print(s[0:9:3]) # vsn
print(s[0:9:4]) #vha
print(s[0:9:5]) #vn

# 6) Negative Step Size(-1,-2,-3,-4,-5)
print(s[: :-1]) #ivanhsiav
print(s[: :-2]) #iahiv
print(s[: :-3]) #ini
print(s[: :-4]) #ihv
print(s[: :-5]) #is
