import React, { useState } from 'react';
import axios from 'axios';
import './UploadDashboard.css';

const UploadDashboard = ({ onAnalysisComplete, onLoadingStart }) => {
  const [resumeFile, setResumeFile] = useState(null);
  const [jobDescription, setJobDescription] = useState('');
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const handleFileChange = (event) => {
    const file = event.target.files[0];
    if (file && file.type === 'application/pdf') {
      setResumeFile(file);
      setError('');
    } else {
      setError('Please upload a PDF file');
      setResumeFile(null);
    }
  };

  const handleJobDescriptionChange = (event) => {
    setJobDescription(event.target.value);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    
    if (!resumeFile || !jobDescription) {
      setError('Please upload a resume and enter a job description');
      return;
    }

    onLoadingStart();

    try {
      const formData = new FormData();
      formData.append('file', resumeFile);
      
      // Upload resume
      await axios.post(
        'http://localhost:5000/upload',
        formData,
        { headers: { 'Content-Type': 'multipart/form-data' } }
      );

      // Analyze resume
      const analyzeResponse = await axios.post(
        'http://localhost:5000/analyze',
        {
          resume_text: resumeFile.name,
          job_description: jobDescription
        }
      );

      setSuccess('Analysis completed successfully!');
      onAnalysisComplete(analyzeResponse.data);
      setError('');
    } catch (err) {
      setError('Error analyzing resume: ' + err.message);
      console.error('Error:', err);
    }
  };

  return (
    <div className="upload-dashboard">
      <form onSubmit={handleSubmit} className="upload-form">
        <div className="form-group">
          <label htmlFor="resume-upload">Upload Resume (PDF):</label>
          <input
            id="resume-upload"
            type="file"
            accept=".pdf"
            onChange={handleFileChange}
            required
          />
          {resumeFile && <p className="file-name">Selected: {resumeFile.name}</p>}
        </div>

        <div className="form-group">
          <label htmlFor="job-description">Job Description:</label>
          <textarea
            id="job-description"
            value={jobDescription}
            onChange={handleJobDescriptionChange}
            placeholder="Paste the job description here..."
            rows="8"
            required
          />
        </div>

        <button type="submit" className="submit-btn">Analyze Resume</button>
      </form>

      {error && <div className="error-message">{error}</div>}
      {success && <div className="success-message">{success}</div>}
    </div>
  );
};

export default UploadDashboard;
