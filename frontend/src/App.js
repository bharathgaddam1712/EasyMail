import React, { useState } from 'react';
import './App.css';
import EmailInput from './components/EmailInput';
import AnalysisDisplay from './components/AnalysisDisplay';
import ReplyDisplay from './components/ReplyDisplay';
import LoadingSpinner from './components/LoadingSpinner';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

function App() {
  const [emailText, setEmailText] = useState('');
  const [analysis, setAnalysis] = useState(null);
  const [reply, setReply] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('input');

  const handleClearEmail = () => {
    setEmailText('');
  };

  const handleAnalyze = async () => {
    if (!emailText.trim()) {
      setError('Please enter an email to analyze');
      return;
    }

    setLoading(true);
    setError(null);
    setAnalysis(null);

    try {
      const response = await fetch(`${API_BASE_URL}/analyze`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email_text: emailText }),
      });

      const data = await response.json();

      if (data.success) {
        setAnalysis(data.analysis);
        setActiveTab('analysis');
      } else {
        if (response.status === 429 || data.error_type === 'quota_exceeded') {
          setError(
            'API quota exceeded. Please check your Google Gemini API plan. ' +
            'Visit: https://ai.dev/usage?tab=rate-limit'
          );
        } else {
          setError(data.error || 'Failed to analyze email');
        }
      }
    } catch (err) {
      setError(`Network error: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleAnalyzeAndDraft = async () => {
    if (!emailText.trim()) {
      setError('Please enter an email to analyze');
      return;
    }
    // Contract text is now optional - use empty string if not provided

    // Debug: Log what we're sending
    console.log('Sending email text:', emailText.substring(0, 100) + '...');
    console.log('Email text length:', emailText.length);

    setLoading(true);
    setError(null);
    setAnalysis(null);
    setReply(null);

    try {
      const requestBody = {
        email_text: emailText,
        contract_text: '', // Contract text removed from UI
      };
      
      // Debug log (only in development)
      if (process.env.NODE_ENV === 'development') {
        console.log('Request body email_text (first 100 chars):', requestBody.email_text.substring(0, 100));
      }
      
      const response = await fetch(`${API_BASE_URL}/analyze-and-draft`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(requestBody),
      });

      const data = await response.json();

      if (data.success) {
        setAnalysis(data.analysis);
        setReply(data.reply);
        setActiveTab('results');
      } else {
        if (response.status === 429 || data.error_type === 'quota_exceeded') {
          setError(
            'API quota exceeded. Please check your Google Gemini API plan. ' +
            'Visit: https://ai.dev/usage?tab=rate-limit'
          );
        } else {
          setError(data.error || 'Failed to process request');
        }
      }
    } catch (err) {
      setError(`Network error: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleDraftReply = async () => {
    if (!analysis) {
      setError('Please analyze the email first');
      return;
    }
    // Contract text is now optional - use empty string if not provided

    setLoading(true);
    setError(null);
    setReply(null);

    try {
      const response = await fetch(`${API_BASE_URL}/draft`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email_text: emailText,
          analysis: analysis,
          contract_text: '', // Contract text removed from UI
        }),
      });

      const data = await response.json();

      if (data.success) {
        setReply(data.reply);
        setActiveTab('results');
      } else {
        if (response.status === 429 || data.error_type === 'quota_exceeded') {
          setError(
            'API quota exceeded. Please check your Google Gemini API plan. ' +
            'Visit: https://ai.dev/usage?tab=rate-limit'
          );
        } else {
          setError(data.error || 'Failed to draft reply');
        }
      }
    } catch (err) {
      setError(`Network error: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>Email Assistant</h1>
        <p>Analyze emails and generate professional replies</p>
      </header>

      <main className="app-main">
        <div className="container">
          <div className="tabs">
            <button
              className={`tab ${activeTab === 'input' ? 'active' : ''}`}
              onClick={() => setActiveTab('input')}
            >
              Input
            </button>
            <button
              className={`tab ${activeTab === 'analysis' ? 'active' : ''}`}
              onClick={() => setActiveTab('analysis')}
              disabled={!analysis}
            >
              Analysis
            </button>
            <button
              className={`tab ${activeTab === 'results' ? 'active' : ''}`}
              onClick={() => setActiveTab('results')}
              disabled={!reply}
            >
              Reply
            </button>
          </div>

          {error && (
            <div className="error-message">
              <span className="error-icon">⚠️</span>
              {error}
            </div>
          )}

          {loading && <LoadingSpinner />}

          {activeTab === 'input' && (
            <div className="input-section">
              <div className="input-group">
                <div className="input-header">
                  <h2>Email Text</h2>
                  {emailText && (
                    <button 
                      className="btn-secondary" 
                      onClick={handleClearEmail}
                      title="Clear email field"
                      style={{ backgroundColor: '#dc3545', color: 'white' }}
                    >
                      Clear
                    </button>
                  )}
                </div>
                <EmailInput value={emailText} onChange={setEmailText} />
                {emailText.trim() && (
                  <div style={{ 
                    marginTop: '8px', 
                    fontSize: '12px', 
                    color: '#28a745',
                    fontWeight: 'bold'
                  }}>
                    ✓ Email entered ({emailText.length} characters)
                  </div>
                )}
              </div>


              <div className="action-buttons">
                <button
                  className="btn-primary"
                  onClick={handleAnalyze}
                  disabled={loading || !emailText.trim()}
                >
                  Analyze Email
                </button>
                <button
                  className="btn-primary"
                  onClick={handleAnalyzeAndDraft}
                  disabled={loading || !emailText.trim()}
                >
                  Analyze & Draft Reply
                </button>
              </div>
            </div>
          )}

          {activeTab === 'analysis' && analysis && (
            <AnalysisDisplay analysis={analysis} onDraftReply={handleDraftReply} />
          )}

          {activeTab === 'results' && reply && (
            <ReplyDisplay reply={reply} analysis={analysis} />
          )}
        </div>
      </main>
    </div>
  );
}

export default App;

