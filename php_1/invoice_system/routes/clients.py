from flask import Blueprint, jsonify
from config import get_connection

clients_bp = Blueprint('clients', __name__)

@clients_bp.route('/clients', methods=['GET'])
def get_clients():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT client_id, client_name, email, phone, address FROM Clients")
    rows = cursor.fetchall()
    conn.close()
    return jsonify([{
        'client_id': r[0],
        'client_name': r[1],
        'email': r[2],
        'phone': r[3],
        'address': r[4]
    } for r in rows])
