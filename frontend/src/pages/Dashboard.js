import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import API from '../services/api';

function Dashboard() {
  const navigate = useNavigate();
  const [user, setUser] = useState({});
  const [notes, setNotes] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('token');
    console.log("Token found:", token);

    if (!token) {
      console.warn("No token — redirecting to login");
      navigate('/login');
    } else {
      API.get('/auth/profile')
        .then((res) => {
          console.log("Profile loaded:", res.data);
          setUser(res.data);
          return API.get('/notes/');
        })
        .then((res) => {
          console.log("Notes loaded:", res.data);
          setNotes(res.data);
          setLoading(false);
        })
        .catch((err) => {
          console.error("Dashboard fetch failed:", err);
          navigate('/login');
        });
    }
  }, [navigate]);

  if (loading) {
    return (
      <div className="container mt-5">
        <h2>Loading your dashboard...</h2>
      </div>
    );
  }

  return (
    <div className="container mt-5">
      <h2>Welcome, {user.name}</h2>
      <p>Email: {user.email}</p>
      <p>This is a protected route. You can add profile info and notes here.</p>

      <h4 className="mt-4">Your Notes</h4>
      {notes.length === 0 ? (
        <p>No notes found.</p>
      ) : (
        <ul className="list-group">
          {notes.map((note) => (
            <li key={note.id} className="list-group-item">
              <strong>{note.title}</strong>
              <p>{note.content}</p>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default Dashboard;