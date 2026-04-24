import { useState, useEffect } from 'react';
import { useAuth } from '../AuthContext';
import { jobAPI, hackathonAPI } from '../api';
import { motion, AnimatePresence } from 'framer-motion';

interface JobForm {
  title: string; description: string; requirements: string; responsibilities: string;
  benefits: string; type: string; experience_level: string; location: string;
  is_remote: boolean; salary_min: string; salary_max: string; salary_currency: string;
  salary_period: string; application_url: string; application_email: string;
  application_deadline: string; start_date: string; duration: string;
  openings_count: string; tag_names: string; company_name: string;
  qualifications: string;
}

interface HackathonForm {
  title: string; slug: string; description: string; short_description: string;
  organizer_name: string; website_url: string; registration_url: string;
  format: string; location: string; timezone: string;
  start_date: string; end_date: string; registration_deadline: string;
  max_participants: string; max_team_size: string; min_team_size: string;
  eligibility: string; prize_pool: string; prize_currency: string;
  contact_email: string; tag_names: string; rules: string;
}

const emptyJob: JobForm = {
  title: '', description: '', requirements: '', responsibilities: '',
  benefits: '', type: 'internship', experience_level: 'entry', location: '',
  is_remote: false, salary_min: '', salary_max: '', salary_currency: 'USD',
  salary_period: 'monthly', application_url: '', application_email: '',
  application_deadline: '', start_date: '', duration: '',
  openings_count: '1', tag_names: '', company_name: '',
  qualifications: '',
};

const emptyHackathon: HackathonForm = {
  title: '', slug: '', description: '', short_description: '',
  organizer_name: '', website_url: '', registration_url: '',
  format: 'virtual', location: '', timezone: 'UTC',
  start_date: '', end_date: '', registration_deadline: '',
  max_participants: '', max_team_size: '4', min_team_size: '1',
  eligibility: 'open', prize_pool: '', prize_currency: 'USD',
  contact_email: '', tag_names: '', rules: '',
};

export default function CompanyDashboardPage() {
  const { user } = useAuth();
  const [activeTab, setActiveTab] = useState<'overview' | 'post-job' | 'post-hackathon' | 'my-jobs' | 'my-hackathons'>('overview');
  const [myJobs, setMyJobs] = useState<any[]>([]);
  const [myHackathons, setMyHackathons] = useState<any[]>([]);
  const [jobForm, setJobForm] = useState<JobForm>({ ...emptyJob, company_name: user?.company_name || '' });
  const [hackathonForm, setHackathonForm] = useState<HackathonForm>({ ...emptyHackathon, organizer_name: user?.company_name || '' });
  const [successMsg, setSuccessMsg] = useState('');
  const [errorMsg, setErrorMsg] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadMyJobs();
    loadMyHackathons();
  }, []);

  const loadMyJobs = async () => {
    try {
      const res = await jobAPI.getMyJobs();
      setMyJobs(res.data.results || res.data || []);
    } catch { setMyJobs([]); }
  };

  const loadMyHackathons = async () => {
    try {
      const res = await hackathonAPI.getMyHackathons();
      setMyHackathons(res.data.results || res.data || []);
    } catch { setMyHackathons([]); }
  };

  const handlePostJob = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true); setErrorMsg(''); setSuccessMsg('');
    try {
      const payload: any = {
        ...jobForm,
        tag_names: jobForm.tag_names ? jobForm.tag_names.split(',').map(t => t.trim()).filter(Boolean) : [],
        qualifications: jobForm.qualifications ? jobForm.qualifications.split('\n').filter(Boolean) : [],
        salary_min: jobForm.salary_min ? Number(jobForm.salary_min) : null,
        salary_max: jobForm.salary_max ? Number(jobForm.salary_max) : null,
        openings_count: Number(jobForm.openings_count) || 1,
        application_deadline: jobForm.application_deadline || null,
        start_date: jobForm.start_date || null,
      };
      await jobAPI.create(payload);
      setSuccessMsg('🎉 Job posted successfully!');
      setJobForm({ ...emptyJob, company_name: user?.company_name || '' });
      loadMyJobs();
    } catch (err: any) {
      const data = err.response?.data;
      const errorStr = data ? Object.entries(data).map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join(', ') : v}`).join(' | ') : 'Failed to post job';
      setErrorMsg(errorStr);
    } finally { setLoading(false); }
  };

  const handlePostHackathon = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true); setErrorMsg(''); setSuccessMsg('');
    try {
      const payload: any = {
        ...hackathonForm,
        slug: hackathonForm.slug || hackathonForm.title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''),
        tag_names: hackathonForm.tag_names ? hackathonForm.tag_names.split(',').map(t => t.trim()).filter(Boolean) : [],
        prize_pool: hackathonForm.prize_pool ? Number(hackathonForm.prize_pool) : null,
        max_participants: hackathonForm.max_participants ? Number(hackathonForm.max_participants) : null,
        max_team_size: Number(hackathonForm.max_team_size) || 4,
        min_team_size: Number(hackathonForm.min_team_size) || 1,
        registration_deadline: hackathonForm.registration_deadline || null,
      };
      await hackathonAPI.create(payload);
      setSuccessMsg('🎉 Hackathon created successfully!');
      setHackathonForm({ ...emptyHackathon, organizer_name: user?.company_name || '' });
      loadMyHackathons();
    } catch (err: any) {
      const data = err.response?.data;
      const errorStr = data ? Object.entries(data).map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join(', ') : v}`).join(' | ') : 'Failed to create hackathon';
      setErrorMsg(errorStr);
    } finally { setLoading(false); }
  };

  const updateJob = (field: keyof JobForm, value: any) =>
    setJobForm(prev => ({ ...prev, [field]: value }));

  const updateHackathon = (field: keyof HackathonForm, value: any) =>
    setHackathonForm(prev => ({ ...prev, [field]: value }));

  const labelStyle: React.CSSProperties = {
    marginBottom: 'var(--space-1)', display: 'block',
    color: 'var(--color-text-secondary)', fontSize: 'var(--font-size-sm)', fontWeight: 500,
  };

  const sectionTitle: React.CSSProperties = {
    fontSize: 'var(--font-size-lg)', fontWeight: 700, marginBottom: 'var(--space-4)',
    paddingBottom: 'var(--space-3)', borderBottom: '1px solid var(--color-border)',
  };

  return (
    <div className="page"><div className="container">
      <div className="page-header">
        <h1>🏢 Company Dashboard</h1>
        <p>Welcome, {user?.company_name || user?.username}! Manage your listings.</p>
      </div>

      {/* Tabs */}
      <div className="tabs" style={{ marginBottom: 'var(--space-6)', display: 'inline-flex' }}>
        {([
          { key: 'overview' as const, label: '📊 Overview' },
          { key: 'post-job' as const, label: '➕ Post Job' },
          { key: 'post-hackathon' as const, label: '🏆 Post Hackathon' },
          { key: 'my-jobs' as const, label: `📋 My Jobs (${myJobs.length})` },
          { key: 'my-hackathons' as const, label: `🎯 My Hackathons (${myHackathons.length})` },
        ]).map(t => (
          <button key={t.key} className={`tab ${activeTab === t.key ? 'active' : ''}`}
            onClick={() => { setActiveTab(t.key); setSuccessMsg(''); setErrorMsg(''); }}>
            {t.label}
          </button>
        ))}
      </div>

      {/* Status Messages */}
      <AnimatePresence>
        {successMsg && (
          <motion.div initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }}
            style={{ padding: 'var(--space-4)', background: 'rgba(16, 185, 129, 0.1)', border: '1px solid rgba(16, 185, 129, 0.3)', borderRadius: 'var(--radius-md)', color: 'var(--color-success)', marginBottom: 'var(--space-4)', fontSize: 'var(--font-size-sm)' }}>
            {successMsg}
          </motion.div>
        )}
        {errorMsg && (
          <motion.div initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }}
            style={{ padding: 'var(--space-4)', background: 'rgba(239, 68, 68, 0.1)', border: '1px solid rgba(239, 68, 68, 0.3)', borderRadius: 'var(--radius-md)', color: 'var(--color-danger)', marginBottom: 'var(--space-4)', fontSize: 'var(--font-size-sm)' }}>
            {errorMsg}
          </motion.div>
        )}
      </AnimatePresence>

      {/* Overview */}
      {activeTab === 'overview' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
          <div className="grid grid-cols-4 gap-4" style={{ marginBottom: 'var(--space-6)' }}>
            <div className="stat-card"><div className="stat-value">{myJobs.length}</div><div className="stat-label">Active Jobs</div></div>
            <div className="stat-card"><div className="stat-value">{myHackathons.length}</div><div className="stat-label">Hackathons</div></div>
            <div className="stat-card"><div className="stat-value">{myJobs.reduce((sum: number, j: any) => sum + (j.applications_count || 0), 0)}</div><div className="stat-label">Total Applications</div></div>
            <div className="stat-card"><div className="stat-value">{myJobs.reduce((sum: number, j: any) => sum + (j.views_count || 0), 0)}</div><div className="stat-label">Total Views</div></div>
          </div>
          <div className="grid grid-cols-2 gap-4">
            <button className="feature-card" onClick={() => setActiveTab('post-job')} style={{ textAlign: 'left', cursor: 'pointer' }}>
              <div className="feature-icon feature-icon-primary">💼</div>
              <h3>Post a New Job</h3>
              <p>Create a job listing to attract top talent.</p>
            </button>
            <button className="feature-card" onClick={() => setActiveTab('post-hackathon')} style={{ textAlign: 'left', cursor: 'pointer' }}>
              <div className="feature-icon feature-icon-accent">🏆</div>
              <h3>Host a Hackathon</h3>
              <p>Create and manage your hackathon events.</p>
            </button>
          </div>
        </motion.div>
      )}

      {/* Post Job Form */}
      {activeTab === 'post-job' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
          <form onSubmit={handlePostJob}>
            <div className="card" style={{ marginBottom: 'var(--space-4)' }}>
              <h3 style={sectionTitle}>📋 Job Details</h3>
              <div className="flex flex-col gap-4">
                <div className="grid grid-cols-2 gap-4">
                  <div><label style={labelStyle}>Job Title *</label><input className="input" placeholder="Software Engineering Intern" value={jobForm.title} onChange={e => updateJob('title', e.target.value)} required /></div>
                  <div><label style={labelStyle}>Company Name *</label><input className="input" placeholder="Your Company" value={jobForm.company_name} onChange={e => updateJob('company_name', e.target.value)} required /></div>
                </div>
                <div className="grid grid-cols-3 gap-4">
                  <div><label style={labelStyle}>Type</label><select className="input" value={jobForm.type} onChange={e => updateJob('type', e.target.value)}><option value="internship">Internship</option><option value="full_time">Full-Time</option><option value="part_time">Part-Time</option><option value="co_op">Co-Op</option><option value="contract">Contract</option></select></div>
                  <div><label style={labelStyle}>Experience</label><select className="input" value={jobForm.experience_level} onChange={e => updateJob('experience_level', e.target.value)}><option value="entry">Entry Level</option><option value="mid">Mid Level</option><option value="senior">Senior Level</option></select></div>
                  <div><label style={labelStyle}>Openings</label><input className="input" type="number" min="1" value={jobForm.openings_count} onChange={e => updateJob('openings_count', e.target.value)} /></div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div><label style={labelStyle}>Location *</label><input className="input" placeholder="San Francisco, CA" value={jobForm.location} onChange={e => updateJob('location', e.target.value)} required /></div>
                  <div style={{ display: 'flex', alignItems: 'flex-end' }}>
                    <label style={{ display: 'flex', alignItems: 'center', gap: 'var(--space-2)', cursor: 'pointer', color: 'var(--color-text)' }}>
                      <input type="checkbox" checked={jobForm.is_remote} onChange={e => updateJob('is_remote', e.target.checked)} style={{ width: 18, height: 18, accentColor: 'var(--color-primary)' }} />
                      🏠 Remote position
                    </label>
                  </div>
                </div>
                <div><label style={labelStyle}>Description *</label><textarea className="input" rows={4} placeholder="Describe the role..." value={jobForm.description} onChange={e => updateJob('description', e.target.value)} required style={{ resize: 'vertical' }} /></div>
                <div className="grid grid-cols-2 gap-4">
                  <div><label style={labelStyle}>Requirements</label><textarea className="input" rows={3} placeholder="List requirements..." value={jobForm.requirements} onChange={e => updateJob('requirements', e.target.value)} style={{ resize: 'vertical' }} /></div>
                  <div><label style={labelStyle}>Responsibilities</label><textarea className="input" rows={3} placeholder="List responsibilities..." value={jobForm.responsibilities} onChange={e => updateJob('responsibilities', e.target.value)} style={{ resize: 'vertical' }} /></div>
                </div>
                <div><label style={labelStyle}>Qualifications (one per line)</label><textarea className="input" rows={3} placeholder="BS in Computer Science&#10;1+ years of experience&#10;Strong problem-solving skills" value={jobForm.qualifications} onChange={e => updateJob('qualifications', e.target.value)} style={{ resize: 'vertical' }} /></div>
                <div><label style={labelStyle}>Benefits & Perks</label><textarea className="input" rows={2} placeholder="Health insurance, free lunch, stock options..." value={jobForm.benefits} onChange={e => updateJob('benefits', e.target.value)} style={{ resize: 'vertical' }} /></div>
              </div>
            </div>

            <div className="card" style={{ marginBottom: 'var(--space-4)' }}>
              <h3 style={sectionTitle}>💰 Compensation & Timeline</h3>
              <div className="flex flex-col gap-4">
                <div className="grid grid-cols-4 gap-4">
                  <div><label style={labelStyle}>Min Salary</label><input className="input" type="number" placeholder="5000" value={jobForm.salary_min} onChange={e => updateJob('salary_min', e.target.value)} /></div>
                  <div><label style={labelStyle}>Max Salary</label><input className="input" type="number" placeholder="10000" value={jobForm.salary_max} onChange={e => updateJob('salary_max', e.target.value)} /></div>
                  <div><label style={labelStyle}>Currency</label><select className="input" value={jobForm.salary_currency} onChange={e => updateJob('salary_currency', e.target.value)}><option value="USD">USD</option><option value="EUR">EUR</option><option value="GBP">GBP</option><option value="INR">INR</option></select></div>
                  <div><label style={labelStyle}>Period</label><select className="input" value={jobForm.salary_period} onChange={e => updateJob('salary_period', e.target.value)}><option value="hourly">Hourly</option><option value="monthly">Monthly</option><option value="yearly">Yearly</option></select></div>
                </div>
                <div className="grid grid-cols-3 gap-4">
                  <div><label style={labelStyle}>Deadline</label><input className="input" type="datetime-local" value={jobForm.application_deadline} onChange={e => updateJob('application_deadline', e.target.value)} /></div>
                  <div><label style={labelStyle}>Start Date</label><input className="input" type="date" value={jobForm.start_date} onChange={e => updateJob('start_date', e.target.value)} /></div>
                  <div><label style={labelStyle}>Duration</label><input className="input" placeholder="3 months" value={jobForm.duration} onChange={e => updateJob('duration', e.target.value)} /></div>
                </div>
              </div>
            </div>

            <div className="card" style={{ marginBottom: 'var(--space-4)' }}>
              <h3 style={sectionTitle}>🔗 Application & Tags</h3>
              <div className="flex flex-col gap-4">
                <div className="grid grid-cols-2 gap-4">
                  <div><label style={labelStyle}>Application URL</label><input className="input" placeholder="https://careers.company.com/apply" value={jobForm.application_url} onChange={e => updateJob('application_url', e.target.value)} /></div>
                  <div><label style={labelStyle}>Application Email</label><input className="input" type="email" placeholder="hiring@company.com" value={jobForm.application_email} onChange={e => updateJob('application_email', e.target.value)} /></div>
                </div>
                <div><label style={labelStyle}>Tags (comma-separated)</label><input className="input" placeholder="python, react, machine learning, aws" value={jobForm.tag_names} onChange={e => updateJob('tag_names', e.target.value)} /></div>
              </div>
            </div>

            <button type="submit" className="btn btn-primary btn-lg" disabled={loading} style={{ width: '100%' }}>
              {loading ? 'Posting...' : '🚀 Post Job'}
            </button>
          </form>
        </motion.div>
      )}

      {/* Post Hackathon Form */}
      {activeTab === 'post-hackathon' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
          <form onSubmit={handlePostHackathon}>
            <div className="card" style={{ marginBottom: 'var(--space-4)' }}>
              <h3 style={sectionTitle}>🏆 Hackathon Details</h3>
              <div className="flex flex-col gap-4">
                <div className="grid grid-cols-2 gap-4">
                  <div><label style={labelStyle}>Title *</label><input className="input" placeholder="AI Innovation Challenge 2026" value={hackathonForm.title} onChange={e => updateHackathon('title', e.target.value)} required /></div>
                  <div><label style={labelStyle}>Organizer Name *</label><input className="input" placeholder={user?.company_name || 'Your Organization'} value={hackathonForm.organizer_name} onChange={e => updateHackathon('organizer_name', e.target.value)} required /></div>
                </div>
                <div><label style={labelStyle}>Short Description</label><input className="input" placeholder="Build the future of AI..." value={hackathonForm.short_description} onChange={e => updateHackathon('short_description', e.target.value)} /></div>
                <div><label style={labelStyle}>Full Description *</label><textarea className="input" rows={4} placeholder="Detailed description of the hackathon..." value={hackathonForm.description} onChange={e => updateHackathon('description', e.target.value)} required style={{ resize: 'vertical' }} /></div>
                <div className="grid grid-cols-3 gap-4">
                  <div><label style={labelStyle}>Format</label><select className="input" value={hackathonForm.format} onChange={e => updateHackathon('format', e.target.value)}><option value="virtual">Virtual</option><option value="in_person">In-Person</option><option value="hybrid">Hybrid</option></select></div>
                  <div><label style={labelStyle}>Eligibility</label><select className="input" value={hackathonForm.eligibility} onChange={e => updateHackathon('eligibility', e.target.value)}><option value="open">Open to All</option><option value="students">Students Only</option><option value="professionals">Professionals Only</option><option value="invite">Invite Only</option></select></div>
                  <div><label style={labelStyle}>Location</label><input className="input" placeholder="City or Online" value={hackathonForm.location} onChange={e => updateHackathon('location', e.target.value)} /></div>
                </div>
              </div>
            </div>

            <div className="card" style={{ marginBottom: 'var(--space-4)' }}>
              <h3 style={sectionTitle}>📅 Schedule & Capacity</h3>
              <div className="flex flex-col gap-4">
                <div className="grid grid-cols-3 gap-4">
                  <div><label style={labelStyle}>Start Date *</label><input className="input" type="datetime-local" value={hackathonForm.start_date} onChange={e => updateHackathon('start_date', e.target.value)} required /></div>
                  <div><label style={labelStyle}>End Date *</label><input className="input" type="datetime-local" value={hackathonForm.end_date} onChange={e => updateHackathon('end_date', e.target.value)} required /></div>
                  <div><label style={labelStyle}>Registration Deadline</label><input className="input" type="datetime-local" value={hackathonForm.registration_deadline} onChange={e => updateHackathon('registration_deadline', e.target.value)} /></div>
                </div>
                <div className="grid grid-cols-3 gap-4">
                  <div><label style={labelStyle}>Max Participants</label><input className="input" type="number" placeholder="500" value={hackathonForm.max_participants} onChange={e => updateHackathon('max_participants', e.target.value)} /></div>
                  <div><label style={labelStyle}>Min Team Size</label><input className="input" type="number" min="1" value={hackathonForm.min_team_size} onChange={e => updateHackathon('min_team_size', e.target.value)} /></div>
                  <div><label style={labelStyle}>Max Team Size</label><input className="input" type="number" min="1" value={hackathonForm.max_team_size} onChange={e => updateHackathon('max_team_size', e.target.value)} /></div>
                </div>
              </div>
            </div>

            <div className="card" style={{ marginBottom: 'var(--space-4)' }}>
              <h3 style={sectionTitle}>🔗 Links & Prize</h3>
              <div className="flex flex-col gap-4">
                <div className="grid grid-cols-2 gap-4">
                  <div><label style={labelStyle}>Hackathon Website URL</label><input className="input" placeholder="https://hackathon.company.com" value={hackathonForm.website_url} onChange={e => updateHackathon('website_url', e.target.value)} /></div>
                  <div><label style={labelStyle}>Registration URL</label><input className="input" placeholder="https://hackathon.company.com/register" value={hackathonForm.registration_url} onChange={e => updateHackathon('registration_url', e.target.value)} /></div>
                </div>
                <div className="grid grid-cols-3 gap-4">
                  <div><label style={labelStyle}>Prize Pool</label><input className="input" type="number" placeholder="10000" value={hackathonForm.prize_pool} onChange={e => updateHackathon('prize_pool', e.target.value)} /></div>
                  <div><label style={labelStyle}>Currency</label><select className="input" value={hackathonForm.prize_currency} onChange={e => updateHackathon('prize_currency', e.target.value)}><option value="USD">USD</option><option value="EUR">EUR</option><option value="INR">INR</option></select></div>
                  <div><label style={labelStyle}>Contact Email</label><input className="input" type="email" placeholder="hackathon@company.com" value={hackathonForm.contact_email} onChange={e => updateHackathon('contact_email', e.target.value)} /></div>
                </div>
                <div><label style={labelStyle}>Tags (comma-separated)</label><input className="input" placeholder="ai, web3, blockchain, react" value={hackathonForm.tag_names} onChange={e => updateHackathon('tag_names', e.target.value)} /></div>
                <div><label style={labelStyle}>Rules & Guidelines</label><textarea className="input" rows={3} placeholder="Hackathon rules..." value={hackathonForm.rules} onChange={e => updateHackathon('rules', e.target.value)} style={{ resize: 'vertical' }} /></div>
              </div>
            </div>

            <button type="submit" className="btn btn-accent btn-lg" disabled={loading} style={{ width: '100%' }}>
              {loading ? 'Creating...' : '🏆 Create Hackathon'}
            </button>
          </form>
        </motion.div>
      )}

      {/* My Jobs List */}
      {activeTab === 'my-jobs' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex flex-col gap-4">
          {myJobs.length === 0 ? (
            <div className="card" style={{ textAlign: 'center', padding: 'var(--space-12)' }}>
              <div style={{ fontSize: '3rem', marginBottom: 'var(--space-4)' }}>📋</div>
              <h3>No jobs posted yet</h3>
              <p className="text-muted" style={{ marginTop: 'var(--space-2)' }}>Post your first job to start attracting talent!</p>
              <button className="btn btn-primary" style={{ marginTop: 'var(--space-4)' }} onClick={() => setActiveTab('post-job')}>➕ Post a Job</button>
            </div>
          ) : myJobs.map((job: any, i: number) => (
            <motion.div key={job.id} className="card" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.05 }}>
              <div className="flex justify-between items-center">
                <div>
                  <h3 className="font-semibold">{job.title}</h3>
                  <div className="text-sm text-muted">{job.company?.name} · {job.location}</div>
                  <div className="flex gap-2" style={{ marginTop: 'var(--space-2)' }}>
                    <span className="badge badge-info">{job.type}</span>
                    <span className={`badge ${job.status === 'active' ? 'badge-success' : 'badge-warning'}`}>{job.status}</span>
                    {job.is_remote && <span className="badge badge-success">Remote</span>}
                  </div>
                </div>
                <div style={{ textAlign: 'right' }}>
                  <div className="text-sm"><span className="font-semibold">{job.applications_count || 0}</span> applications</div>
                  <div className="text-xs text-muted">{job.views_count || 0} views</div>
                  <div className="text-xs text-muted" style={{ marginTop: 'var(--space-1)' }}>Posted {new Date(job.posted_at).toLocaleDateString()}</div>
                </div>
              </div>
            </motion.div>
          ))}
        </motion.div>
      )}

      {/* My Hackathons List */}
      {activeTab === 'my-hackathons' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex flex-col gap-4">
          {myHackathons.length === 0 ? (
            <div className="card" style={{ textAlign: 'center', padding: 'var(--space-12)' }}>
              <div style={{ fontSize: '3rem', marginBottom: 'var(--space-4)' }}>🏆</div>
              <h3>No hackathons created yet</h3>
              <p className="text-muted" style={{ marginTop: 'var(--space-2)' }}>Host your first hackathon!</p>
              <button className="btn btn-accent" style={{ marginTop: 'var(--space-4)' }} onClick={() => setActiveTab('post-hackathon')}>🏆 Create Hackathon</button>
            </div>
          ) : myHackathons.map((h: any, i: number) => (
            <motion.div key={h.id || h.slug} className="card" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.05 }}>
              <div className="flex justify-between items-center">
                <div>
                  <h3 className="font-semibold">{h.title}</h3>
                  <div className="text-sm text-muted">{h.organizer_name} · {h.location || 'Online'}</div>
                  <div className="flex gap-2" style={{ marginTop: 'var(--space-2)' }}>
                    <span className="badge badge-info">{h.format}</span>
                    <span className={`badge ${h.status === 'upcoming' ? 'badge-success' : h.status === 'ongoing' ? 'badge-warning' : 'badge-primary'}`}>{h.status}</span>
                    {h.is_featured && <span className="badge badge-warning">⭐ Featured</span>}
                  </div>
                </div>
                <div style={{ textAlign: 'right' }}>
                  <div className="text-sm font-semibold" style={{ color: 'var(--color-success)' }}>{h.prize_pool ? `$${Number(h.prize_pool).toLocaleString()}` : 'No prize'}</div>
                  <div className="text-xs text-muted">{h.participants_count || 0} participants</div>
                  <div className="text-xs text-muted">{new Date(h.start_date).toLocaleDateString()}</div>
                </div>
              </div>
            </motion.div>
          ))}
        </motion.div>
      )}

    </div></div>
  );
}
