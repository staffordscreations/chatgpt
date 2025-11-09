import React from 'react';

const Filters = ({ filters, onChange }) => {
  const update = (key, value) => {
    onChange({ ...filters, [key]: value });
  };

  return (
    <form className="filters" onSubmit={(event) => event.preventDefault()}>
      <label>
        City
        <input value={filters.city} onChange={(event) => update('city', event.target.value)} placeholder="City" />
      </label>
      <label>
        Offense Type
        <input
          value={filters.offense_type}
          onChange={(event) => update('offense_type', event.target.value)}
          placeholder="Offense"
        />
      </label>
      <label>
        Search
        <input value={filters.search} onChange={(event) => update('search', event.target.value)} placeholder="Keyword" />
      </label>
    </form>
  );
};

export default Filters;
