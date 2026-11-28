import hashlib

def hello():
  return 'Hello World DevSecOps!'

def hash_password(password):
  return hashlib.md5(password.encode()).hexdigest()

if __name__ == '__main__':
  print(hello())
