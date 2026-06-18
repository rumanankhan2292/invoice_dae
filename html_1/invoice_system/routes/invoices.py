from flask import Blueprint, jsonify, request
from config import get_connection

invoices_bp = Blueprint('invoices', __name__)

# GET all invoices
@invoices_bp.route('/invoices', methods=['GET'])
def get_invoices():
    status = request.args.get('status')
    conn = get_connection()
    cursor = conn.cursor()
    if status:
        cursor.execute("""
            SELECT i.invoice_id, i.invoice_number, c.client_name,
                   i.amount, i.status, i.issue_date, i.due_date, i.description
            FROM Invoices i
            JOIN Clients c ON i.client_id = c.client_id
            WHERE i.status = ?
        """, status)
    else:
        cursor.execute("""
            SELECT i.invoice_id, i.invoice_number, c.client_name,
                   i.amount, i.status, i.issue_date, i.due_date, i.description
            FROM Invoices i
            JOIN Clients c ON i.client_id = c.client_id
        """)
    rows = cursor.fetchall()
    conn.close()
    return jsonify([{
        'invoice_id': r[0],
        'invoice_number': r[1],
        'client_name': r[2],
        'amount': float(r[3]),
        'status': r[4],
        'issue_date': str(r[5]),
        'due_date': str(r[6]),
        'description': r[7]
    } for r in rows])

# GET single invoice
@invoices_bp.route('/invoices/<int:invoice_id>', methods=['GET'])
def get_invoice(invoice_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT i.invoice_id, i.invoice_number, c.client_name,
               i.amount, i.status, i.issue_date, i.due_date, i.description
        FROM Invoices i
        JOIN Clients c ON i.client_id = c.client_id
        WHERE i.invoice_id = ?
    """, invoice_id)
    r = cursor.fetchone()
    conn.close()
    if r:
        return jsonify({
            'invoice_id': r[0],
            'invoice_number': r[1],
            'client_name': r[2],
            'amount': float(r[3]),
            'status': r[4],
            'issue_date': str(r[5]),
            'due_date': str(r[6]),
            'description': r[7]
        })
    return jsonify({'error': 'Invoice not found'}), 404

# POST new invoice
@invoices_bp.route('/invoices', methods=['POST'])
def create_invoice():
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor() 
    cursor.execute("""
        INSERT INTO Invoices
            (invoice_number, client_id, amount, status, issue_date, due_date, description)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, data['invoice_number'], data['client_id'], data['amount'],
         data.get('status', 'Unpaid'), data['issue_date'], data['due_date'],
         data.get('description'))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Invoice created successfully'}), 201

# PUT update invoice
@invoices_bp.route('/invoices/<int:invoice_id>', methods=['PUT'])
def update_invoice(invoice_id):
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Invoices
        SET invoice_number=?, client_id=?, amount=?, status=?,
            issue_date=?, due_date=?, description=?
        WHERE invoice_id=?
    """, data['invoice_number'], data['client_id'], data['amount'],
         data['status'], data['issue_date'], data['due_date'],
         data.get('description'), invoice_id)
    conn.commit()
    conn.close()
    return jsonify({'message': 'Invoice updated successfully'})

# DELETE invoice
@invoices_bp.route('/invoices/<int:invoice_id>', methods=['DELETE'])
def delete_invoice(invoice_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Invoices WHERE invoice_id=?", invoice_id)
    conn.commit()
    conn.close()
    return jsonify({'message': 'Invoice deleted successfully'})
    