import { useEffect, useState } from 'react';
import { jobAPI } from '../api';
import { motion } from 'framer-motion';

interface Job {
  id: number; title: string; type: string; location: string; is_remote: boolean;
  salary_min: number | null; salary_max: number | null; salary_currency: string;
  posted_at: string; application_deadline: string | null;
  company: { name: string; slug: string; logo_url: string; industry: string };
  tags: { id: number; name: string }[];
}

export default function JobsPage() {
  const [jobs, setJobs] = useState<Job[]>([]);
  const [search, setSearch] = useState('');
  const [filters, setFilters] = useState({ type: '', is_remote: '' });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadJobs();
  }, [filters]);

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

  const handleSearch = () => {
    if (!search.trim()) { loadJobs(); return; }
    setLoading(true);
    jobAPI.search(search)
      .then(r => setJobs(r.data.results || []))
      .catch(() => setJobs([]))
      .finally(() => setLoading(false));
  };

  const demoJobs: Job[] = [
    { id: 1, title: 'Software Engineering Intern', type: 'internship', location: 'San Francisco, CA', is_remote: false, salary_min: 8000, salary_max: 10000, salary_currency: 'USD', posted_at: '2025-01-15', application_deadline: '2025-02-15', company: { name: 'Google', slug: 'google', logo_url: '', industry: 'Technology' }, tags: [{ id: 1, name: 'Python' }, { id: 2, name: 'Go' }, { id: 3, name: 'Distributed Systems' }] },
    { id: 2, title: 'ML Research Intern', type: 'internship', location: 'Seattle, WA', is_remote: true, salary_min: 9000, salary_max: 12000, salary_currency: 'USD', posted_at: '2025-01-14', application_deadline: '2025-02-10', company: { name: 'Meta', slug: 'meta', logo_url: '', industry: 'Technology' }, tags: [{ id: 4, name: 'PyTorch' }, { id: 5, name: 'NLP' }] },
    { id: 3, title: 'Frontend Engineering Intern', type: 'internship', location: 'New York, NY', is_remote: false, salary_min: 7500, salary_max: 9500, salary_currency: 'USD', posted_at: '2025-01-13', application_deadline: '2025-02-20', company: { name: 'Stripe', slug: 'stripe', logo_url: '', industry: 'Fintech' }, tags: [{ id: 6, name: 'React' }, { id: 7, name: 'TypeScript' }] },
    { id: 4, title: 'Data Science Intern', type: 'internship', location: 'Remote', is_remote: true, salary_min: 7000, salary_max: 9000, salary_currency: 'USD', posted_at: '2025-01-12', application_deadline: null, company: { name: 'Airbnb', slug: 'airbnb', logo_url: '', industry: 'Travel' }, tags: [{ id: 8, name: 'Python' }, { id: 9, name: 'SQL' }, { id: 10, name: 'Tableau' }] },
  ];

  const displayJobs = jobs.length > 0 ? jobs : demoJobs;

  return (
    <div className="page">
      <div className="container">
        <div className="page-header">
          <h1>🔍 Find Your Next Opportunity</h1>
          <p>ML-matched internships and jobs tailored to your profile</p>
        </div>

        {/* Search & Filters */}
        <div className="flex gap-4 items-center" style={{ marginBottom: 'var(--space-6)' }}>
          <input className="input" placeholder="Search roles, companies, skills..."
            value={search} onChange={e => setSearch(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && handleSearch()}
            style={{ flex: 1 }} />
          <button className="btn btn-primary" onClick={handleSearch}>Search</button>
        </div>

        <div className="flex gap-3" style={{ marginBottom: 'var(--space-6)' }}>
          <div className="tabs">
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

        {/* Job Cards */}
        <div className="flex flex-col gap-4">
          {displayJobs.map((job, i) => (
            <motion.div key={job.id} className="card" style={{ cursor: 'pointer' }}
              initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.05 }}>
              <div className="flex justify-between items-center">
                <div>
                  <div className="flex items-center gap-3">
                    <div style={{
                      width: 44, height: 44, borderRadius: 'var(--radius-lg)',
                      background: 'linear-gradient(135deg, var(--color-primary), var(--color-accent))',
                      display: 'flex', alignItems: 'center', justifyContent: 'center',
                      fontWeight: 700, fontSize: 'var(--font-size-lg)', color: 'white'
                    }}>
                      {job.company.name[0]}
                    </div>
                    <div>
                      <h3 className="font-semibold">{job.title}</h3>
                      <div className="text-sm text-muted">{job.company.name} · {job.location}</div>
                    </div>
                  </div>
                  <div className="flex gap-2" style={{ marginTop: 'var(--space-3)' }}>
                    {job.tags.slice(0, 4).map(t => (
                      <span key={t.id} className="badge badge-primary">{t.name}</span>
                    ))}
                    {job.is_remote && <span className="badge badge-success">Remote</span>}
                    <span className="badge badge-info">{job.type}</span>
                  </div>
                </div>
                <div style={{ textAlign: 'right' }}>
                  {job.salary_min && (
                    <div className="font-semibold" style={{ color: 'var(--color-success)' }}>
                      ${job.salary_min.toLocaleString()} - ${job.salary_max?.toLocaleString()}/mo
                    </div>
                  )}
                  {job.application_deadline && (
                    <div className="text-xs text-muted" style={{ marginTop: 'var(--space-1)' }}>
                      Deadline: {new Date(job.application_deadline).toLocaleDateString()}
                    </div>
                  )}
                  <div style={{ marginTop: 'var(--space-3)' }}>
                    <button className="btn btn-primary btn-sm">Apply →</button>
                  </div>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  );
}
