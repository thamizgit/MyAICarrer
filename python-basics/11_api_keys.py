# A key typed into your code can leak the moment you share or upload the file, and then anyone can run up your bill.
# The fix is an environment variable, a named value stored outside your code, which Python reads with os.environ

## Try it now in your terminal (PowerShell, venv active). This only lasts for that terminal window:
### $env:MY_TEST_KEY = "abc123"
### python -c "import os; print(os.environ['MY_TEST_KEY'])"
### python -c "import os; print(os.environ.get('NOT_SET', 'missing'))"
### python -c "import os; print(os.environ['NOT_SET'])"


## other approach is a .env file in your project folder
### You must also list .env in a file called .gitignore
### A package called python-dotenv loads the file for you

### Install the loader: pip install python-dotenv
### Create a file named .gitignore containing a single line: .env
### Create a file named .env containing a fake value for now: ANTHROPIC_API_KEY=fake-key-for-testing

import os
from dotenv import load_dotenv

load_dotenv()

key = os.environ["ANTHROPIC_API_KEY"]
print("KEY LOADED FROM .ENV:", len(key))