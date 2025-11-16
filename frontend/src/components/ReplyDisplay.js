import React, { useState } from 'react';
import './ReplyDisplay.css';
import AnalysisDisplay from './AnalysisDisplay';

const ReplyDisplay = ({ reply, analysis }) => {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(reply);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="reply-display">
      <div className="reply-header">
        <h2>Drafted Reply</h2>
        <button className="btn-secondary" onClick={handleCopy}>
          {copied ? '✓ Copied!' : 'Copy Reply'}
        </button>
      </div>

      <div className="reply-content">
        <div className="reply-text">
          {reply.split('\n').map((line, index) => (
            <p key={index} className="reply-line">
              {line || '\u00A0'}
            </p>
          ))}
        </div>
      </div>

      {analysis && (
        <div className="analysis-summary">
          <h3>Analysis Summary</h3>
          <AnalysisDisplay analysis={analysis} />
        </div>
      )}
    </div>
  );
};

export default ReplyDisplay;

