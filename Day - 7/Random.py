import random

num = random.random()
print(num)

#random choice from list
lt=["red","green","blue","orange","yellow"]
print(random.choice(lt))

#Shuffle a list
nums = [1,2,3,4,5]
random.shuffle(nums)
print(nums)