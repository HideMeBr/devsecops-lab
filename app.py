import hashlib
import sqlite3

AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"

def hello():
  return 'Hello World DevSecOps!'

def hash_password(password):
  return hashlib.md5(password.encode()).hexdigest()

def get_user(username):
  conn = sqlite3.connect(":memory:")
  query = f"Select * from users WHERE username = '{username}'"
  cursor = conn.cursor()
  cursor.execute(query)
  return cursor.fetchall()

if __name__ == '__main__':
  print(hello())
