import glob
import sqlite3
import os
from flask import Flask, request
import json
import hashlib
import base64 
import hmac


app = Flask(__name__)
db_name = "project1.db"
sql_file = "project1.sql"
db_flag = False

def create_db():
	conn = sqlite3.connect(db_name)

	with open(sql_file, 'r') as sql_startup:
		init_db = sql_startup.read()
	cursor = conn.cursor()
	cursor.executescript(init_db)
	conn.commit()
	conn.close()
	global db_flag
	db_flag = True
	return conn

def get_db():
	if not db_flag:
		create_db()
	conn = sqlite3.connect(db_name)
	return conn


@app.route('/login', methods=(['POST']))
def login():
	Username = request.form['username']
	Password = request.form['password']
	conn = get_db()
	cursor = conn.cursor()
	
	cursor.execute("SELECT Salt FROM accounts WHERE Username = ?", (Username,))
	Salt = cursor.fetchone()
	if Salt is None:
		conn.close()
		return json.dumps({"status": 2, "jwt": "NULL"})
	Salt = Salt[0]
	
	Password = HashPassword(Password, Salt)
	cursor.execute("SELECT * FROM accounts WHERE Username = ? AND CurrentPassword = ?", (Username, Password))
	result = cursor.fetchone()
	conn.close()
	if result is None:
		return json.dumps({"status": 2, "jwt": "NULL"})
	
	
	return json.dumps({"status": 1, "jwt": NewJWT(Username)})



@app.route('/clear', methods=['GET'])
def clear(): 
	global db_flag
	if os.path.exists(db_name):
		os.remove(db_name)
	db_flag = False
	create_db()
	return "database cleared"

@app.route('/create_user', methods=['POST'])
def create_user():
	FirstName = request.form['first_name']
	LastName = request.form['last_name']
	Username = request.form['username']
	Email = request.form['email_address']
	Password = request.form['password']
	Salt = request.form['salt']
	
	conn = get_db()
	cursor = conn.cursor()

	cursor.execute("SELECT Username FROM accounts WHERE Username = ?", (Username,))
	UserExists = cursor.fetchone()
	if UserExists is not None:
		conn.close()
		return json.dumps({"status": 2, "pass_hash": "NULL"})


	cursor.execute("SELECT Email FROM accounts WHERE Email = ?", (Email,))
	EmailExists = cursor.fetchone()
	if EmailExists is not None:
		conn.close()
		return json.dumps({"status": 3, "pass_hash": "NULL"})
	
	if not ValidPassword(Password, Username, FirstName, LastName, Salt):
		conn.close()
		return json.dumps({"status": 4, "pass_hash": "NULL"})
	PasswordHash = HashPassword(Password, Salt)
	cursor.execute("INSERT INTO accounts (FirstName, LastName, Username, Email, CurrentPassword, Salt) VALUES (?, ?, ?, ?, ?, ?)", (FirstName, LastName, Username, Email, PasswordHash, Salt))
	UserID = cursor.lastrowid
	cursor.execute("INSERT INTO PastPasswords (UserID, Password) VALUES (?, ?)", (UserID, PasswordHash))
	conn.commit()
	conn.close()
	return json.dumps({"status": 1, "pass_hash": PasswordHash})

@app.route('/view', methods=['POST'])
def view():
	Token = request.form['jwt']
	if not CheckJWT(Token):
		return json.dumps({"status": 2, "data": "NULL"})
	conn = get_db()
	cursor = conn.cursor()
	Parts = Token.split(".")
	Decode = base64.urlsafe_b64decode(Parts[1]).decode()
	DPayload = json.loads(Decode)
	Username = DPayload["username"]

	cursor.execute("SELECT FirstName, LastName, Email FROM accounts WHERE Username = ?", (Username,))
	result = cursor.fetchone()
	conn.close()
	return json.dumps({"status": 1,"data": {
			"username": Username,
			"email_address": result[2],
			"first_name": result[0],
			"last_name": result[1]
		}
	})

@app.route('/update', methods=['POST']) 
def update():
	Token = request.form['jwt']

	if not CheckJWT(Token):
		return json.dumps({"status": 3})

	Parts = Token.split(".")
	Decode = base64.urlsafe_b64decode(Parts[1]).decode()
	DPayload = json.loads(Decode)
	Username = DPayload["username"]

	con = get_db()
	cursor = con.cursor()
	cursor.execute("SELECT ID, Salt, FirstName, LastName, CurrentPassword FROM accounts WHERE Username = ?",(Username,))
	Account = cursor.fetchone()
	if Account is None:
		con.close()
		return json.dumps({"status": 3})
	UserID = Account[0]
	Salt = Account[1]
	FirstName = Account[2]
	LastName = Account[3]
	CurrentPassword = Account[4]

	if 'new_username' in request.form:
		OldUsername = request.form['username']
		NewUsername = request.form['new_username']
		if OldUsername != Username:
			con.close()
			return json.dumps({"status": 3})
		cursor.execute('SELECT Username FROM accounts WHERE Username = ?', (NewUsername,))
		UserExists = cursor.fetchone()
		
		if UserExists is not None:
			con.close()
			return json.dumps({"status": 2})

		cursor.execute('UPDATE accounts SET Username = ? WHERE ID = ?', (request.form['new_username'],UserID))
		con.commit()
		con.close()
		return json.dumps({"status": 1})

	elif 'new_password' in request.form:
		NewPassword = request.form['new_password']
		OldPassword = request.form['password']

		OldPassHash = HashPassword(OldPassword, Salt)
		if OldPassHash != CurrentPassword:
			con.close()
			return json.dumps({"status": 2})
		if not ValidPassword(NewPassword, Username, FirstName, LastName, Salt):
			con.close()
			return json.dumps({"status": 2})
		NewPassHash = HashPassword(NewPassword, Salt)
		cursor.execute("INSERT INTO PastPasswords (UserID, Password) VALUES (?, ?)", (UserID, NewPassHash))
		cursor.execute("UPDATE accounts SET CurrentPassword = ? WHERE ID = ?", (NewPassHash, UserID))
		con.commit()
		con.close()
		return json.dumps({"status": 1})

	return json.dumps({"status": 2})

def ValidPassword (Password, Username, FirstName, LastName, Salt):
	if len(Password) < 8:
		return False
	if len(Password) >= 17:
			return False
	Upper = False
	Lower = False
	Number = False

	for i in Password:
		if i.isupper():
			Upper = True
		if i.islower():
			Lower = True
		if i.isdigit():
			Number = True


	if Lower == False:
		return False
	if Number == False:
		return False
	if Upper == False:
		return False
	
	if FirstName.lower() in Password.lower():
		return False
	if LastName.lower() in Password.lower():
		return False
	if Username.lower() in Password.lower():
		return False

	conn = get_db()
	cursor = conn.cursor()
	cursor.execute("SELECT Password FROM accounts INNER JOIN PastPasswords ON accounts.ID = PastPasswords.UserID WHERE Username = ? ",(Username,))
	PreviousPasswords = cursor.fetchall()
	conn.close()
	
	PasswordHash = HashPassword(Password, Salt)
	for i in PreviousPasswords:
		if PasswordHash == i[0]:
			return False
	
	return True

def HashPassword(Password, Salt):
	Passalt = Password + Salt
	Hashed = hashlib.sha256(Passalt.encode())
	
	return Hashed.hexdigest()


def NewJWT(Username):
    Header = {"alg": "HS256", "typ": "JWT"}
    Payload = {"username": Username, "access": "True"}
    HeaderJ = json.dumps(Header)
    PayloadJ = json.dumps(Payload)

    EncodedH = base64.urlsafe_b64encode(HeaderJ.encode('utf-8')).decode('utf-8')
    EncodedP = base64.urlsafe_b64encode(PayloadJ.encode('utf-8')).decode('utf-8')
    with open('key.txt', 'r') as file:
        key = file.read().strip()

    Message = EncodedH + "." + EncodedP
    Sig = hmac.new(key.encode('utf-8'), Message.encode('utf-8'), hashlib.sha256).hexdigest()
    Token = Message + "." + Sig
    return Token
	
		
def CheckJWT (Token):
	try:
		Parts = Token.split(".")
		if len(Parts) != 3:
			return False
		
		HeaderJ = Parts[0]
		PayloadJ = Parts[1]
		Sig = Parts[2]

		with open('key.txt', 'r') as file:
			key = file.read().strip()

		Message = HeaderJ + "." + PayloadJ
		ExpectedSig = hmac.new(key.encode(), Message.encode(), hashlib.sha256).hexdigest()
		if not hmac.compare_digest(Sig, ExpectedSig):
			return False

		Decode = base64.urlsafe_b64decode(PayloadJ).decode()
		DPayload = json.loads(Decode)
		if DPayload["access"] != "True":
			return False
		Username = DPayload["username"]
	except (ValueError, TypeError, KeyError):
		return False

	conn = get_db()
	try:
		cursor = conn.cursor()
		cursor.execute("SELECT ID FROM accounts WHERE Username = ?", (Username,))
		UserExists = cursor.fetchone()
	finally:
		conn.close()
	if UserExists is None:
		return False

	return True
