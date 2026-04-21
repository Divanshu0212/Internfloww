import { useState } from 'react';
import { motion } from 'framer-motion';

const demoForums = [
  { slug: 'google', name: 'Google', threads: 342, subscribers: 12500, industry: 'Technology' },
  { slug: 'meta', name: 'Meta', threads: 287, subscribers: 9800, industry: 'Technology' },
  { slug: 'apple', name: 'Apple', threads: 198, subscribers: 8500, industry: 'Technology' },
  { slug: 'stripe', name: 'Stripe', threads: 156, subscribers: 5200, industry: 'Fintech' },
  { slug: 'netflix', name: 'Netflix', threads: 134, subscribers: 4800, industry: 'Entertainment' },
  { slug: 'airbnb', name: 'Airbnb', threads: 112, subscribers: 3900, industry: 'Travel' },
];

const demoReviews = [
  { company: 'Google', role: 'SWE Intern', difficulty: 8, result: 'offer', rounds: 4, tip: 'Focus on system design and behavioral questions. The Googleyness round matters more than you think.' },
  { company: 'Meta', role: 'ML Intern', difficulty: 9, result: 'rejected', rounds: 3, tip: 'Prepare for live coding — they expect clean, bug-free code. Know your ML fundamentals inside out.' },
  { company: 'Stripe', role: 'Backend Intern', difficulty: 7, result: 'offer', rounds: 3, tip: 'API design questions are common. They value pragmatic engineering over clever solutions.' },
];

export default function CommunityPage() {
  const [activeTab, setActiveTab] = useState('forums');

  return (
    <div className="page">
      <div className="container">
        <div className="page-header">
          <h1>🤝 Community & Insights</h1>
          <p>Real experiences from real interns. Anonymous reviews, salary data, and insider intelligence.</p>
        </div>

        <div className="tabs" style={{ marginBottom: 'var(--space-6)', display: 'inline-flex' }}>
          {['forums', 'reviews', 'salary'].map(t => (
            <button key={t} className={`tab ${activeTab === t ? 'active' : ''}`}
              onClick={() => setActiveTab(t)}>
              {t === 'forums' ? '💬 Forums' : t === 'reviews' ? '📝 Interview Reports' : '💰 Salary Data'}
            </button>
          ))}
        </div>

        {activeTab === 'forums' && (
          <div className="grid grid-cols-3 gap-4">
            {demoForums.map((f, i) => (
              <motion.div key={f.slug} className="card" style={{ cursor: 'pointer' }}
                initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05 }}>
                <div className="flex items-center gap-3" style={{ marginBottom: 'var(--space-3)' }}>
                  <div style={{
                    width: 40, height: 40, borderRadius: 'var(--radius-lg)',
                    background: `linear-gradient(135deg, hsl(${i * 50}, 70%, 50%), hsl(${i * 50 + 30}, 70%, 40%))`,
                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                    fontWeight: 700, color: 'white'
                  }}>{f.name[0]}</div>
                  <div>
                    <div className="font-semibold">{f.name}</div>
                    <div className="text-xs text-muted">{f.industry}</div>
                  </div>
                </div>
                <div className="flex justify-between text-sm text-muted">
                  <span>💬 {f.threads} threads</span>
                  <span>👥 {f.subscribers.toLocaleString()}</span>
                </div>
              </motion.div>
            ))}
          </div>
        )}

        {activeTab === 'reviews' && (
          <div className="flex flex-col gap-4">
            {demoReviews.map((r, i) => (
              <motion.div key={i} className="card"
                initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05 }}>
                <div className="flex justify-between items-center" style={{ marginBottom: 'var(--space-3)' }}>
                  <div>
                    <h3 className="font-semibold">{r.role} at {r.company}</h3>
                    <div className="text-sm text-muted">{r.rounds} rounds · Difficulty: {r.difficulty}/10</div>
                  </div>
                  <span className={`badge ${r.result === 'offer' ? 'badge-success' : 'badge-danger'}`}>
                    {r.result === 'offer' ? '✅ Offer' : '❌ Rejected'}
                  </span>
                </div>
                <p className="text-sm" style={{ color: 'var(--color-text-secondary)' }}>💡 {r.tip}</p>
              </motion.div>
            ))}
          </div>
        )}

        {activeTab === 'salary' && (
          <div className="grid grid-cols-2 gap-4">
            {[
              { company: 'Google', role: 'SWE Intern', salary: '$10,500/mo', location: 'Mountain View', extras: '+$9K housing' },
              { company: 'Meta', role: 'SWE Intern', salary: '$10,000/mo', location: 'Menlo Park', extras: '+$3K signing' },
              { company: 'Apple', role: 'ML Intern', salary: '$9,800/mo', location: 'Cupertino', extras: '+Housing stipend' },
              { company: 'Stripe', role: 'Backend Intern', salary: '$9,500/mo', location: 'San Francisco', extras: '+$2K relocation' },
              { company: 'Netflix', role: 'SWE Intern', salary: '$11,000/mo', location: 'Los Gatos', extras: 'No extras' },
              { company: 'Airbnb', role: 'Data Intern', salary: '$9,000/mo', location: 'Remote', extras: '+$500 WFH stipend' },
            ].map((s, i) => (
              <motion.div key={i} className="card"
                initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05 }}>
                <div className="flex justify-between items-center">
                  <div>
                    <div className="font-semibold">{s.role} at {s.company}</div>
                    <div className="text-xs text-muted">{s.location}</div>
                  </div>
                  <div style={{ textAlign: 'right' }}>
                    <div className="font-bold" style={{ color: 'var(--color-success)', fontSize: 'var(--font-size-lg)' }}>{s.salary}</div>
                    <div className="text-xs text-muted">{s.extras}</div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
