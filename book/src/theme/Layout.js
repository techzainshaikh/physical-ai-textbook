import React from 'react';
import Layout from '@theme-original/Layout';
import ChatbotWidget from '../components/ChatbotWidget';
import PersonalizationPanel from '../components/PersonalizationPanel';
import ProgressTracker from '../components/ProgressTracker';

export default function LayoutWrapper(props) {
  return (
    <>
      <Layout {...props}>
        {props.children}
        <ProgressTracker />
        <PersonalizationPanel />
        <ChatbotWidget />
      </Layout>
    </>
  );
}