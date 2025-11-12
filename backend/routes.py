from flask import request, jsonify
from models import User, Unit, Booking, db
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash

def init_routes(app):

    @app.route('/api/register', methods=['POST'])
    def register():
        data = request.get_json()
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'msg':'email and password required'}), 400
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'msg':'user exists'}), 400
        user = User(email=data['email'], password=generate_password_hash(data['password']), name=data.get('name'))
        db.session.add(user)
        db.session.commit()
        return jsonify({'msg':'registered'}), 201

    @app.route('/api/login', methods=['POST'])
    def login():
        data = request.get_json()
        user = User.query.filter_by(email=data.get('email')).first()
        if not user or not check_password_hash(user.password, data.get('password','')):
            return jsonify({'msg':'bad credentials'}), 401
        token = create_access_token(identity=user.id)
        return jsonify({'access_token': token})

    @app.route('/api/units', methods=['GET'])
    def list_units():
        units = Unit.query.all()
        out = [{'id':u.id,'tower_id':u.tower_id,'number':u.number,'beds':u.beds,'rent':u.rent} for u in units]
        return jsonify(out)

    @app.route('/api/bookings', methods=['POST'])
    @jwt_required()
    def create_booking():
        uid = get_jwt_identity()
        data = request.get_json()
        unit_id = data.get('unit_id')
        if not unit_id:
            return jsonify({'msg':'unit_id required'}), 400
        booking = Booking(user_id=uid, unit_id=unit_id)
        db.session.add(booking)
        db.session.commit()
        return jsonify({'msg':'booking requested','booking_id': booking.id}), 201

    @app.route('/api/bookings', methods=['GET'])
    @jwt_required()
    def my_bookings():
        uid = get_jwt_identity()
        bookings = Booking.query.filter_by(user_id=uid).all()
        out = [{'id':b.id,'unit_id':b.unit_id,'status':b.status,'requested_at':b.requested_at.isoformat()} for b in bookings]
        return jsonify(out)

    @app.route('/api/admin/bookings/<int:booking_id>/action', methods=['POST'])
    def admin_action(booking_id):
        # NOTE: for demo this endpoint is open; in production protect with admin auth
        data = request.get_json()
        action = data.get('action')
        booking = Booking.query.get_or_404(booking_id)
        if action not in ['approve','decline']:
            return jsonify({'msg':'invalid action'}), 400
        booking.status = 'approved' if action=='approve' else 'declined'
        db.session.commit()
        return jsonify({'msg':'ok','status':booking.status})
