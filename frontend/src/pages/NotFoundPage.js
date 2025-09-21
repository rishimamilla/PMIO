import React from 'react';
import { useNavigate } from 'react-router-dom';

const NotFoundPage = () => {
  const navigate = useNavigate();

  return (
    <div style={{ 
      maxWidth: '600px', 
      margin: '4rem auto', 
      padding: '0 1rem',
      textAlign: 'center'
    }}>
      <h1 style={{ 
        fontSize: '4rem', 
        fontWeight: 'bold', 
        color: '#1976d2',
        marginBottom: '1rem'
      }}>
        404
      </h1>
      <h2 style={{ 
        fontSize: '2rem', 
        marginBottom: '1rem',
        color: '#333'
      }}>
        Page Not Found
      </h2>
      <p style={{ 
        color: '#666', 
        marginBottom: '2rem',
        fontSize: '1.1rem'
      }}>
        The page you're looking for doesn't exist.
      </p>
      <button
        onClick={() => navigate('/')}
        style={{
          background: '#1976d2',
          color: 'white',
          border: 'none',
          padding: '12px 24px',
          fontSize: '1.1rem',
          borderRadius: '4px',
          cursor: 'pointer',
          fontWeight: '500'
        }}
      >
        Go Home
      </button>
    </div>
  );
};

export default NotFoundPage;