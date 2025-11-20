import React, { useEffect, useState } from 'react';
import API from '../services/api';
import NoteCard from '../components/NoteCard';
import NoteForm from '../components/NoteForm';
import EditModal from '../components/EditModal';
import SearchBar from '../components/SearchBar';

function Notes() {
  const [notes, setNotes] = useState([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [editingNote, setEditingNote] = useState(null);
  const [showModal, setShowModal] = useState(false);

  const fetchNotes = async () => {
    try {
      const res = await API.get('/notes/');
      const sortedNotes = res.data.sort((a, b) => new Date(b.created_at) - new Date(a.created_at)); // ✅ Sort by newest
      setNotes(sortedNotes);
    } catch (err) {
      console.error('Failed to fetch notes:', err.response?.data || err.message);
    }
  };

  const handleCreate = async ({ title, content }) => {
    try {
      await API.post('/notes/', { title, content });
      fetchNotes();
    } catch (err) {
      console.error('Failed to create note:', err.response?.data || err.message);
    }
  };

  const handleDelete = async (id) => {
    const confirmDelete = window.confirm('Are you sure you want to delete this note?');
    if (!confirmDelete) return;

    try {
      await API.delete(`/notes/${id}`);
      fetchNotes();
    } catch (err) {
      console.error('Failed to delete note:', err.response?.data || err.message);
    }
  };

  const handleEdit = (note) => {
    setEditingNote(note);
    setShowModal(true);
  };

  const handleUpdate = async (id, updatedNote) => {
    try {
      await API.put(`/notes/${id}`, updatedNote);
      fetchNotes();
    } catch (err) {
      console.error('Failed to update note:', err.response?.data || err.message);
    }
  };

  useEffect(() => {
    fetchNotes();
  }, []);

  const filteredNotes = notes.filter(note =>
    note.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
    note.content.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="container mt-5">
      <h2 className="mb-4">Your Notes</h2>

      <SearchBar searchTerm={searchTerm} setSearchTerm={setSearchTerm} />
      <NoteForm onCreate={handleCreate} />

      {filteredNotes.length === 0 ? (
        <p className="text-muted">No notes found.</p>
      ) : (
        filteredNotes.map(note => (
          <NoteCard
            key={note.id}
            note={note}
            onEdit={handleEdit}
            onDelete={handleDelete}
          />
        ))
      )}

      <EditModal
        show={showModal}
        handleClose={() => setShowModal(false)}
        note={editingNote}
        onUpdate={handleUpdate}
      />
    </div>
  );
}

export default Notes;