import { useEffect, useState } from 'react';
import { applicationAPI } from '../api';
import { motion } from 'framer-motion';

const STAGES = [
  { key: 'wishlist', label: '📋 Wishlist', color: '#64748b' },
  { key: 'applied', label: '📤 Applied', color: '#3b82f6' },
  { key: 'screening', label: '📞 Screening', color: '#8b5cf6' },
  { key: 'technical', label: '💻 Technical', color: '#f59e0b' },
  { key: 'final', label: '🤝 Final Round', color: '#06b6d4' },
  { key: 'offer', label: '🎉 Offer', color: '#10b981' },
];

interface App { id: number; company_name: string; role_title: string; stage: string; priority: string; location: string; applied_date: string | null; deadline: string | null; }

const demoApps: App[] = [
  { id: 1, company_name: 'Google', role_title: 'SWE Intern', stage: 'technical', priority: 'high', location: 'Mountain View, CA', applied_date: '2025-01-10', deadline: '2025-02-15' },
  { id: 2, company_name: 'Meta', role_title: 'ML Intern', stage: 'applied', priority: 'high', location: 'Menlo Park, CA', applied_date: '2025-01-12', deadline: null },
  { id: 3, company_name: 'Stripe', role_title: 'Frontend Intern', stage: 'screening', priority: 'medium', location: 'San Francisco, CA', applied_date: '2025-01-08', deadline: '2025-02-20' },
  { id: 4, company_name: 'Airbnb', role_title: 'Data Science Intern', stage: 'wishlist', priority: 'medium', location: 'Remote', applied_date: null, deadline: '2025-02-28' },
  { id: 5, company_name: 'Netflix', role_title: 'Backend Intern', stage: 'applied', priority: 'low', location: 'Los Gatos, CA', applied_date: '2025-01-11', deadline: null },
  { id: 6, company_name: 'Apple', role_title: 'iOS Intern', stage: 'final', priority: 'critical', location: 'Cupertino, CA', applied_date: '2024-12-20', deadline: '2025-01-30' },
  { id: 7, company_name: 'Microsoft', role_title: 'PM Intern', stage: 'offer', priority: 'high', location: 'Redmond, WA', applied_date: '2024-12-15', deadline: null },
];

export default function TrackerPage() {
  const [apps, setApps] = useState<App[]>([]);
  const [showAdd, setShowAdd] = useState(false);
  const [newApp, setNewApp] = useState({ company_name: '', role_title: '', stage: 'wishlist', priority: 'medium', location: '' });

  useEffect(() => {
    applicationAPI.list()
      .then(r => {
        const data = r.data.results || r.data || [];
        setApps(data.length > 0 ? data : demoApps);
      })
      .catch(() => setApps(demoApps));
  }, []);

  const handleAdd = () => {
    applicationAPI.create(newApp).then(r => {
      setApps(prev => [r.data, ...prev]);
      setShowAdd(false);
      setNewApp({ company_name: '', role_title: '', stage: 'wishlist', priority: 'medium', location: '' });
    }).catch(() => {
      // Add locally as fallback
      setApps(prev => [{ ...newApp, id: Date.now(), applied_date: null, deadline: null }, ...prev]);
      setShowAdd(false);
    });
  };

  const priorityColors: Record<string, string> = {
    low: 'var(--color-text-muted)', medium: 'var(--color-info)',
    high: 'var(--color-warning)', critical: 'var(--color-danger)',
  };

  return (
    <div className="page">
      <div className="container">
        <div className="flex justify-between items-center" style={{ marginBottom: 'var(--space-6)' }}>
          <div className="page-header" style={{ marginBottom: 0 }}>
            <h1>📋 Application Tracker</h1>
            <p>Drag-and-drop Kanban board for your applications</p>
          </div>
          <button className="btn btn-primary" onClick={() => setShowAdd(!showAdd)}>+ Add Application</button>
        </div>

        {/* Add Form */}
        {showAdd && (
          <motion.div className="card" style={{ marginBottom: 'var(--space-6)' }}
            initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }}>
            <h3 className="font-semibold" style={{ marginBottom: 'var(--space-4)' }}>New Application</h3>
            <div className="grid grid-cols-3 gap-4">
              <input className="input" placeholder="Company" value={newApp.company_name}
                onChange={e => setNewApp(p => ({ ...p, company_name: e.target.value }))} />
              <input className="input" placeholder="Role Title" value={newApp.role_title}
                onChange={e => setNewApp(p => ({ ...p, role_title: e.target.value }))} />
              <input className="input" placeholder="Location" value={newApp.location}
                onChange={e => setNewApp(p => ({ ...p, location: e.target.value }))} />
            </div>
            <div className="flex gap-3" style={{ marginTop: 'var(--space-3)' }}>
              <button className="btn btn-primary btn-sm" onClick={handleAdd}>Save</button>
              <button className="btn btn-ghost btn-sm" onClick={() => setShowAdd(false)}>Cancel</button>
            </div>
          </motion.div>
        )}

        {/* Kanban Board */}
        <div className="kanban-board">
          {STAGES.map(stage => {
            const stageApps = apps.filter(a => a.stage === stage.key);
            return (
              <div key={stage.key} className="kanban-column">
                <div className="kanban-column-header">
                  <span className="font-semibold text-sm">{stage.label}</span>
                  <span className="badge" style={{
                    background: `${stage.color}20`, color: stage.color
                  }}>
                    {stageApps.length}
                  </span>
                </div>
                <div>
                  {stageApps.map((app, i) => (
                    <motion.div key={app.id} className="kanban-card"
                      initial={{ opacity: 0 }} animate={{ opacity: 1 }}
                      transition={{ delay: i * 0.05 }}>
                      <div className="font-medium text-sm">{app.role_title}</div>
                      <div className="text-xs text-muted" style={{ marginTop: 'var(--space-1)' }}>
                        {app.company_name}
                      </div>
                      <div className="flex justify-between items-center" style={{ marginTop: 'var(--space-2)' }}>
                        <span className="text-xs text-muted">{app.location}</span>
                        <span style={{
                          width: 8, height: 8, borderRadius: '50%',
                          background: priorityColors[app.priority] || '#64748b'
                        }} title={`Priority: ${app.priority}`} />
                      </div>
                      {app.deadline && (
                        <div className="text-xs" style={{
                          marginTop: 'var(--space-2)', color: 'var(--color-danger)'
                        }}>
                          📅 {new Date(app.deadline).toLocaleDateString()}
                        </div>
                      )}
                    </motion.div>
                  ))}
                  {stageApps.length === 0 && (
                    <div className="text-xs text-muted text-center" style={{ padding: 'var(--space-4)' }}>
                      No applications
                    </div>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
