from sys import argv
from os.path import exists

script, from_file, to_file = argv
#são tres argumentos
print(f"Copying from {from_file} to {to_file}")

#poderíamos fazer esses dois com uma linha, como?
in_file = open(from_file) #in_file vai ter o abri from file dentro
indata = in_file.read() # in data é leitura do in_file

print(f"The input file is {len(indata)} bytes long")

print(f"Does the output file exist? {exists (to_file)}")
print("Ready, hit RETURN to continue, CTRL-C to abort.")
input()

out_file = open(to_file, 'w')
out_file.write(indata)

print("Alright, all done")

out_file.close()
in_file.close()

