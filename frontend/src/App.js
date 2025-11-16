import React, { useState } from 'react';
import './App.css';
import EmailInput from './components/EmailInput';
import ContractInput from './components/ContractInput';
import AnalysisDisplay from './components/AnalysisDisplay';
import ReplyDisplay from './components/ReplyDisplay';
import LoadingSpinner from './components/LoadingSpinner';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

function App() {
  const [emailText, setEmailText] = useState('');
  const [contractText, setContractText] = useState('');
  const [analysis, setAnalysis] = useState(null);
  const [reply, setReply] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('input');

  const defaultEmail = `Subject: Termination of Services under MSA

Dear Counsel,

We refer to the Master Services Agreement dated 10 March 2023 between Acme Technologies Pvt. Ltd. ("Acme") and Brightwave Solutions LLP ("Brightwave").

Due to ongoing performance issues and repeated delays in delivery, we are considering termination of the Agreement for cause with effect from 1 December 2025.

Please confirm:

1. Whether we are contractually entitled to terminate for cause on the basis of repeated delays in delivery;

2. The minimum notice period required.

We would appreciate your advice by 18 November 2025.

Regards,

Priya Sharma
Legal Manager, Acme Technologies Pvt. Ltd.`;

  const defaultContract = `Clause 9 – Termination for Cause

9.1 Either Party may terminate this Agreement for cause upon thirty (30) days' written notice if the other Party commits a material breach.

9.2 Repeated failure to meet delivery timelines constitutes a material breach.

Clause 10 – Notice

10.1 All notices shall be given in writing and shall be effective upon receipt.

10.2 For termination, minimum thirty (30) days' prior written notice is required.`;

  const handleLoadSample = () => {
    setEmailText(defaultEmail);
    setContractText(defaultContract);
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
        setError(data.error || 'Failed to analyze email');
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
    if (!contractText.trim()) {
      setError('Please enter contract text');
      return;
    }

    setLoading(true);
    setError(null);
    setAnalysis(null);
    setReply(null);

    try {
      const response = await fetch(`${API_BASE_URL}/analyze-and-draft`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email_text: emailText,
          contract_text: contractText,
        }),
      });

      const data = await response.json();

      if (data.success) {
        setAnalysis(data.analysis);
        setReply(data.reply);
        setActiveTab('results');
      } else {
        setError(data.error || 'Failed to process request');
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
    if (!contractText.trim()) {
      setError('Please enter contract text');
      return;
    }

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
          contract_text: contractText,
        }),
      });

      const data = await response.json();

      if (data.success) {
        setReply(data.reply);
        setActiveTab('results');
      } else {
        setError(data.error || 'Failed to draft reply');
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
        <h1>⚖️ Legal Email Assistant</h1>
        <p>Analyze legal emails and draft professional replies</p>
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
                  <button className="btn-secondary" onClick={handleLoadSample}>
                    Load Sample
                  </button>
                </div>
                <EmailInput value={emailText} onChange={setEmailText} />
              </div>

              <div className="input-group">
                <div className="input-header">
                  <h2>Contract Text</h2>
                </div>
                <ContractInput value={contractText} onChange={setContractText} />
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
                  disabled={loading || !emailText.trim() || !contractText.trim()}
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

