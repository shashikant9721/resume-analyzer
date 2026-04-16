import React from 'react';
import { Chart as ChartJS, ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement } from 'chart.js';
import { Pie, Bar } from 'react-chartjs-2';
import './ResultsChart.css';

ChartJS.register(ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement);

const ResultsChart = ({ results }) => {
  if (!results) return null;

  // Debug: Log component values
  console.log('Component values:', {
    similarity: results.similarity_component,
    keyword: results.keyword_component,
    skill: results.skill_component
  });

  const scoreData = {
    labels: ['Similarity', 'Keywords', 'Skills'],
    datasets: [
      {
        label: 'Score (%)',
        data: [
          results.similarity_component || 0,
          results.keyword_component || 0,
          results.skill_component || 0
        ],
        backgroundColor: ['#FF6384', '#36A2EB', '#FFCE56'],
        borderColor: ['#FF6384', '#36A2EB', '#FFCE56'],
        borderWidth: 2
      }
    ]
  };

  const barOptions = {
    indexAxis: 'y',
    responsive: true,
    plugins: {
      legend: {
        display: true,
        labels: {
          usePointStyle: true,
          padding: 15
        }
      },
      tooltip: {
        callbacks: {
          label: function(context) {
            return context.parsed.x.toFixed(2) + '%';
          }
        }
      }
    },
    scales: {
      x: {
        min: 0,
        max: 100,
        ticks: {
          callback: function(value) {
            return value + '%';
          },
          font: {
            size: 12
          }
        }
      }
    }
  };

  const atsScorePie = {
    labels: ['Match', 'Gap'],
    datasets: [
      {
        data: [results.ats_score || 0, 100 - (results.ats_score || 0)],
        backgroundColor: ['#4CAF50', '#E0E0E0'],
        borderColor: ['#4CAF50', '#E0E0E0'],
        borderWidth: 2
      }
    ]
  };

  return (
    <div className="results-container">
      <h2>Analysis Results</h2>
      
      <div className="score-display">
        <h3>ATS Score: <span className="score-value">{results.ats_score?.toFixed(2) || 0}/100</span></h3>
        {results.feedback && <p className="feedback">{results.feedback}</p>}
        {results.recommendation && <p className="recommendation">{results.recommendation}</p>}
      </div>

      <div className="charts">
        <div className="chart-wrapper">
          <h4>Component Breakdown</h4>
          <Bar data={scoreData} options={barOptions} />
        </div>

        <div className="chart-wrapper">
          <h4>Overall Match</h4>
          <Pie data={atsScorePie} />
        </div>
      </div>

      {results.candidate_skills && results.candidate_skills.length > 0 && (
        <div className="skills-section">
          <h4>Identified Skills</h4>
          <div className="skills-list">
            {results.candidate_skills.map((skill, index) => (
              <span key={index} className="skill-tag">{skill}</span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default ResultsChart;
