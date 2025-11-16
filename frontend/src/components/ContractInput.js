import React from 'react';
import './Input.css';

const ContractInput = ({ value, onChange }) => {
  return (
    <textarea
      className="input-textarea"
      value={value}
      onChange={(e) => onChange(e.target.value)}
      placeholder="Paste the contract text or relevant clauses here..."
      rows={10}
    />
  );
};

export default ContractInput;

