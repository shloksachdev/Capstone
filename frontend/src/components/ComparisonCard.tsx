import React from 'react';
import './ComparisonCard.css';

interface OptionProps {
  title: string;
  source: string;
  description: string;
  pros: string[];
  cons: string[];
  onSelect: () => void;
}

export interface ComparisonCardProps {
  title: string;
  options: OptionProps[];
}

const ComparisonCard: React.FC<ComparisonCardProps> = ({ title, options }) => {
  return (
    <div className="comparison-container animate-fade-in">
      <div className="comparison-header">
        <h3 className="text-gradient">{title}</h3>
        <p className="subtitle">The Specialist Council has identified multiple paths forward.</p>
      </div>
      
      <div className="options-grid">
        {options.map((opt, idx) => (
          <div key={idx} className="glass-panel option-card">
            <div className="card-header">
              <h4>{opt.title}</h4>
              <span className="badge">{opt.source}</span>
            </div>
            <p className="description">{opt.description}</p>
            
            <div className="pros-cons">
              <div className="pros">
                <h5>Pros</h5>
                <ul>
                  {opt.pros.map((p, i) => <li key={i}>{p}</li>)}
                </ul>
              </div>
              <div className="cons">
                <h5>Cons</h5>
                <ul>
                  {opt.cons.map((c, i) => <li key={i}>{c}</li>)}
                </ul>
              </div>
            </div>
            
            <button className="btn btn-primary w-full mt-auto" onClick={opt.onSelect}>
              Select this Option
            </button>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ComparisonCard;
