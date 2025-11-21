import React from 'react';
import './ReplyDisplay.css';

const ReplyDisplay = ({ reply, analysis }) => {
  if (!reply) return null;

  return (
    <div className="reply-container">
      <div className="reply-header">
        <h2>Generated Reply</h2>
        <button 
          className="btn-copy"
          onClick={() => {
            navigator.clipboard.writeText(reply);
            alert('Reply copied to clipboard!');
          }}
        >
          Copy Reply
        </button>
      </div>

      <div className="reply-content">
        <pre className="reply-text">{reply}</pre>
      </div>

      {analysis && (
        <div className="reply-metadata">
          <div className="metadata-item">
            <span className="metadata-label">Intent:</span>
            <span className="metadata-value">{analysis.intent || 'N/A'}</span>
          </div>
          {analysis.urgency_level && (
            <div className="metadata-item">
              <span className="metadata-label">Urgency:</span>
              <span className="metadata-value">{analysis.urgency_level}</span>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default ReplyDisplay;
