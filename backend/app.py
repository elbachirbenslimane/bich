from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///invoices.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Models
class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    address = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'address': self.address,
            'created_at': self.created_at.isoformat()
        }

class Invoice(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    invoice_number = db.Column(db.String(20), unique=True, nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'), nullable=False)
    client = db.relationship('Client', backref='invoices')
    issue_date = db.Column(db.Date, nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    items = db.Column(db.Text, nullable=False)  # JSON string of items
    total = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='draft')  # draft, sent, paid
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'invoice_number': self.invoice_number,
            'client_id': self.client_id,
            'client_name': self.client.name if self.client else None,
            'issue_date': self.issue_date.isoformat(),
            'due_date': self.due_date.isoformat(),
            'items': self.items,
            'total': self.total,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }

# Routes - Clients
@app.route('/api/clients', methods=['GET'])
def get_clients():
    clients = Client.query.all()
    return jsonify([c.to_dict() for c in clients])

@app.route('/api/clients', methods=['POST'])
def create_client():
    data = request.json
    client = Client(
        name=data['name'],
        email=data.get('email'),
        address=data.get('address')
    )
    db.session.add(client)
    db.session.commit()
    return jsonify(client.to_dict()), 201

@app.route('/api/clients/<int:id>', methods=['DELETE'])
def delete_client(id):
    client = Client.query.get_or_404(id)
    db.session.delete(client)
    db.session.commit()
    return '', 204

# Routes - Invoices
@app.route('/api/invoices', methods=['GET'])
def get_invoices():
    invoices = Invoice.query.order_by(Invoice.created_at.desc()).all()
    return jsonify([i.to_dict() for i in invoices])

@app.route('/api/invoices', methods=['POST'])
def create_invoice():
    data = request.json
    import json
    invoice = Invoice(
        invoice_number=data['invoice_number'],
        client_id=data['client_id'],
        issue_date=datetime.strptime(data['issue_date'], '%Y-%m-%d').date(),
        due_date=datetime.strptime(data['due_date'], '%Y-%m-%d').date(),
        items=json.dumps(data['items']),
        total=data['total'],
        status=data.get('status', 'draft')
    )
    db.session.add(invoice)
    db.session.commit()
    return jsonify(invoice.to_dict()), 201

@app.route('/api/invoices/<int:id>', methods=['PUT'])
def update_invoice(id):
    invoice = Invoice.query.get_or_404(id)
    data = request.json
    import json
    
    invoice.invoice_number = data.get('invoice_number', invoice.invoice_number)
    invoice.client_id = data.get('client_id', invoice.client_id)
    if 'issue_date' in data:
        invoice.issue_date = datetime.strptime(data['issue_date'], '%Y-%m-%d').date()
    if 'due_date' in data:
        invoice.due_date = datetime.strptime(data['due_date'], '%Y-%m-%d').date()
    if 'items' in data:
        invoice.items = json.dumps(data['items'])
    invoice.total = data.get('total', invoice.total)
    invoice.status = data.get('status', invoice.status)
    
    db.session.commit()
    return jsonify(invoice.to_dict())

@app.route('/api/invoices/<int:id>', methods=['DELETE'])
def delete_invoice(id):
    invoice = Invoice.query.get_or_404(id)
    db.session.delete(invoice)
    db.session.commit()
    return '', 204

@app.route('/api/invoices/<int:id>/status', methods=['PUT'])
def update_invoice_status(id):
    invoice = Invoice.query.get_or_404(id)
    data = request.json
    invoice.status = data['status']
    db.session.commit()
    return jsonify(invoice.to_dict())

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=False, host='0.0.0.0', port=5000)
