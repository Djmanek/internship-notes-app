from flask import request
from flask_restx import Namespace, Resource, fields
from app import db
from app.models import Note
from app.utils.jwt import decode_token
from datetime import datetime

api = Namespace('notes', description='Notes operations')

# ✅ Swagger model for Note
note_model = api.model('Note', {
    'id': fields.Integer(readOnly=True),
    'title': fields.String(required=True, description='Note title'),
    'content': fields.String(required=True, description='Note content'),
    'created_at': fields.DateTime(description='Timestamp of creation'),
})

def get_user_id():
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return None
    token = auth_header.split(" ")[1]
    return decode_token(token)

@api.route('/')
class NotesList(Resource):
    @api.marshal_list_with(note_model)
    def get(self):
        """Get all notes for the logged-in user"""
        user_id = get_user_id()
        if not user_id:
            api.abort(401, 'Unauthorized')
        notes = Note.query.filter_by(user_id=user_id).all()
        return notes

    @api.expect(note_model)
    def post(self):
        """Create a new note"""
        user_id = get_user_id()
        if not user_id:
            api.abort(401, 'Unauthorized')
        data = request.get_json()
        note = Note(
            title=data['title'],
            content=data['content'],
            user_id=user_id,
            created_at=datetime.utcnow()
        )
        db.session.add(note)
        db.session.commit()
        return {'message': 'Note created'}, 201

@api.route('/<int:id>')
class NoteItem(Resource):
    @api.expect(note_model)
    def put(self, id):
        """Update an existing note"""
        user_id = get_user_id()
        if not user_id:
            api.abort(401, 'Unauthorized')
        note = Note.query.get_or_404(id)
        if note.user_id != user_id:
            api.abort(403, 'Forbidden')
        data = request.get_json()
        note.title = data['title']
        note.content = data['content']
        db.session.commit()
        return {'message': 'Note updated'}

    def delete(self, id):
        """Delete a note"""
        user_id = get_user_id()
        if not user_id:
            api.abort(401, 'Unauthorized')
        note = Note.query.get_or_404(id)
        if note.user_id != user_id:
            api.abort(403, 'Forbidden')
        db.session.delete(note)
        db.session.commit()
        return {'message': 'Note deleted'}