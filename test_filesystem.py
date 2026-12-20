from tools.filesystem import read_file, search_files

print("READ FILE:")
print(read_file("sample.txt")) 


#search a file 
print("search files:")
print(search_files("sample"))

#try accessing a fie outside the workspace
print("security test:")
print(read_file("../.env"))

