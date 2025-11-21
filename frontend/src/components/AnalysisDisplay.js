import React from 'react';
import './AnalysisDisplay.css';

const AnalysisDisplay = ({ analysis, onDraftReply }) => {
  if (!analysis) return null;

  const getUrgencyColor = (urgency) => {
    switch (urgency?.toLowerCase()) {
      case 'high':
        return '#dc3545';
      case 'medium':
        return '#ffc107';
      case 'low':
        return '#28a745';
      default:
        return '#6c757d';
    }
  };

  return (
    <div className="analysis-container">
      <div className="analysis-header">
        <h2>Email Analysis</h2>
        <button className="btn-draft" onClick={onDraftReply}>
          Draft Reply
        </button>
      </div>

      <div className="analysis-grid">
        <div className="analysis-card">
          <div className="analysis-label">Intent</div>
          <div className="analysis-value">{analysis.intent || 'N/A'}</div>
        </div>

        <div className="analysis-card">
          <div className="analysis-label">Primary Topic</div>
          <div className="analysis-value">{analysis.primary_topic || 'N/A'}</div>
        </div>

        <div className="analysis-card">
          <div className="analysis-label">Urgency</div>
          <div 
            className="analysis-value urgency-badge"
            style={{ color: getUrgencyColor(analysis.urgency_level) }}
          >
            {analysis.urgency_level || 'N/A'}
          </div>
        </div>

        {analysis.requested_due_date && (
          <div className="analysis-card">
            <div className="analysis-label">Due Date</div>
            <div className="analysis-value">{analysis.requested_due_date}</div>
          </div>
        )}
      </div>

      {analysis.parties && (analysis.parties.client || analysis.parties.counterparty) && (
        <div className="analysis-section">
          <h3 className="section-title">Parties</h3>
          <div className="parties-info">
            {analysis.parties.client && (
              <div className="party-item">
                <span className="party-label">Client:</span>
                <span className="party-value">{analysis.parties.client}</span>
              </div>
            )}
            {analysis.parties.counterparty && (
              <div className="party-item">
                <span className="party-label">Counterparty:</span>
                <span className="party-value">{analysis.parties.counterparty}</span>
              </div>
            )}
          </div>
        </div>
      )}

      {analysis.agreement_reference && (analysis.agreement_reference.type || analysis.agreement_reference.date) && (
        <div className="analysis-section">
          <h3 className="section-title">Agreement Reference</h3>
          <div className="agreement-info">
            {analysis.agreement_reference.type && (
              <div className="agreement-item">
                <span className="agreement-label">Type:</span>
                <span className="agreement-value">{analysis.agreement_reference.type}</span>
              </div>
            )}
            {analysis.agreement_reference.date && (
              <div className="agreement-item">
                <span className="agreement-label">Date:</span>
                <span className="agreement-value">{analysis.agreement_reference.date}</span>
              </div>
            )}
          </div>
        </div>
      )}

      {analysis.questions && analysis.questions.length > 0 && (
        <div className="analysis-section">
          <h3 className="section-title">Questions</h3>
          <ul className="questions-list">
            {analysis.questions.map((question, index) => (
              <li key={index} className="question-item">{question}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default AnalysisDisplay;
