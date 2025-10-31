
############################# This is sample Code##################################
while True:
	print('select your Target')
	print('1. 185.120.108.55')
	print('0. exit')
	print('--------------------')
	while True:
		userinput = int(input(' ------ > ').strip())
		if userinput == 0:
			print('hello team !')
			exit()
		elif userinput == 1:
			TargetURL = "http://185.120.108.55/xyz/shell.php"
			break
		else:
			print('wrong input')

############################# This is sample Code##################################
