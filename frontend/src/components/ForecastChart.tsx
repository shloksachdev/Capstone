import React, { useState } from 'react';
import './ForecastChart.css';

export interface ForecastChartProps {
  initialHours: number;
  hourlyRate: number;
  fixedExpenses: number;
  variableExpenses: number;
}

const ForecastChart: React.FC<ForecastChartProps> = ({ 
  initialHours, 
  hourlyRate, 
  fixedExpenses, 
  variableExpenses 
}) => {
  const [hours, setHours] = useState(initialHours);

  const projectedIncome = hours * hourlyRate;
  const projectedNet = projectedIncome - fixedExpenses - variableExpenses;

  // Simple mock chart generation
  const weeks = [1, 2, 3, 4];
  const maxNet = Math.max(2000, projectedNet + 1000); // Dynamic scale

  return (
    <div className="forecast-container glass-panel animate-fade-in">
      <div className="forecast-header">
        <h3 className="text-gradient">Cashflow Projection</h3>
        <p className="subtitle">Adjust your expected gig hours to see how it impacts your net income.</p>
      </div>

      <div className="slider-section">
        <label htmlFor="hours-slider">
          Expected Weekly Hours: <span className="highlight">{hours} hrs</span>
        </label>
        <input 
          id="hours-slider"
          type="range" 
          min="0" 
          max="60" 
          value={hours} 
          onChange={(e) => setHours(parseInt(e.target.value))}
          className="slider"
        />
      </div>

      <div className="summary-stats flex-between">
        <div className="stat-box">
          <span>Projected Income</span>
          <h4 className="income">${projectedIncome.toFixed(2)}</h4>
        </div>
        <div className="stat-box">
          <span>Total Expenses</span>
          <h4 className="expense">${(fixedExpenses + variableExpenses).toFixed(2)}</h4>
        </div>
        <div className="stat-box">
          <span>Net Cashflow</span>
          <h4 className={projectedNet >= 0 ? 'income' : 'expense'}>
            ${projectedNet.toFixed(2)}
          </h4>
        </div>
      </div>

      <div className="chart-area">
        {weeks.map(week => {
          const weekNet = projectedNet / 4;
          const barHeight = Math.max(10, Math.min(100, (Math.abs(weekNet) / maxNet) * 100 * 4));
          const isPositive = weekNet >= 0;

          return (
            <div key={week} className="bar-column">
              <div 
                className={`bar ${isPositive ? 'bar-positive' : 'bar-negative'}`}
                style={{ height: `${barHeight}%` }}
              >
                <span className="tooltip">${weekNet.toFixed(2)}</span>
              </div>
              <span className="week-label">W{week}</span>
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default ForecastChart;
