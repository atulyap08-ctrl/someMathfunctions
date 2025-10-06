def get_descender(a, b, c):
	g = 0
	gtwo = 0
	gthree = 0
	arr = []

	if (a > b and a > c):
		g = a
		if (b > c):
			gtwo = b
			gthree = c
		else:
			gtwo = c
			gthree = b
	elif (b > a and b > c):
		g = b
		if (a > c):
			gtwo = a
			gthree = c
		else:
			gtwo = c
			gthree = a
	elif (c > a and c > b):
		g = c
		if (a > b):
			gtwo = a
			gthree = b
		else:
			gtwo = b
			gthree = a

	arr.insert(0, g)
	arr.insert(1, gtwo)
	arr.insert(2, gthree)
	return arr


def HCF():
	HCF = 0
	LCM = 0
	false_order = False
	calculateLCM = False
	print("Welcome to Happi HCF \n")
	print("""
          ____________RULES AND INSTRUCTIONS____________
          1.There are no rules :)
          \n
          """)
	while True:
		start = input("type 'go' to continue, type 'bye' to end Happi HCF \n")
		if (start == 'go'):
			false_order = False
			try:
				a = float(input("Enter a number (a): \n"))
				b = float(input("Enter another number (b): \n"))
				c = float(input("Enter another number (c): \n"))
				if ((a == 0) or (b == 0) or (c == 0)):
					calculateLCM = True
			except:
				ValueError, UnboundLocalError

				a, b, c = 0
				false_order = True
				print("Try again. (enter proper numbers not letters or spaces) \n")

			order = get_descender(a, b, c)
			dividend = order[0]
			divisor = order[1]

			while True:
				if false_order != True:
					remainder = dividend % divisor
					if remainder > 0:
						dividend = divisor
						divisor = remainder
					else:
						HCFone = divisor
						dividend = order[2]
						divisor = HCFone
						remainder = dividend % divisor
						if remainder == 0:
							HCF = divisor
							print(f"HCF({a}, {b}, {c}) = {HCF}")
							if calculateLCM:
								if a == 0:
									LCM = b * c / HCF
								elif b == 0:
									LCM = a * c / HCF
								elif c == 0:
									LCM = a * b / HCF
								print(f"LCM({a}, {b}, {c}) = {LCM}")
							break
				else:
					print("ERROR \n")
					break
		elif start == 'bye':
			print("Terminating Program.........")
			break


HCF()
