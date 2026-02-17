from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)
DB_PATH = 'database.db'

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS accounts (id INTEGER PRIMARY KEY AUTOINCREMENT, holder_name TEXT, balance REAL)')
    cursor.execute('CREATE TABLE IF NOT EXISTS transactions (id INTEGER PRIMARY KEY AUTOINCREMENT, account_id INTEGER, type TEXT, amount REAL, date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_data')
def get_data():
    conn = get_db()
    cursor = conn.cursor()
    transactions = cursor.execute("SELECT * FROM transactions ORDER BY date DESC LIMIT 6").fetchall()
    return jsonify({"transactions": [dict(t) for t in transactions]})

@app.route('/check_balance/<int:acc_id>')
def check_balance(acc_id):
    conn = get_db()
    acc = conn.execute("SELECT holder_name, balance FROM accounts WHERE id = ?", (acc_id,)).fetchone()
    if acc:
        return jsonify({"success": True, "name": acc['holder_name'], "balance": acc['balance']})
    return jsonify({"success": False, "message": "Account not found"})

@app.route('/create_account', methods=['POST'])
def create_account():
    data = request.json
    conn = get_db()
    conn.execute("INSERT INTO accounts (holder_name, balance) VALUES (?, ?)", (data['name'], data['balance']))
    conn.commit()
    return jsonify({"message": "Success"})

@app.route('/delete_account/<int:acc_id>', methods=['DELETE'])
def delete_account(acc_id):
    conn = get_db()
    cursor = conn.cursor()
    acc = cursor.execute("SELECT balance FROM accounts WHERE id = ?", (acc_id,)).fetchone()
    
    if not acc:
        return jsonify({"success": False, "message": "Account ID not found!"}), 404
    
    if acc['balance'] > 0:
        return jsonify({"success": False, "message": f"Cannot delete! Account has ₹{acc['balance']}. Please withdraw all funds first."}), 400
    
    cursor.execute("DELETE FROM transactions WHERE account_id = ?", (acc_id,))
    cursor.execute("DELETE FROM accounts WHERE id = ?", (acc_id,))
    conn.commit()
    return jsonify({"success": True, "message": "Account closed successfully."})

@app.route('/transaction', methods=['POST'])
def transaction():
    data = request.json
    acc_id, amount, t_type = data['id'], float(data['amount']), data['type']
    conn = get_db()
    cursor = conn.cursor()
    acc = cursor.execute("SELECT balance FROM accounts WHERE id = ?", (acc_id,)).fetchone()
    if not acc: return jsonify({"error": "Not found"}), 404
    
    if t_type == 'Withdraw' and acc['balance'] < amount:
        return jsonify({"error": "Insufficient balance"}), 400

    new_bal = acc['balance'] - amount if t_type == 'Withdraw' else acc['balance'] + amount
    cursor.execute("UPDATE accounts SET balance = ? WHERE id = ?", (new_bal, acc_id))
    cursor.execute("INSERT INTO transactions (account_id, type, amount) VALUES (?, ?, ?)", (acc_id, t_type, amount))
    conn.commit()
    return jsonify({"status": "Success"})

if __name__ == '__main__':
    app.run(debug=True)