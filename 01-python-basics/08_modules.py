# Importing from the standard library 
# Python comes with hundreds of ready-made modules, which are files of useful functions. 
# You load one with import:
import random 
import datetime

print(random.randint(1, 6))          # a random whole number from 1 to 6
print(random.choice(["red", "green", "blue"]))

today = datetime.date.today()
print("Today is", today)

# If you only need one or two things, you can import them directly and skip the module name:
from random import randint, choice

# Importing from your own files
# Any .py file you write is a module too. 
from helpers import clean, build_prompt

print(clean("   HELLO World  "))
print(build_prompt("Summarize this", "  The Meeting Is At 3PM  "))

# Naming rules for modules
## A module name can't start with a number
## Never name your file after a module you import. If you create random.py and write import random, Python finds your file first and everything breaks in confusing ways. This catches a lot of people, especially with a file named openai.py.


# Virtual environments and pip

## Python's standard library doesn't include an OpenAI or Claude client. You install those from the internet with pip, Python's package installer
## Before installing anything, you create a virtual environment, usually called a "venv."
### Why venv ? Without one, every package goes into a single shared Python installation on your computer. A venv is a private folder of packages for one project only. 

### Create a venv
python -m venv myenv

### Activate the venv
.\.venv\Scripts\Activate.ps1

### Install a package (requests)
pip install requests

### List installed packages
pip list

###  Recording what your project needs
pip freeze > requirements.txt