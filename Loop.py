#5. Sum of n Natural Numbers
#Question: Write a program to calculate the sum of first n natural numbers. Explanation: Use formula or loop to sum from 1 to n. - Input: n = 5 - Output: 15
n = int(input("Enter n: "))
total_sum=0
i=1
while i<=n:
    total_sum+=i
    i-=1
    print(total_sum)