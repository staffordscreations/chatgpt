import React from 'react';
import { Routes, Route, Link } from 'react-router-dom';
import DashboardPage from './pages/DashboardPage.jsx';
import ItemDetailPage from './pages/ItemDetailPage.jsx';
import AlertsPage from './pages/AlertsPage.jsx';

const App = () => {
  return (
    <div className="app">
      <header className="app__header">
        <h1>Civic Data Platform</h1>
        <nav>
          <Link to="/">Dashboard</Link>
          <Link to="/alerts">Alerts</Link>
        </nav>
      </header>
      <main className="app__main">
        <Routes>
          <Route path="/" element={<DashboardPage />} />
          <Route path="/alerts" element={<AlertsPage />} />
          <Route path="/items/:id" element={<ItemDetailPage />} />
        </Routes>
      </main>
    </div>
  );
};

export default App;
