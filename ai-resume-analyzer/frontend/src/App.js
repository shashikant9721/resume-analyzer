import React, { useState } from 'react';
import UploadDashboard from './components/UploadDashboard';
import ResultsChart from './components/ResultsChart';
import './App.css';

function App() {
  const [analysisResults, setAnalysisResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAnalysisComplete = (results) => {
    setAnalysisResults(results);
    setLoading(false);
  };

  const handleLoadingStart = () => {
    setLoading(true);
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>AI Resume Analyzer</h1>
        <p>Analyze your resume against job descriptions using AI</p>
      </header>
      
      <main className="App-main">
        <UploadDashboard 
          onAnalysisComplete={handleAnalysisComplete}
          onLoadingStart={handleLoadingStart}
        />
        
        {analysisResults && !loading && (
          <ResultsChart results={analysisResults} />
        )}
        
        {loading && (
          <div className="loading-spinner">
            <p>Analyzing your resume...</p>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
