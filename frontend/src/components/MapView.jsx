import React from 'react';

const MapView = ({ items }) => {
  const points = items.filter((item) => item.latitude && item.longitude);
  return (
    <div className="map">
      <h2>Map</h2>
      <svg viewBox="0 0 400 200" className="map__canvas" role="img" aria-label="Incidents by location">
        {points.map((item) => {
          const x = (item.longitude + 130) * 2;
          const y = (60 - item.latitude) * 2;
          return <circle key={item.id} cx={x} cy={y} r="4" fill="#0070f3" opacity="0.6" />;
        })}
      </svg>
      {!points.length && <p className="map__empty">No geocoded incidents available.</p>}
    </div>
  );
};

export default MapView;
