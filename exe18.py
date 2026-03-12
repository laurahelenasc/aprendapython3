#essa aqui é como seus scripts com argv
def print_two(*args):
	arg1, arg2 = args
	print(f"arg1: {arg1}, arg2: {arg2}")
#ok, aqueles *args é desnecessário, podemos simplesmente fazer isso
def print_two_again(arg1, arg2):
	print(f"arg1: {arg1}, arg2: {arg2}")
#essa receve apenas um argumento
def print_one(arg1):
	print(f"arg1: {arg1}")
#essa não receve argumento nenhum 
def print_none():
	print("I got nothin'.")

print_two("Laura", "Helena")
print_two_again ("Laura", "Helena")
print_one("First!")
print_none()

