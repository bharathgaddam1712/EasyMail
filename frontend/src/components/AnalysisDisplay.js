import React from 'react';
import './AnalysisDisplay.css';

const AnalysisDisplay = ({ analysis, onDraftReply }) => {
  if (!analysis) return null;

  const getUrgencyColor = (urgency) => {
    switch (urgency?.toLowerCase()) {
      case 'high':
        return '#e74c3c';
      case 'medium':
        return '#f39c12';
      case 'low':
        return '#27ae60';
      default:
        return '#666';
    }
  };

  return (
    <div className="analysis-display">
      <div className="analysis-header">
        <h2>Email Analysis Results</h2>
        <button className="btn-primary" onClick={onDraftReply}>
          Draft Reply
        </button>
      </div>

      <div className="analysis-grid">
        <div className="analysis-card">
          <div className="card-label">Intent</div>
          <div className="card-value">{analysis.intent || 'N/A'}</div>
        </div>

        <div className="analysis-card">
          <div className="card-label">Primary Topic</div>
          <div className="card-value">{analysis.primary_topic || 'N/A'}</div>
        </div>

        <div className="analysis-card">
          <div className="card-label">Urgency Level</div>
          <div
            className="card-value urgency-badge"
            style={{ color: getUrgencyColor(analysis.urgency_level) }}
          >
            {analysis.urgency_level || 'N/A'}
          </div>
        </div>

        {analysis.requested_due_date && (
          <div className="analysis-card">
            <div className="card-label">Requested Due Date</div>
            <div className="card-value">{analysis.requested_due_date}</div>
          </div>
        )}
      </div>

      <div className="analysis-section">
        <h3>Parties</h3>
        <div className="parties-info">
          <div className="party-item">
            <span className="party-label">Client:</span>
            <span className="party-name">
              {analysis.parties?.client || 'N/A'}
            </span>
          </div>
          <div className="party-item">
            <span className="party-label">Counterparty:</span>
            <span className="party-name">
              {analysis.parties?.counterparty || 'N/A'}
            </span>
          </div>
        </div>
      </div>

      <div className="analysis-section">
        <h3>Agreement Reference</h3>
        <div className="agreement-info">
          <div className="agreement-item">
            <span className="agreement-label">Type:</span>
            <span className="agreement-value">
              {analysis.agreement_reference?.type || 'N/A'}
            </span>
          </div>
          <div className="agreement-item">
            <span className="agreement-label">Date:</span>
            <span className="agreement-value">
              {analysis.agreement_reference?.date || 'N/A'}
            </span>
          </div>
        </div>
      </div>

      {analysis.questions && analysis.questions.length > 0 && (
        <div className="analysis-section">
          <h3>Questions ({analysis.questions.length})</h3>
          <ul className="questions-list">
            {analysis.questions.map((question, index) => (
              <li key={index} className="question-item">
                {question}
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="analysis-json">
        <details>
          <summary>View Raw JSON</summary>
          <pre>{JSON.stringify(analysis, null, 2)}</pre>
        </details>
      </div>
    </div>
  );
};

export default AnalysisDisplay;

