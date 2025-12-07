import React, { useState, useEffect } from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';

// Personalization panel component
function PersonalizationPanelContent() {
  const [isOpen, setIsOpen] = useState(false);
  const [preferences, setPreferences] = useState({
    learningPath: 'beginner',
    hardwarePath: 'any',
    language: 'en'
  });
  const [isUpdating, setIsUpdating] = useState(false);

  // Load user preferences if available
  useEffect(() => {
    const savedPrefs = localStorage.getItem('textbook-preferences');
    if (savedPrefs) {
      setPreferences(JSON.parse(savedPrefs));
    }
  }, []);

  // Handle preference changes
  const handlePreferenceChange = (prefType, value) => {
    const newPreferences = {
      ...preferences,
      [prefType]: value
    };
    
    setPreferences(newPreferences);
    
    // Save to localStorage
    localStorage.setItem('textbook-preferences', JSON.stringify(newPreferences));
    
    // In a full implementation, we would also send this to the backend
    updateBackendPreferences(newPreferences);
  };

  // Send preferences to backend
  const updateBackendPreferences = async (prefs) => {
    setIsUpdating(true);
    try {
      const response = await fetch('/api/personalization/settings', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          userId: null, // In a real implementation, this would be the logged in user ID
          learningPathPreference: prefs.learningPath,
          hardwarePath: prefs.hardwarePath,
          languagePreference: prefs.language
        }),
      });

      if (!response.ok) {
        console.error('Failed to update preferences on server');
      }
    } catch (error) {
      console.error('Error updating preferences:', error);
    } finally {
      setIsUpdating(false);
    }
  };

  // Toggle panel open/close
  const togglePanel = () => {
    setIsOpen(!isOpen);
  };

  return (
    <div className="personalization-panel-container">
      {/* Toggle button */}
      <button 
        className="personalization-toggle-button"
        onClick={togglePanel}
        aria-label="Open personalization panel"
      >
        {isOpen ? '×' : '👤'}
      </button>

      {/* Panel content */}
      {isOpen && (
        <div className="personalization-panel">
          <h3>Personalize Your Learning Experience</h3>
          
          <div className="preference-group">
            <label htmlFor="learning-path">Experience Level:</label>
            <select 
              id="learning-path"
              value={preferences.learningPath}
              onChange={(e) => handlePreferenceChange('learningPath', e.target.value)}
            >
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
            </select>
          </div>
          
          <div className="preference-group">
            <label htmlFor="hardware-path">Hardware Setup:</label>
            <select 
              id="hardware-path"
              value={preferences.hardwarePath}
              onChange={(e) => handlePreferenceChange('hardwarePath', e.target.value)}
            >
              <option value="any">Any / Don't know</option>
              <option value="rtx-workstation">RTX Workstation</option>
              <option value="jetson">NVIDIA Jetson</option>
              <option value="cloud">Cloud-based</option>
            </select>
          </div>
          
          <div className="preference-group">
            <label htmlFor="language">Language:</label>
            <select 
              id="language"
              value={preferences.language}
              onChange={(e) => handlePreferenceChange('language', e.target.value)}
            >
              <option value="en">English</option>
              <option value="ur">Urdu (اردو)</option>
            </select>
          </div>
          
          {isUpdating && <div className="updating-indicator">Updating preferences...</div>}
        </div>
      )}

      <style jsx>{`
        .personalization-panel-container {
          position: fixed;
          top: 20px;
          right: 20px;
          z-index: 1000;
        }

        .personalization-toggle-button {
          width: 40px;
          height: 40px;
          border-radius: 50%;
          background-color: #4f8afb;
          color: white;
          border: none;
          font-size: 16px;
          cursor: pointer;
          box-shadow: 0 2px 4px rgba(0,0,0,0.2);
          display: flex;
          align-items: center;
          justify-content: center;
        }

        .personalization-panel {
          position: absolute;
          top: 45px;
          right: 0;
          width: 300px;
          background-color: white;
          border: 1px solid #ddd;
          border-radius: 8px;
          padding: 16px;
          box-shadow: 0 4px 12px rgba(0,0,0,0.15);
          z-index: 1001;
        }

        .personalization-panel h3 {
          margin-top: 0;
          margin-bottom: 16px;
          font-size: 16px;
          color: #333;
        }

        .preference-group {
          margin-bottom: 16px;
        }

        .preference-group label {
          display: block;
          margin-bottom: 4px;
          font-weight: 500;
          font-size: 14px;
        }

        .preference-group select {
          width: 100%;
          padding: 8px;
          border: 1px solid #ccc;
          border-radius: 4px;
          font-size: 14px;
        }

        .updating-indicator {
          font-size: 12px;
          color: #666;
          text-align: center;
          padding-top: 8px;
        }
      `}</style>
    </div>
  );
}

// Wrapper to ensure this only runs in browser
export default function PersonalizationPanel() {
  return (
    <BrowserOnly>
      {() => <PersonalizationPanelContent />}
    </BrowserOnly>
  );
}