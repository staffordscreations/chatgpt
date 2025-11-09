import React, { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { fetchItems } from '../services/api.js';
import MapView from '../components/MapView.jsx';
import Filters from '../components/Filters.jsx';

const BOOKMARK_KEY = 'civic-data-bookmarks';

const DashboardPage = () => {
  const [items, setItems] = useState([]);
  const [filters, setFilters] = useState({ city: '', offense_type: '', search: '' });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [page, setPage] = useState(1);
  const [total, setTotal] = useState(0);
  const [bookmarks, setBookmarks] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem(BOOKMARK_KEY)) ?? [];
    } catch {
      return [];
    }
  });

  const loadItems = async (override = {}) => {
    setLoading(true);
    setError(null);
    try {
      const nextPage = override.page ?? page;
      const response = await fetchItems({ ...filters, ...override, page: nextPage });
      setItems(response.items);
      setTotal(response.total);
      setPage(nextPage);
    } catch (err) {
      setError('Failed to load items.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadItems();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const onFilterChange = (nextFilters) => {
    setFilters(nextFilters);
    loadItems({ ...nextFilters, page: 1 });
  };

  const toggleBookmark = (itemId) => {
    setBookmarks((current) => {
      const exists = current.includes(itemId);
      const next = exists ? current.filter((id) => id !== itemId) : [...current, itemId];
      localStorage.setItem(BOOKMARK_KEY, JSON.stringify(next));
      return next;
    });
  };

  const metrics = useMemo(() => {
    const byType = items.reduce((acc, item) => {
      acc[item.item_type] = (acc[item.item_type] || 0) + 1;
      return acc;
    }, {});
    return Object.entries(byType).map(([type, count]) => ({ type, count }));
  }, [items]);

  const totalPages = Math.ceil(total / 50) || 1;

  return (
    <div className="dashboard">
      <Filters filters={filters} onChange={onFilterChange} />
      {loading && <p>Loading data...</p>}
      {error && <p className="error">{error}</p>}
      <section className="dashboard__metrics">
        {metrics.map((metric) => (
          <div key={metric.type} className="metric">
            <span className="metric__label">{metric.type}</span>
            <span className="metric__value">{metric.count}</span>
          </div>
        ))}
      </section>
      <section className="dashboard__content">
        <MapView items={items} />
        <div className="dashboard__list">
          {items.map((item) => {
            const bookmarked = bookmarks.includes(item.id);
            return (
              <article key={item.id} className="card">
                <div className="card__header">
                  <h3>{item.title}</h3>
                  <button type="button" className={bookmarked ? 'bookmark bookmark--active' : 'bookmark'} onClick={() => toggleBookmark(item.id)}>
                    {bookmarked ? '★' : '☆'}
                  </button>
                </div>
                <p>{item.summary}</p>
                <p className="meta">
                  {item.city}, {item.state} · {item.occurred_at ? new Date(item.occurred_at).toLocaleString() : 'N/A'}
                </p>
                <Link to={`/items/${item.id}`}>View details</Link>
              </article>
            );
          })}
        </div>
      </section>
      <div className="pagination">
        <button type="button" onClick={() => loadItems({ page: Math.max(1, page - 1) })} disabled={page <= 1}>
          Previous
        </button>
        <span>
          Page {page} of {totalPages}
        </span>
        <button type="button" onClick={() => loadItems({ page: Math.min(totalPages, page + 1) })} disabled={page >= totalPages}>
          Next
        </button>
      </div>
    </div>
  );
};

export default DashboardPage;
