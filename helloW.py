msg = """The world is beautiful.
And I am learning python"""
print(msg)
print(len(msg))
print(msg[0])
print(msg[4: 20])
print(msg.upper())
print(msg.count("a"))
print(msg.find("p"))

new_msg = msg.replace("python", "Java")
print(new_msg)

# string concatation

greeting = "Hello"
name = "john"
message = greeting + ", " + name
new_message = "{}, {}. Welcome to Python.".format(greeting, name)
#f string
new_message1 = f"{greeting}, {name}. Welcome to Python."



print(message )
print(new_message)
print(new_message1)
print(dir(name)) #every functions that can be applied to the name string
print(help(str)) # what can all the functions do. All details are here.


