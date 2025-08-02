from main import *
try:
	print('Admin login portal')
	u=input('Enter user name:')
	p=input('Enter password:')
	res=check(u,p)
	if res:
		menu()
	else:
		print('user name / password is wrong...')

except Exception as e:
	print(f'Error {e}')