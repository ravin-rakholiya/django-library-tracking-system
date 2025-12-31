from random import *

def generate_random_numbers():
	random_numbers = []
	
	for i in range(0, 10):
		randomInt = randrange(0, 20)
		random_numbers.append(randomInt)
		
	print("random numbers from 1 to 20")
	for i in random_numbers:
		print(i)

	number_below_10_result = [i for i in random_numbers if i<10]
	print("number below 10 result with list Comprehension")
	for i in number_below_10_result:
		print(i)

	print("number below 10 result with filter")
	number_below_10_result_filter = list(filter(lambda x: x<10, random_numbers))
	for i in number_below_10_result_filter:
		print(i)
