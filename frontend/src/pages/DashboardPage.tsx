import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import { applicationAPI, jobAPI } from '../api';
import { motion } from 'framer-motion';

export default function DashboardPage() {
  const { user } = useAuth();
  const [stats, setStats] = useState<any>(null);

  useEffect(() => {
    applicationAPI.getStats().then(r => setStats(r.data)).catch(() => {});
  }, []);

  const quickStats = [
    { label: 'Total Applications', value: stats?.total || 0, icon: '📋', color: 'var(--color-primary-light)' },
    { label: 'In Progress', value: (stats?.by_stage?.screening || 0) + (stats?.by_stage?.technical || 0) + (stats?.by_stage?.final || 0), icon: '⚡', color: 'var(--color-accent)' },
    { label: 'Response Rate', value: `${stats?.response_rate || 0}%`, icon: '📈', color: 'var(--color-success)' },
    { label: 'Offers', value: stats?.by_stage?.offer || 0, icon: '🎉', color: 'var(--color-warning)' },
  ];

  return (
    <div className="page">
      <div className="container">
        <div className="page-header">
          <motion.h1 initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }}>
            Welcome back, {user?.username || 'Explorer'} 👋
          </motion.h1>
          <p>Here's your career dashboard overview</p>
        </div>

        {/* Quick Stats */}
        <div className="grid grid-cols-4 gap-6" style={{ marginBottom: 'var(--space-8)' }}>
          {quickStats.map((s, i) => (
            <motion.div
              key={s.label}
              className="stat-card"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.1 }}
            >
              <div style={{ fontSize: '2rem', marginBottom: 'var(--space-2)' }}>{s.icon}</div>
              <div className="stat-value" style={{ color: s.color }}>{s.value}</div>
              <div className="stat-label">{s.label}</div>
            </motion.div>
          ))}
        </div>

        {/* Quick Actions */}
        <div className="grid grid-cols-3 gap-6">
          <motion.div className="feature-card" initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.4 }}>
            <div className="feature-icon feature-icon-primary">🔍</div>
            <h3>Find Internships</h3>
            <p>Browse ML-matched opportunities tailored to your skills and preferences.</p>
            <Link to="/jobs" className="btn btn-primary btn-sm" style={{ marginTop: 'var(--space-4)' }}>
              Browse Jobs →
            </Link>
          </motion.div>

          <motion.div className="feature-card" initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.5 }}>
            <div className="feature-icon feature-icon-accent">📋</div>
            <h3>Track Applications</h3>
            <p>Manage your Kanban board, upload documents, and track interview stages.</p>
            <Link to="/tracker" className="btn btn-accent btn-sm" style={{ marginTop: 'var(--space-4)' }}>
              Open Tracker →
            </Link>
          </motion.div>

          <motion.div className="feature-card" initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.6 }}>
            <div className="feature-icon feature-icon-success">🏆</div>
            <h3>Join Hackathons</h3>
            <p>Discover events, form teams, and showcase your skills to recruiters.</p>
            <Link to="/hackathons" className="btn btn-secondary btn-sm" style={{ marginTop: 'var(--space-4)' }}>
              Explore Events →
            </Link>
          </motion.div>
        </div>

        {/* Pipeline Preview */}
        <motion.div
          style={{ marginTop: 'var(--space-8)' }}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.7 }}
        >
          <h2 style={{ fontSize: 'var(--font-size-xl)', fontWeight: 700, marginBottom: 'var(--space-4)' }}>
            Application Pipeline
          </h2>
          <div className="flex gap-4" style={{ overflowX: 'auto', paddingBottom: 'var(--space-4)' }}>
            {['Wishlist', 'Applied', 'Screening', 'Technical', 'Final', 'Offer'].map((stage, i) => {
              const stageKey = stage.toLowerCase().replace(' ', '_');
              const count = stats?.by_stage?.[stageKey] || 0;
              const colors = ['#64748b', '#3b82f6', '#8b5cf6', '#f59e0b', '#06b6d4', '#10b981'];
              return (
                <div key={stage} style={{
                  minWidth: '160px', padding: 'var(--space-4)',
                  background: 'var(--color-bg-card)', border: '1px solid var(--color-border)',
                  borderRadius: 'var(--radius-lg)', textAlign: 'center'
                }}>
                  <div style={{
                    fontSize: 'var(--font-size-2xl)', fontWeight: 800,
                    color: colors[i]
                  }}>{count}</div>
                  <div className="text-sm text-muted">{stage}</div>
                </div>
              );
            })}
          </div>
        </motion.div>
      </div>
    </div>
  );
}
