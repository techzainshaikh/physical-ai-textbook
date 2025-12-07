import React, { useState, useEffect } from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';

// Progress tracker component
function ProgressTrackerContent() {
  const [progress, setProgress] = useState({});
  const [userChapters, setUserChapters] = useState([]);

  // Load user progress when component mounts
  useEffect(() => {
    loadUserProgress();
  }, []);

  const loadUserProgress = async () => {
    try {
      // In a real implementation, we would get the user ID from auth
      // For this example, we'll use a mock user ID
      const userId = 'mock-user-id';
      
      // Fetch progress for all chapters
      const chapters = [
        { id: 'chapter-1-foundations', title: 'Foundations of Physical AI' },
        { id: 'chapter-2-ros2', title: 'ROS 2 – The Robotic Nervous System' },
        { id: 'chapter-3-simulation', title: 'Digital Twin Simulation' },
        { id: 'chapter-4-nvidia-isaac', title: 'NVIDIA Isaac Platform' },
        { id: 'chapter-5-vla', title: 'Vision-Language-Action Systems' },
        { id: 'chapter-6-conversational', title: 'Conversational Robotics' },
        { id: 'chapter-7-humanoid', title: 'Humanoid Kinematics' },
        { id: 'chapter-8-capstone', title: 'Capstone Project' }
      ];

      const progressData = {};
      const userChaptersData = [];

      for (const chapter of chapters) {
        // In a real implementation, we would fetch from backend
        // Here we'll mock the data
        const mockProgress = {
          chapterId: chapter.id,
          userId: userId,
          completed: Math.random() > 0.5, // Random for demo
          completionPercentage: Math.floor(Math.random() * 100), // Random for demo
          lastAccessed: new Date().toISOString()
        };

        progressData[chapter.id] = mockProgress;
        userChaptersData.push({
          ...chapter,
          progress: mockProgress
        });
      }

      setProgress(progressData);
      setUserChapters(userChaptersData);
    } catch (error) {
      console.error('Error loading progress:', error);
    }
  };

  const updateChapterProgress = async (chapterId, completed, percentage) => {
    try {
      // In a real implementation, we would send updated progress to the backend
      const response = await fetch(`/api/chapters/${chapterId}/progress`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          userId: 'mock-user-id', // In a real implementation, this would come from auth
          completed: completed,
          completionPercentage: percentage
        }),
      });

      if (response.ok) {
        // Update local state
        const updatedProgress = {
          ...progress,
          [chapterId]: {
            chapterId: chapterId,
            userId: 'mock-user-id',
            completed: completed,
            completionPercentage: percentage,
            lastAccessed: new Date().toISOString()
          }
        };
        
        setProgress(updatedProgress);
        
        // Also update the chapters array
        setUserChapters(prev => prev.map(ch => 
          ch.id === chapterId 
            ? {...ch, progress: updatedProgress[chapterId]} 
            : ch
        ));
      } else {
        console.error('Failed to update progress');
      }
    } catch (error) {
      console.error('Error updating progress:', error);
    }
  };

  // Calculate overall progress
  const overallProgress = userChapters.length > 0
    ? userChapters.reduce((sum, ch) => sum + (ch.progress?.completionPercentage || 0), 0) / userChapters.length
    : 0;

  return (
    <div className="progress-tracker-container">
      <div className="progress-tracker">
        <h3>Learning Progress</h3>
        
        <div className="overall-progress">
          <div className="progress-bar">
            <div 
              className="progress-fill" 
              style={{ width: `${overallProgress}%` }}
            ></div>
          </div>
          <div className="progress-text">{Math.round(overallProgress)}% Complete</div>
        </div>
        
        <div className="chapters-list">
          {userChapters.map((chapter) => (
            <div key={chapter.id} className="chapter-progress">
              <div className="chapter-info">
                <span className="chapter-title">{chapter.title}</span>
                <span className="chapter-percent">
                  {chapter.progress?.completionPercentage || 0}%
                </span>
              </div>
              <div className="progress-bar">
                <div 
                  className="progress-fill" 
                  style={{ width: `${chapter.progress?.completionPercentage || 0}%` }}
                ></div>
              </div>
              {chapter.progress?.completed && (
                <span className="completed-badge">✓ Completed</span>
              )}
            </div>
          ))}
        </div>
      </div>

      <style jsx>{`
        .progress-tracker-container {
          position: fixed;
          top: 20px;
          left: 20px;
          z-index: 999;
        }

        .progress-tracker {
          width: 300px;
          background-color: white;
          border: 1px solid #ddd;
          border-radius: 8px;
          padding: 16px;
          box-shadow: 0 4px 12px rgba(0,0,0,0.15);
          font-size: 14px;
        }

        .progress-tracker h3 {
          margin-top: 0;
          margin-bottom: 16px;
          font-size: 16px;
          color: #333;
        }

        .overall-progress {
          margin-bottom: 16px;
        }

        .progress-bar {
          width: 100%;
          height: 12px;
          background-color: #e0e0e0;
          border-radius: 6px;
          overflow: hidden;
        }

        .progress-fill {
          height: 100%;
          background-color: #4f8afb;
          transition: width 0.3s ease;
        }

        .progress-text {
          text-align: center;
          margin-top: 4px;
          font-weight: 500;
        }

        .chapters-list {
          max-height: 400px;
          overflow-y: auto;
        }

        .chapter-progress {
          margin-bottom: 12px;
          padding-bottom: 12px;
          border-bottom: 1px solid #eee;
        }

        .chapter-progress:last-child {
          border-bottom: none;
          margin-bottom: 0;
          padding-bottom: 0;
        }

        .chapter-info {
          display: flex;
          justify-content: space-between;
          margin-bottom: 4px;
        }

        .chapter-title {
          font-weight: 500;
          color: #333;
        }

        .chapter-percent {
          color: #666;
          font-size: 12px;
        }

        .completed-badge {
          display: inline-block;
          margin-top: 4px;
          padding: 2px 6px;
          background-color: #4caf50;
          color: white;
          border-radius: 10px;
          font-size: 11px;
        }
      `}</style>
    </div>
  );
}

// Wrapper to ensure this only runs in browser
export default function ProgressTracker() {
  return (
    <BrowserOnly>
      {() => <ProgressTrackerContent />}
    </BrowserOnly>
  );
}