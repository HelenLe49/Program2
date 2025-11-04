#HELEN LE

#step 1
for x in range(10):
    print(x+1)

#step 2
sum_of_all = 0
counter = 1
while counter <= 100:
    sum_of_all = sum_of_all + counter
    counter = counter + 1

print("Sum of all numbers up to 100 is: " + str(sum_of_all))

#step 3
for i in range(0,21,2):
    print(i)

#step 4
for times_table in range (1,11):
    print("5 x " + str(times_table) + " = " + str(times_table * 5))

#step 5
reverse = 10
countdown = ""
while reverse > 0:
    if reverse == 1:
        countdown = countdown + str(reverse)
    else:
        countdown = countdown + str(reverse) + ","
    reverse = reverse - 1
    print(countdown)