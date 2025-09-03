import os
os.environ["OPENAI_API_KEY"] = "my.openai-key"  # <-- Replace with your actual key

# Suppress warnings
def warn(*args, **kwargs):
    pass
import warnings
warnings.warn = warn
warnings.filterwarnings('ignore')

# Server connection information (check MySQL settings)
mysql_username = 'my-username'  
mysql_password = 'my-password'
mysql_host = 'localhost'
mysql_port = '3308'
database_name = 'chinook'