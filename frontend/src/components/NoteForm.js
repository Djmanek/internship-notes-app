import React, { useState } from 'react';

function NoteForm({ onCreate }) {
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!title.trim() || !content.trim()) return;
    onCreate({ title, content });
    setTitle('');
    setContent('');
  };

  return (
    <form onSubmit={handleSubmit} className="mb-4">
      <input
        type="text"
        placeholder="Title"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        className={`form-control mb-2 ${title ? 'is-valid' : 'is-invalid'}`}
        required
      />
      <textarea
        placeholder="Content"
        value={content}
        onChange={(e) => setContent(e.target.value)}
        className={`form-control mb-2 ${content ? 'is-valid' : 'is-invalid'}`}
        required
      />
      <button type="submit" className="btn btn-primary">Add Note</button>
    </form>
  );
}

export default NoteForm;