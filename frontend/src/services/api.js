import axios from 'axios';

const client = axios.create({
  baseURL: __API_BASE_URL__,
});

export const fetchItems = async (params = {}) => {
  const response = await client.get('/api/items', { params: { ...params, page_size: 50 } });
  return response.data;
};

export const fetchItem = async (id) => {
  const response = await client.get(`/api/items/${id}`);
  return response.data;
};

export const searchItems = async (query) => {
  const response = await client.get('/api/search', { params: { q: query } });
  return response.data;
};
