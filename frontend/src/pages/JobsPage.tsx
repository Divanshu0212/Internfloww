import { useEffect, useState } from 'react';
import { jobAPI, applicationAPI } from '../api';
import { motion, AnimatePresence } from 'framer-motion';

interface Job {
  id: number; title: string; type: string; location: string; is_remote: boolean;
  salary_min: number | null; salary_max: number | null; salary_currency: string;
  posted_at: string; application_deadline: string | null; application_url: string;
  company: { name: string; slug: string; logo_url: string; industry: string };
  tags: { id: number; name: string }[];
}

interface Application {
  id: number; role_title: string; company_name: string; stage: string;
  location: string; application_url: string; created_at: string;
}

export default function JobsPage() {
  const [activeTab, setActiveTab] = useState<'explore' | 'matched' | 'applications'>('explore');
  const [jobs, setJobs] = useState<Job[]>([]);
  const [applications, setApplications] = useState<Application[]>([]);
  const [search, setSearch] = useState('');
  const [filters, setFilters] = useState({ type: '', is_remote: '' });
  const [loading, setLoading] = useState(true);
  const [applyingJob, setApplyingJob] = useState<Job | null>(null);

  useEffect(() => {
    if (activeTab === 'explore') loadJobs();
    else if (activeTab === 'matched') loadRecommendations();
    else if (activeTab === 'applications') loadApplications();
  }, [activeTab, filters]);

  const loadJobs = () => {
    setLoading(true);
    const params: any = {};
    if (filters.type) params.type = filters.type;
    if (filters.is_remote) params.is_remote = filters.is_remote;
    jobAPI.list(params)
      .then(r => setJobs(r.data.results || r.data || []))
      .catch(() => setJobs([]))
      .finally(() => setLoading(false));
  };

  const loadRecommendations = () => {
    setLoading(true);
    jobAPI.getRecommended()
      .then(r => setJobs(r.data.results || r.data || []))
      .catch(() => setJobs([]))
      .finally(() => setLoading(false));
  };

  const loadApplications = () => {
    setLoading(true);
    applicationAPI.list()
      .then(r => setApplications(r.data.results || r.data || []))
      .catch(() => setApplications([]))
      .finally(() => setLoading(false));
  };

  const handleSearch = () => {
    if (!search.trim()) { loadJobs(); return; }
    setLoading(true);
    jobAPI.search(search)
      .then(r => setJobs(r.data.results || []))
      .catch(() => setJobs([]))
      .finally(() => setLoading(false));
  };

  const handleApply = async (job: Job) => {
    try {
      await applicationAPI.create({
        job_id: job.id,
        company_name: job.company.name,
        role_title: job.title,
        location: job.location,
        is_remote: job.is_remote,
        application_url: job.application_url,
        stage: 'applied' // Or 'bookmarked'
      });
      alert(`Successfully tracked application for ${job.title}!`);
      if (job.application_url) {
        window.open(job.application_url, '_blank');
      }
    } catch (e) {
      alert("Failed to save application to tracker.");
    } finally {
      setApplyingJob(null);
    }
  };

  const tabStyle = "px-4 py-2 font-medium text-sm rounded-md cursor-pointer transition-colors";

  return (
    <div className="page">
      <div className="container">
        <div className="page-header">
          <h1>🔍 Opportunities</h1>
          <p>Find, track, and get matched with ML-powered job recommendations.</p>
        </div>

        {/* Top Navigation Tabs */}
        <div className="flex gap-2" style={{ marginBottom: 'var(--space-6)', borderBottom: '1px solid var(--color-border)', paddingBottom: 'var(--space-2)' }}>
          <button className={`${tabStyle} ${activeTab === 'explore' ? 'bg-[var(--color-primary)] text-white' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('explore')}>
            🌐 Explore Roles
          </button>
          <button className={`${tabStyle} ${activeTab === 'matched' ? 'bg-[var(--color-accent)] text-white' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('matched')}>
            ✨ Matched For Me
          </button>
          <button className={`${tabStyle} ${activeTab === 'applications' ? 'bg-gray-700 text-white' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('applications')}>
            📋 My Applications
          </button>
        </div>

        {(activeTab === 'explore' || activeTab === 'matched') && (
          <>
            {activeTab === 'explore' && (
              <div className="flex gap-4 items-center" style={{ marginBottom: 'var(--space-6)' }}>
                <input className="input" placeholder="Search roles, companies, skills..."
                  value={search} onChange={e => setSearch(e.target.value)}
                  onKeyDown={e => e.key === 'Enter' && handleSearch()}
                  style={{ flex: 1 }} />
                <button className="btn btn-primary" onClick={handleSearch}>Search</button>
              </div>
            )}

            <div className="flex gap-3" style={{ marginBottom: 'var(--space-6)' }}>
              <div className="tabs" style={{ display: 'inline-flex' }}>
                {['All', 'Internship', 'Full-Time', 'Part-Time'].map(t => (
                  <button key={t} className={`tab ${(filters.type === t.toLowerCase().replace('-', '_') || (!filters.type && t === 'All')) ? 'active' : ''}`}
                    onClick={() => setFilters(prev => ({ ...prev, type: t === 'All' ? '' : t.toLowerCase().replace('-', '_') }))}>
                    {t}
                  </button>
                ))}
              </div>
              <button className={`btn ${filters.is_remote === 'true' ? 'btn-accent' : 'btn-ghost'} btn-sm`}
                onClick={() => setFilters(prev => ({ ...prev, is_remote: prev.is_remote === 'true' ? '' : 'true' }))}>
                🏠 Remote Only
              </button>
            </div>

            {loading ? <div style={{ textAlign: 'center', padding: 'var(--space-8)' }}>Loading jobs...</div> : (
              <div className="flex flex-col gap-4">
                {jobs.length === 0 ? <p className="text-center text-muted">No jobs found.</p> : jobs.map((job, i) => (
                  <motion.div key={job.id} className="card" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.05 }}>
                    <div className="flex justify-between items-center">
                      <div>
                        <div className="flex items-center gap-3">
                          <div style={{
                            width: 44, height: 44, borderRadius: 'var(--radius-lg)',
                            background: 'linear-gradient(135deg, var(--color-primary), var(--color-accent))',
                            display: 'flex', alignItems: 'center', justifyContent: 'center',
                            fontWeight: 700, fontSize: 'var(--font-size-lg)', color: 'white'
                          }}>
                            {job.company?.name?.[0] || 'C'}
                          </div>
                          <div>
                            <h3 className="font-semibold">{job.title}</h3>
                            <div className="text-sm text-muted">{job.company?.name} · {job.location}</div>
                          </div>
                        </div>
                        <div className="flex gap-2" style={{ marginTop: 'var(--space-3)' }}>
                          {(job.tags || []).slice(0, 4).map(t => (
                            <span key={t.id} className="badge badge-primary">{t.name}</span>
                          ))}
                          {job.is_remote && <span className="badge badge-success">Remote</span>}
                          <span className="badge badge-info">{job.type}</span>
                        </div>
                      </div>
                      <div style={{ textAlign: 'right' }}>
                        {job.salary_min && (
                          <div className="font-semibold" style={{ color: 'var(--color-success)' }}>
                            ${Number(job.salary_min).toLocaleString()} - ${Number(job.salary_max)?.toLocaleString()}/mo
                          </div>
                        )}
                        {job.application_deadline && (
                          <div className="text-xs text-muted" style={{ marginTop: 'var(--space-1)' }}>
                            Deadline: {new Date(job.application_deadline).toLocaleDateString()}
                          </div>
                        )}
                        <div style={{ marginTop: 'var(--space-3)' }}>
                          <button className="btn btn-primary btn-sm" onClick={() => setApplyingJob(job)}>Start Application</button>
                        </div>
                      </div>
                    </div>
                  </motion.div>
                ))}
              </div>
            )}
          </>
        )}

        {activeTab === 'applications' && (
          <div className="flex flex-col gap-4">
            {loading ? <div style={{ textAlign: 'center', padding: 'var(--space-8)' }}>Loading applications...</div> : (
              applications.length === 0 ? <div className="text-center text-muted card p-10">You haven't tracked any applications yet.</div> : applications.map((app, i) => (
                <motion.div key={app.id} className="card" initial={{ opacity: 0, x: -10 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: i * 0.05 }}>
                  <div className="flex justify-between items-center">
                    <div>
                      <h3 className="font-semibold">{app.role_title}</h3>
                      <div className="text-sm text-muted">{app.company_name} · {app.location}</div>
                    </div>
                    <div style={{ textAlign: 'right' }}>
                      <span className="badge badge-warning" style={{ textTransform: 'capitalize' }}>Status: {app.stage.replace('_', ' ')}</span>
                      <div className="text-xs text-muted" style={{ marginTop: 'var(--space-1)' }}>Applied: {new Date(app.created_at).toLocaleDateString()}</div>
                      {app.application_url && <a href={app.application_url} target="_blank" rel="noreferrer" className="text-xs text-primary" style={{ display: 'block', marginTop: 'var(--space-1)' }}>View Portal ↗</a>}
                    </div>
                  </div>
                </motion.div>
              ))
            )}
          </div>
        )}

        {/* Apply Modal */}
        <AnimatePresence>
          {applyingJob && (
            <div style={{ position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.6)', display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 1000 }} onClick={() => setApplyingJob(null)}>
              <motion.div initial={{ opacity: 0, scale: 0.95 }} animate={{ opacity: 1, scale: 1 }} exit={{ opacity: 0, scale: 0.95 }}
                className="card" style={{ maxWidth: 500, width: '90%', background: 'var(--color-bg)' }} onClick={e => e.stopPropagation()}>
                <h2 style={{ marginBottom: 'var(--space-4)' }}>Apply to {applyingJob.company?.name}</h2>
                <p className="text-muted" style={{ marginBottom: 'var(--space-6)' }}>
                  You are about to apply for the <strong>{applyingJob.title}</strong> role. This will add the job to your Application Tracker. If an external portal was specified by the company, you will be redirected there.
                </p>
                <div className="flex gap-3 justify-end">
                  <button className="btn btn-ghost" onClick={() => setApplyingJob(null)}>Cancel</button>
                  <button className="btn btn-primary" onClick={() => handleApply(applyingJob)}>Confirm & Continue ↗</button>
                </div>
              </motion.div>
            </div>
          )}
        </AnimatePresence>

      </div>
    </div>
  );
}
