import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import { motion, AnimatePresence } from 'framer-motion';

type RoleType = 'student' | 'company';

export default function LoginPage() {
  const [isSignUp, setIsSignUp] = useState(false);
  const [selectedRole, setSelectedRole] = useState<RoleType>('student');
  const [formData, setFormData] = useState({
    email: '', password: '', password2: '', username: '',
    university: '', role: 'student' as string,
    company_name: '', company_website: '', company_industry: '', company_size: '',
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const { login, register } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      if (isSignUp) {
        await register({ ...formData, role: selectedRole });
      } else {
        await login(formData.email, formData.password);
      }
      navigate('/dashboard');
    } catch (err: any) {
      const data = err.response?.data;
      if (data) {
        const messages = Object.values(data).flat().join(' ');
        setError(messages || 'Something went wrong');
      } else {
        setError('Something went wrong');
      }
    } finally {
      setLoading(false);
    }
  };

  const update = (field: string, value: string) =>
    setFormData(prev => ({ ...prev, [field]: value }));

  const labelStyle: React.CSSProperties = {
    marginBottom: 'var(--space-1)',
    display: 'block',
    color: 'var(--color-text-secondary)',
    fontSize: 'var(--font-size-sm)',
    fontWeight: 500,
  };

  return (
    <div className="page" style={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        style={{ width: '100%', maxWidth: '500px', padding: '0 var(--space-4)' }}
      >
        <div className="text-center" style={{ marginBottom: 'var(--space-8)' }}>
          <span style={{ fontSize: '2.5rem' }}>🚀</span>
          <h1 style={{
            fontSize: 'var(--font-size-2xl)', fontWeight: 800,
            marginTop: 'var(--space-3)'
          }}>
            {isSignUp ? 'Create Your Account' : 'Welcome Back'}
          </h1>
          <p className="text-muted" style={{ marginTop: 'var(--space-2)' }}>
            {isSignUp ? 'Start your journey with InternFlow' : 'Sign in to continue your journey'}
          </p>
        </div>

        <div className="card" style={{ padding: 'var(--space-8)' }}>
          <form onSubmit={handleSubmit} className="flex flex-col gap-4">

            {/* Role Selector (only in signup) */}
            <AnimatePresence mode="wait">
              {isSignUp && (
                <motion.div
                  key="role-selector"
                  initial={{ opacity: 0, height: 0 }}
                  animate={{ opacity: 1, height: 'auto' }}
                  exit={{ opacity: 0, height: 0 }}
                >
                  <label style={labelStyle}>I am a</label>
                  <div className="flex gap-3" style={{ marginBottom: 'var(--space-2)' }}>
                    {([
                      { key: 'student' as RoleType, label: '🎓 Student', desc: 'Looking for opportunities' },
                      { key: 'company' as RoleType, label: '🏢 Company', desc: 'Posting jobs & hackathons' },
                    ]).map(r => (
                      <button
                        key={r.key}
                        type="button"
                        onClick={() => setSelectedRole(r.key)}
                        style={{
                          flex: 1,
                          padding: 'var(--space-4)',
                          borderRadius: 'var(--radius-lg)',
                          border: selectedRole === r.key
                            ? '2px solid var(--color-primary)'
                            : '1px solid var(--color-border)',
                          background: selectedRole === r.key
                            ? 'rgba(99, 102, 241, 0.08)'
                            : 'rgba(255,255,255,0.02)',
                          cursor: 'pointer',
                          textAlign: 'left',
                          transition: 'all var(--transition-fast)',
                        }}
                      >
                        <div style={{ fontSize: 'var(--font-size-lg)', fontWeight: 700, color: 'var(--color-text)' }}>
                          {r.label}
                        </div>
                        <div style={{ fontSize: 'var(--font-size-xs)', color: 'var(--color-text-muted)', marginTop: '2px' }}>
                          {r.desc}
                        </div>
                      </button>
                    ))}
                  </div>
                </motion.div>
              )}
            </AnimatePresence>

            {/* Common signup fields */}
            <AnimatePresence mode="wait">
              {isSignUp && (
                <motion.div
                  key="signup-common"
                  initial={{ opacity: 0, height: 0 }}
                  animate={{ opacity: 1, height: 'auto' }}
                  exit={{ opacity: 0, height: 0 }}
                  className="flex flex-col gap-4"
                >
                  <div>
                    <label style={labelStyle}>Username</label>
                    <input className="input" placeholder="johndoe" value={formData.username}
                      onChange={e => update('username', e.target.value)} required />
                  </div>

                  {/* Student-specific fields */}
                  {selectedRole === 'student' && (
                    <div>
                      <label style={labelStyle}>University</label>
                      <input className="input" placeholder="Stanford University" value={formData.university}
                        onChange={e => update('university', e.target.value)} />
                    </div>
                  )}

                  {/* Company-specific fields */}
                  {selectedRole === 'company' && (
                    <>
                      <div>
                        <label style={labelStyle}>Company Name *</label>
                        <input className="input" placeholder="Acme Inc." value={formData.company_name}
                          onChange={e => update('company_name', e.target.value)} required />
                      </div>
                      <div className="grid grid-cols-2 gap-3">
                        <div>
                          <label style={labelStyle}>Industry</label>
                          <select className="input" value={formData.company_industry}
                            onChange={e => update('company_industry', e.target.value)}>
                            <option value="">Select...</option>
                            <option value="Technology">Technology</option>
                            <option value="Finance">Finance</option>
                            <option value="Healthcare">Healthcare</option>
                            <option value="Education">Education</option>
                            <option value="E-Commerce">E-Commerce</option>
                            <option value="AI/ML">AI / ML</option>
                            <option value="Consulting">Consulting</option>
                            <option value="Other">Other</option>
                          </select>
                        </div>
                        <div>
                          <label style={labelStyle}>Company Size</label>
                          <select className="input" value={formData.company_size}
                            onChange={e => update('company_size', e.target.value)}>
                            <option value="">Select...</option>
                            <option value="1-10">1-10</option>
                            <option value="11-50">11-50</option>
                            <option value="51-200">51-200</option>
                            <option value="201-500">201-500</option>
                            <option value="501-1000">501-1000</option>
                            <option value="1000+">1000+</option>
                          </select>
                        </div>
                      </div>
                      <div>
                        <label style={labelStyle}>Company Website</label>
                        <input className="input" placeholder="https://acme.com" value={formData.company_website}
                          onChange={e => update('company_website', e.target.value)} />
                      </div>
                    </>
                  )}
                </motion.div>
              )}
            </AnimatePresence>

            <div>
              <label style={labelStyle}>Email</label>
              <input className="input" type="email" placeholder="you@email.com" value={formData.email}
                onChange={e => update('email', e.target.value)} required />
            </div>
            <div>
              <label style={labelStyle}>Password</label>
              <input className="input" type="password" placeholder="••••••••" value={formData.password}
                onChange={e => update('password', e.target.value)} required />
            </div>
            {isSignUp && (
              <div>
                <label style={labelStyle}>Confirm Password</label>
                <input className="input" type="password" placeholder="••••••••" value={formData.password2}
                  onChange={e => update('password2', e.target.value)} required />
              </div>
            )}
            {error && (
              <div style={{
                padding: 'var(--space-3) var(--space-4)',
                background: 'rgba(239, 68, 68, 0.1)',
                border: '1px solid rgba(239, 68, 68, 0.3)',
                borderRadius: 'var(--radius-md)',
                color: 'var(--color-danger)',
                fontSize: 'var(--font-size-sm)'
              }}>
                {error}
              </div>
            )}
            <button type="submit" className="btn btn-primary btn-lg" disabled={loading}
              style={{ width: '100%', marginTop: 'var(--space-2)' }}>
              {loading ? 'Please wait...' : isSignUp ? 'Create Account' : 'Sign In'}
            </button>
          </form>

          <div className="text-center" style={{ marginTop: 'var(--space-6)' }}>
            <button onClick={() => { setIsSignUp(!isSignUp); setError(''); }} className="btn btn-ghost text-sm">
              {isSignUp ? 'Already have an account? Sign in' : "Don't have an account? Sign up"}
            </button>
          </div>
        </div>
      </motion.div>
    </div>
  );
}
