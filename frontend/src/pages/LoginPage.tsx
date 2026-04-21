import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import { motion } from 'framer-motion';

export default function LoginPage() {
  const [isSignUp, setIsSignUp] = useState(false);
  const [formData, setFormData] = useState({
    email: '', password: '', password2: '', username: '',
    university: '', role: 'student',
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
        await register(formData);
      } else {
        await login(formData.email, formData.password);
      }
      navigate('/dashboard');
    } catch (err: any) {
      setError(err.response?.data?.error || 'Something went wrong');
    } finally {
      setLoading(false);
    }
  };

  const update = (field: string, value: string) =>
    setFormData(prev => ({ ...prev, [field]: value }));

  return (
    <div className="page" style={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        style={{ width: '100%', maxWidth: '440px', padding: '0 var(--space-4)' }}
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
            {isSignUp ? 'Start your career journey with InternFlow' : 'Sign in to continue your journey'}
          </p>
        </div>

        <div className="card" style={{ padding: 'var(--space-8)' }}>
          <form onSubmit={handleSubmit} className="flex flex-col gap-4">
            {isSignUp && (
              <>
                <div>
                  <label className="text-sm font-medium" style={{ marginBottom: 'var(--space-1)', display: 'block', color: 'var(--color-text-secondary)' }}>Username</label>
                  <input className="input" placeholder="johndoe" value={formData.username}
                    onChange={e => update('username', e.target.value)} required />
                </div>
                <div>
                  <label className="text-sm font-medium" style={{ marginBottom: 'var(--space-1)', display: 'block', color: 'var(--color-text-secondary)' }}>University</label>
                  <input className="input" placeholder="Stanford University" value={formData.university}
                    onChange={e => update('university', e.target.value)} />
                </div>
              </>
            )}
            <div>
              <label className="text-sm font-medium" style={{ marginBottom: 'var(--space-1)', display: 'block', color: 'var(--color-text-secondary)' }}>Email</label>
              <input className="input" type="email" placeholder="you@university.edu" value={formData.email}
                onChange={e => update('email', e.target.value)} required />
            </div>
            <div>
              <label className="text-sm font-medium" style={{ marginBottom: 'var(--space-1)', display: 'block', color: 'var(--color-text-secondary)' }}>Password</label>
              <input className="input" type="password" placeholder="••••••••" value={formData.password}
                onChange={e => update('password', e.target.value)} required />
            </div>
            {isSignUp && (
              <div>
                <label className="text-sm font-medium" style={{ marginBottom: 'var(--space-1)', display: 'block', color: 'var(--color-text-secondary)' }}>Confirm Password</label>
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
            <button onClick={() => setIsSignUp(!isSignUp)} className="btn btn-ghost text-sm">
              {isSignUp ? 'Already have an account? Sign in' : "Don't have an account? Sign up"}
            </button>
          </div>
        </div>
      </motion.div>
    </div>
  );
}
