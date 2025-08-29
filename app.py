it=[1,4,11,13,7,15,1,0,8,9,12,14]
largest=0
second_largest=0
for i in it:
    if i>largest:
        second_largest=largest
        largest=i
    elif i<largest and i>second_largest:
        second_largest=i
  
    print("this is prev",second_largest)
    print("this is max",largest)

print("second largest",second_largest)
print("this is largest",largest)
