import React from 'react';
import './Input.css';

const EmailInput = ({ value, onChange }) => {
  return (
    <textarea
      className="input-textarea"
      value={value}
      onChange={(e) => onChange(e.target.value)}
      placeholder="Paste or type the email text here..."
      rows={12}
    />
  );
};

export default EmailInput;

