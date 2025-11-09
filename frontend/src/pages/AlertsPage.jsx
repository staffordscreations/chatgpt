import React, { useState } from 'react';

const AlertsPage = () => {
  const [email, setEmail] = useState('');
  const [submitted, setSubmitted] = useState(false);

  const onSubmit = (event) => {
    event.preventDefault();
    setSubmitted(true);
  };

  return (
    <div className="alerts">
      <h2>Alert Subscriptions</h2>
      <p>Subscribe to get notified when new incidents are published for your city.</p>
      <form onSubmit={onSubmit} className="alerts__form">
        <label>
          Email address
          <input value={email} onChange={(e) => setEmail(e.target.value)} placeholder="you@example.com" />
        </label>
        <button type="submit">Subscribe</button>
      </form>
      {submitted && <p className="success">Thanks! We'll notify you when fresh data arrives.</p>}
    </div>
  );
};

export default AlertsPage;
