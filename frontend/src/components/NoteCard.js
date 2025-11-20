import React from 'react';

function NoteCard({ note, onEdit, onDelete }) {
  return (
    <div className="card mb-3 shadow-sm">
      <div className="card-body">
        <h5 className="card-title">{note.title}</h5>
        <p className="card-text">{note.content}</p>

        {note.created_at && (
          <small className="text-muted d-block mb-2">
            Created on {new Date(note.created_at).toLocaleString()}
          </small>
        )}

        <div className="d-flex justify-content-end">
          <button className="btn btn-outline-primary btn-sm me-2" onClick={() => onEdit(note)}>
            Edit
          </button>
          <button className="btn btn-outline-danger btn-sm" onClick={() => onDelete(note.id)}>
            Delete
          </button>
        </div>
      </div>
    </div>
  );
}

export default NoteCard;