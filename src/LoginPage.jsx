import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import CryptoJS from 'crypto-js';
import './LoginPage.css';

const users = {
  IV1234: 'invigilator123',
  VE5678: 'verifier567',
};

const storedHashes = Object.fromEntries(
  Object.entries(users).map(([user, pwd]) => [user, CryptoJS.SHA256(pwd).toString()])
);

function LoginPage() {
  const [userID, setUserID] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleLogin = () => {
    if (!userID.startsWith('IV') && !userID.startsWith('VE')) {
      setError('User ID must start with IV or VE.');
      return;
    }

    const inputHash = CryptoJS.SHA256(password).toString();
    const storedHash = storedHashes[userID];

    if (storedHash && inputHash === storedHash) {
      const role = userID.startsWith('IV') ? 'invigilator' : 'verifier';
      localStorage.setItem('role', role);
    
      if (role === 'invigilator') {
        navigate('/dashboard2');
      } else {
        navigate('/dashboard');
      }
    }
    
    
  };

  const toBinary = (text) => {
    return text
      .split('')
      .map((c) => c.charCodeAt(0).toString(2))
      .join(' ');
  };

  return (
    <>
      <div className="background-hack-lines">
        <div className="matrix-code">
          {Array(100).fill(toBinary(userID)).join(' ')}
          {toBinary(password)}
        </div>
      </div>

      <div className="login-container">
        <div className="login-box">
          <h2>Secure Login</h2>
          <label>User ID</label>
          <input
            type="text"
            value={userID}
            onChange={(e) => setUserID(e.target.value)}
            placeholder=""
            autoFocus
          />

          <label>Password</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            placeholder=""
          />

          {error && <p className="error">{error}</p>}

          <button onClick={handleLogin}><span>Login</span></button>
        </div>
      </div>
    </>
  );
}

export default LoginPage;