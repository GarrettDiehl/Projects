import glob
import sqlite3
import os
from flask import Flask, request
import json
import hashlib
import base64 
import hmac


app = Flask(__name__)
db_name = "project2.db"
sql_file = "project2.sql"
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
	conn.execute("PRAGMA foreign_keys = ON")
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
	cursor.execute("SELECT Moderator FROM accounts WHERE Username = ? AND CurrentPassword = ?", (Username, Password))
	result = cursor.fetchone()
	conn.close()
	if result is None:
		return json.dumps({"status": 2, "jwt": "NULL"})
	
	Moderator = result[0]
	return json.dumps({"status": 1, "jwt": NewJWT(Username, Moderator)})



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
	Mod = int(request.form['moderator'].strip().lower() in ('true', '1'))
	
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
	
	if not ValidPassword(Password, Username, FirstName, LastName):
		conn.close()
		return json.dumps({"status": 4, "pass_hash": "NULL"})
	PasswordHash = HashPassword(Password, Salt)
	cursor.execute("INSERT INTO accounts (FirstName, LastName, Username, Email, CurrentPassword, Salt, Moderator) VALUES (?, ?, ?, ?, ?, ?, ?)", (FirstName, LastName, Username, Email, PasswordHash, Salt, Mod))
	##UserID = cursor.lastrowid
	##cursor.execute("INSERT INTO PastPasswords (UserID, Password) VALUES (?, ?)", (UserID, PasswordHash))
	conn.commit()
	conn.close()
	return json.dumps({"status": 1, "pass_hash": PasswordHash})



@app.route('/create_post', methods=['POST'])
def create_post():
	Token = request.headers.get('Authorization','')
	if not CheckJWT(Token):
		return json.dumps({"status": 2})
	Payload = json.loads(base64.urlsafe_b64decode(Token.split('.')[1]))
	Username = Payload["username"]
	Title = request.form['title']
	Body = request.form['body']
	PostID = request.form['post_id']
	Tags = request.form.get('tags')

	CurrentTags = None
	if Tags is not None:
		CurrentTags = json.dumps(list(json.loads(Tags).values()))
	conn = get_db()
	try:
		cursor = conn.execute("SELECT ID FROM accounts WHERE Username = ?", (Username,))
		Account = cursor.fetchone()
		if Account is None:
			return json.dumps({"status": 2})

		conn.execute("INSERT INTO Posts (PostID, OwnerID, Title, Body, Tags)VALUES (?, ?, ?, ?, ?)",(PostID, Account[0], Title, Body, CurrentTags),)
		conn.commit()
		return json.dumps({"status": 1})
	finally:
		conn.close()

@app.route('/view_post/<int:PostID>', methods=['GET'])
def view_post(PostID):
	Token = request.headers.get('Authorization','')
	if not CheckJWT(Token):
		return json.dumps({"status": 2, "data": "NULL"})
	Payload = json.loads(base64.urlsafe_b64decode(Token.split('.')[1]))
	Username = Payload["username"]
	conn = get_db()
	cursor = conn.cursor()
	try:
		cursor.execute("SELECT OwnerID, Title, Body, Tags FROM Posts WHERE PostID = ?", (PostID,))
		Post = cursor.fetchone()
		if Post == None:
			return json.dumps({"status": 2, "data":"NULL"})
		OwnerID = Post[0]

		cursor.execute("SELECT ID FROM accounts WHERE Username = ?", (Username,))
		Account = cursor.fetchone()
		if Account is None:
			return json.dumps({"status": 2, "data":"NULL"})
		RequestorID = Account[0]

		if RequestorID != OwnerID:
			cursor.execute("SELECT FollowerID FROM Follows WHERE FollowerID = ? AND FollowedID = ?", (RequestorID, OwnerID))
			if cursor.fetchone() == None:
				return json.dumps({"status": 2, "data":"NULL"})

		Data = {}
		if request.args.get('title','').lower() == 'true':
			Data['title'] = Post[1]
		if request.args.get('body','').lower() == 'true':
			Data['body'] = Post[2]
		if request.args.get('tags','').lower() == 'true':
			Tags = Post[3]
			if Tags is None:
				Data['tags'] = []
			else:
				Data['tags'] = json.loads(Tags)
		

		if request.args.get('owner','').lower() == 'true':
			cursor.execute("SELECT Username FROM accounts WHERE ID = ?", (OwnerID,))
			Owner = cursor.fetchone()
			Data['owner'] = Owner[0]

		if request.args.get('likes','').lower() == 'true':
				cursor.execute("SELECT COUNT(*) FROM Likes WHERE PostID = ?", (PostID,))
				likes = cursor.fetchone()
				Data['likes'] = str(likes[0])
		return json.dumps({"status": 1, "data": Data})
	finally:
		conn.close()

@app.route('/follow', methods=['POST'])
def follow():
	Token = request.headers.get('Authorization','')
	if not CheckJWT(Token):
		return json.dumps({"status": 2})
	Payload = json.loads(base64.urlsafe_b64decode(Token.split('.')[1]))
	FollowerUsername = Payload["username"]
	FollowedUsername = request.form['username']
	conn = get_db()

	try:
		cursor = conn.cursor()
		cursor.execute("SELECT ID FROM accounts WHERE Username = ?", (FollowerUsername,))
		FollowerID = cursor.fetchone()
		if FollowerID is None:
			return json.dumps({"status": 2})
		FollowerID = FollowerID[0]

		cursor.execute("SELECT ID FROM accounts WHERE Username = ?", (FollowedUsername,))
		FollowedID = cursor.fetchone()
		if FollowedID is None:
			return json.dumps({"status": 2})
		FollowedID = FollowedID[0]

		cursor.execute("INSERT INTO Follows (FollowerID, FollowedID) VALUES (?, ?)", (FollowerID, FollowedID))
		conn.commit()
		return json.dumps({"status": 1})
	finally:
		conn.close()

@app.route('/like', methods=['POST'])
def like():
	Token = request.headers.get('Authorization','')
	if not CheckJWT(Token):
		return json.dumps({"status": 2})
	Payload = json.loads(base64.urlsafe_b64decode(Token.split('.')[1]))
	Username = Payload["username"]
	PostID = request.form['post_id']
	conn = get_db()
	cursor = conn.cursor()
	try:
		cursor.execute("SELECT ID FROM accounts WHERE Username = ?", (Username,))
		UserID = cursor.fetchone()
		if UserID is None:
			return json.dumps({"status": 2})
		UserID = UserID[0]

		cursor.execute("SELECT OwnerID FROM Posts WHERE PostID = ?", (PostID,))
		Post = cursor.fetchone()
		if Post is None:
			return json.dumps({"status": 2})
		OwnerID = Post[0]
		cursor.execute("SELECT FollowerID FROM Follows WHERE FollowerID = ? AND FollowedID = ?", (UserID, OwnerID))
		if cursor.fetchone() is None:
			return json.dumps({"status": 2})
		cursor.execute("INSERT INTO Likes (UserID, PostID) VALUES (?, ?)", (UserID, PostID))
		conn.commit()
		return json.dumps({"status": 1})
	finally:
		conn.close()

@app.route('/search', methods=['GET'])
def search():
	Token = request.headers.get('Authorization','')
	if not CheckJWT(Token):
		return json.dumps({"status": 2})
	Payload = json.loads(base64.urlsafe_b64decode(Token.split('.')[1]))
	Username = Payload["username"]
	Feed = request.args.get('feed','').lower() == 'true'
	STag = request.args.get('tag','')
	conn = get_db()
	cursor = conn.cursor()
	
	try:
		cursor.execute("SELECT ID FROM accounts WHERE Username = ?", (Username,))
		User = cursor.fetchone()
		if User is None:
			return json.dumps({"status": 2, "data": "NULL"})
		UserID = User[0]
		
		Search = """ SELECT Posts.PostID, Posts.Title, Posts.Body, Posts.Tags, Posts.OwnerID FROM Posts JOIN Follows ON 
			Posts.OwnerID = Follows.FollowedID WHERE Follows.FollowerID = ? ORDER BY Posts.ID DESC"""
		if Feed:
			Search += " LIMIT 5"

		cursor.execute(Search, (UserID,))
		Posts = cursor.fetchall()
		data = {}
		for i in Posts:
			PostID = i[0]
			Title = i[1]
			Body = i[2]
			Tags = i[3]
			if Tags is None:
				Tags = []
			else:
				Tags = json.loads(Tags)
			if not Feed and STag not in Tags:
				continue
			OwnerID = i[4]
		
			cursor.execute("SELECT Username FROM accounts WHERE ID = ?", (OwnerID,))
			Owner = cursor.fetchone()
			cursor.execute("SELECT COUNT(*) FROM Likes WHERE PostID = ?", (PostID,))
			Likes = cursor.fetchone()


			data[str(PostID)] = { 
			          "title": Title,
			          "body": Body,
			          "tags": Tags,
			          "owner": Owner[0],
			          "likes": str(Likes[0])}
		return json.dumps({"status": 1, "data": data})	
	finally:
		conn.close()


@app.route('/delete', methods=['POST'])
def delete():
	Token = request.headers.get('Authorization','')
	if not CheckJWT(Token):
		return json.dumps({"status": 2})
	Payload = json.loads(base64.urlsafe_b64decode(Token.split('.')[1]))
	Username = Payload["username"]
	conn = get_db()
	cursor = conn.cursor()
	PostID = request.form.get('post_id')
	DeleteUsername = request.form.get('username')

	try:
		cursor.execute("SELECT ID, Moderator FROM accounts WHERE Username = ?", (Username,))
		Account = cursor.fetchone()
		if Account is None:
			return json.dumps({"status": 2})

		UserID = Account[0]
		Mod = Account[1]
		if PostID is not None:
			cursor.execute("SELECT OwnerID FROM Posts WHERE PostID = ?", (PostID,))
			Post = cursor.fetchone()
			if Post is None:
				return json.dumps({"status": 2})

			OwnerID = Post[0]
			if UserID != OwnerID and Mod != 1:
				return json.dumps({"status": 2})
			cursor.execute("DELETE FROM Likes WHERE PostID = ?", (PostID,))
			cursor.execute("DELETE FROM Posts WHERE PostID = ?", (PostID,))
		elif DeleteUsername == Username:
			cursor.execute("DELETE FROM Likes WHERE UserID = ? OR PostID IN (SELECT PostID FROM Posts WHERE OwnerID = ?)", (UserID, UserID))
			cursor.execute("DELETE FROM Posts WHERE OwnerID = ?", (UserID,))
			cursor.execute("DELETE FROM Follows WHERE FollowerID = ? OR FollowedID = ?", (UserID, UserID))
			cursor.execute("DELETE FROM accounts WHERE ID = ?", (UserID,))
		else:
			return json.dumps({"status": 2})
		conn.commit()
		return json.dumps({"status": 1})
	finally:
		conn.close()






def ValidPassword (Password, Username, FirstName, LastName):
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
	
	
	return True

def HashPassword(Password, Salt):
	Passalt = Password + Salt
	Hashed = hashlib.sha256(Passalt.encode())
	
	return Hashed.hexdigest()


def NewJWT(Username, Moderator):
	Header = {"alg": "HS256", "typ": "JWT"}
	Payload = {"username": Username, "access": "True"}
	if Moderator == 1:
		Payload["moderator"] = "True"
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
