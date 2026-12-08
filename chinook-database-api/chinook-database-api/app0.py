import sqlite3
import os
from flask import Flask, request

app = Flask(__name__)
db_name = "chinook.db"
sql_file = "Chinook_Sqlite.sql"
db_flag = False

def create_db():
    conn = sqlite3.connect(db_name)
    
    with open(sql_file, 'r', encoding ='utf-8') as sql_startup:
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

@app.route('/', methods=(['GET']))
def index():
	conn = get_db()
	cursor = conn.cursor()
	cursor.execute("SELECT * FROM Artist LIMIT 5;")
	result = cursor.fetchall()
	conn.close()

	return result

@app.route('/lab_2', methods = (['GET']))
def lab_2():
	conn = get_db()
	cursor = conn.cursor()
	cursor.execute("""SELECT Customer.FirstName, Customer.LastName, Invoice.InvoiceId, Invoice.InvoiceDate, 
		Invoice.BillingCountry FROM Customer JOIN Invoice ON Customer.CustomerId = Invoice.CustomerId 
		WHERE Customer.Country = ? ORDER BY Customer.FirstName, Invoice.InvoiceId""",("Brazil",))
	result = cursor.fetchall()
	conn.close()

	dict = {}
	number = 1
	for r in result:
		dict[str(number)] = {
			"FirstName": r[0],
			"LastName": r[1],
			"InvoiceId": str(r[2]),
			"InvoiceDate": r[3],
			"BillingCountry": r[4]
		}
		number +=1

	return dict


@app.route('/lab_3', methods=(['GET']))
def lab_3():
	conn = get_db()
	cursor = conn.cursor()
	cursor.execute("""SELECT Employee.FirstName, COUNT(Customer.CustomerId) AS NumCustomers FROM Employee JOIN Customer 
		ON Employee.EmployeeId = Customer.SupportRepID GROUP BY Employee.EmployeeID ORDER BY NumCustomers""")
	result = cursor.fetchall()
	conn.close()

	dict = {}
	number = 1
	for r in result:
		dict[str(number)] = {
			"FirstName": str(r[0]),
			"NumCustomers": str(r[1])
		}
		number +=1
	return dict