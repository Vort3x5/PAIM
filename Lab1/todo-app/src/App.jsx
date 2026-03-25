import React, { useState, useEffect } from 'react';
import initialTasks from './tasks.json';
import './index.css';

const getStatus = (task) => {
  if (task.completed) return 'wykonane';
  if (new Date(task.deadline) < new Date()) return 'przeterminowane';
  return 'oczekujące';
};

const formatDate = (isoString) => {
  const d = new Date(isoString);
  const day = String(d.getDate()).padStart(2, '0');
  const month = String(d.getMonth() + 1).padStart(2, '0');
  const year = d.getFullYear();
  const hours = String(d.getHours()).padStart(2, '0');
  const minutes = String(d.getMinutes()).padStart(2, '0');
  return `${day}.${month}.${year} ${hours}:${minutes}`;
};

const TaskRow = ({ task, toggleComplete, updateDifficulty, deleteTask }) => {
  const status = getStatus(task);

  return (
    <div className={`task-row status-${status}`}>
      <div className="task-info">
        <h3>{task.title}</h3>
        <p>{task.details}</p>
        <p>Termin: {formatDate(task.deadline)}</p>
        <p>Status: <strong>{status}</strong></p>
      </div>
      <div className="task-actions">
        <button onClick={() => toggleComplete(task.id)}>
          {task.completed ? '❌ Zmień na niewykonane' : '✔️ Wykonane'}
        </button>
        <div className="difficulty">
          Trudność: {task.difficulty}/10 {'⭐'.repeat(task.difficulty)}
          <button
            disabled={status !== 'oczekujące' || task.difficulty >= 10}
            onClick={() => updateDifficulty(task.id, 1)}
          >+</button>
          <button
            disabled={status !== 'oczekujące' || task.difficulty <= 0}
            onClick={() => updateDifficulty(task.id, -1)}
          >-</button>
        </div>
        {(status === 'wykonane' || status === 'przeterminowane') && (
          <button className="delete-btn" onClick={() => deleteTask(task.id)}>🗑️ Usuń</button>
        )}
      </div>
    </div>
  );
};

export default function App() {
  const [tasks, setTasks] = useState(initialTasks);
  const [, setNow] = useState(new Date());

  useEffect(() => {
    const interval = setInterval(() => setNow(new Date()), 60000);
    return () => clearInterval(interval);
  }, []);

  const toggleComplete = (id) => {
    setTasks(tasks.map(t => t.id === id ? { ...t, completed: !t.completed } : t));
  };

  const updateDifficulty = (id, delta) => {
    setTasks(tasks.map(t => {
      if (t.id !== id) return t;
      const newDiff = Math.max(0, Math.min(10, t.difficulty + delta));
      return { ...t, difficulty: newDiff };
    }));
  };

  const deleteTask = (id) => {
    setTasks(tasks.filter(t => t.id !== id));
  };

  const addTask = (e) => {
    e.preventDefault();
    const form = e.target;
    const newTask = {
      id: Date.now(),
      title: form.title.value,
      details: form.details.value,
      deadline: form.deadline.value,
      completed: false,
      difficulty: parseInt(form.difficulty.value, 10)
    };
    setTasks([...tasks, newTask]);
    form.reset();
  };

  return (
    <div className="app-container">
      <h1>Lista Zadań do Wykonania</h1>
      <form onSubmit={addTask} className="task-form">
        <input name="title" placeholder="Tytuł zadania" required />
        <input name="details" placeholder="Szczegóły" required />
        <input type="datetime-local" name="deadline" required />
        <input type="number" name="difficulty" min="0" max="10" placeholder="Trudność (0-10)" required defaultValue="0" />
        <button type="submit">Dodaj zadanie</button>
      </form>

      <div className="task-list">
        {tasks.map(task => (
          <TaskRow
            key={task.id}
            task={task}
            toggleComplete={toggleComplete}
            updateDifficulty={updateDifficulty}
            deleteTask={deleteTask}
          />
        ))}
      </div>
    </div>
  );
}
