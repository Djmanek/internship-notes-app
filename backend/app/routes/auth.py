from flask import request
from flask_restx import Namespace, Resource, fields
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
from app.models import User
from app.utils.jwt import encode_token, decode_token

api = Namespace('auth', description='Authentication operations')

# ✅ Swagger models
register_model = api.model('Register', {
    'name': fields.String(required=True, description='User name'),
    'email': fields.String(required=True, description='User email'),
    'password': fields.String(required=True, description='User password'),
})

login_model = api.model('Login', {
    'email': fields.String(required=True, description='User email'),
    'password': fields.String(required=True, description='User password'),
})

profile_model = api.model('Profile', {
    'name': fields.String(description='User name'),
    'email': fields.String(description='User email'),
})

@api.route('/register')
class Register(Resource):
    @api.expect(register_model)
    def post(self):
        """Register a new user"""
        data = request.get_json()
        if not data or not all(k in data for k in ('name', 'email', 'password')):
            return {'error': 'Missing required fields'}, 400

        if User.query.filter_by(email=data['email']).first():
            return {'error': 'Email already exists'}, 400

        hashed_pw = generate_password_hash(data['password'])
        user = User(name=data['name'], email=data['email'], password=hashed_pw)
        db.session.add(user)
        db.session.commit()

        token = encode_token(user.id)
        return {'token': token}, 201

@api.route('/login')
class Login(Resource):
    @api.expect(login_model)
    def post(self):
        """Log in and receive JWT"""
        data = request.get_json()
        if not data or not all(k in data for k in ('email', 'password')):
            return {'error': 'Missing credentials'}, 400

        user = User.query.filter_by(email=data['email']).first()
        if not user or not check_password_hash(user.password, data['password']):
            return {'error': 'Invalid credentials'}, 401

        token = encode_token(user.id)
        return {'token': token}, 200

@api.route('/profile')
class Profile(Resource):
    @api.marshal_with(profile_model)
    def get(self):
        """Get logged-in user's profile"""
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            api.abort(401, 'Missing or invalid token')

        token = auth_header.split(" ")[1]
        user_id = decode_token(token)
        if not user_id:
            api.abort(401, 'Invalid or expired token')

        user = User.query.get(user_id)
        if not user:
            api.abort(404, 'User not found')

        return {
            'name': user.name,
            'email': user.email
        }