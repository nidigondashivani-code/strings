#Using len() function
s="10kcoders"
print(len(s))

#strip()
s=" Learning Python is very easy "
print(s.strip())
print(s.lstrip())
print(s.rstrip())

s="***Python***"
print(s.strip("*"))

s="Learning Python is very easy"
print(s.find("Java"))

print(s.index("Java"))

s="Python is easy, Python is powerful"

last_index=s.rfind("Python")
print(last_index)

last_index2=s.rindex("Python")
print(last_index2)

s="Python python PyThon"
print(s.count("Python"))

print(s.count("Python",0,25))

s="Python is easy. Python is powerful"
print(s.replace("Python","Java"))

s="Python is easy. Python is powerful. Python is popular."
print(s.replace("Python","Java",2))


s="Python is very easy"
print(s.split())

s="Python,Java,C++,JavaScript"
print(s.split(","))