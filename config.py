import os
from dotenv import load_dotenv

load_dotenv()


SECRET_KEY = os.environ["SECRET_KEY"]



# API Authentication Configuration #

Authorization_key = os.environ["Authorization_key"]
Scope=os.environ["Scope"]
Client_ID = os.environ["Client_ID"]