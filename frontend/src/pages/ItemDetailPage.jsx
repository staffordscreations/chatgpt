import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { fetchItem } from '../services/api.js';

const ItemDetailPage = () => {
  const { id } = useParams();
  const [item, setItem] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    const load = async () => {
      try {
        const response = await fetchItem(id);
        setItem(response);
      } catch (err) {
        setError('Unable to load item.');
      }
    };
    load();
  }, [id]);

  if (error) {
    return <p className="error">{error}</p>;
  }

  if (!item) {
    return <p>Loading...</p>;
  }

  return (
    <div className="detail">
      <h2>{item.title}</h2>
      <p>{item.summary}</p>
      <p>
        {item.city}, {item.state} · {item.occurred_at ? new Date(item.occurred_at).toLocaleString() : 'N/A'}
      </p>
      <pre>{JSON.stringify(item.raw, null, 2)}</pre>
    </div>
  );
};

export default ItemDetailPage;
