# modules file :- contain file and code written by us
# importing file :- we can use the code written in the file
#pip install <module name> :- to install module from internet
# import <module name> :- to import module in our code for example flask, django , there are many modules available on internet
# here we install a module named pyjokes :- pip install pyjokes

import pyjokes
joke = pyjokes.get_joke() #here the module pyjokes has a function get_joke() which fetches a random joke from the internet
print(joke)  #this print random joke
#print("printing joke using module pyjokes")
# we can also import specific function from the module
#multiplwline comments """"""""
"""so thankes to the module pyjokes we can print joke in multiple lines"""
# we have tow types of modules
# 1. built-in module :- which are already present in python for example math, random, datetime etc.
# 2. third party module :- which are not present in python but are available on internet for example pyjokes, flask, django etc.
#repl it is read evaluate print loop :- it is an interactive programming environment that takes single user inputs, executes them, and returns the result
