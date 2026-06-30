
import ChatInterface from './components/ChatInterface';
import './App.css';

function App() {
  return (
    <div className="app-layout">
      <header className="app-navbar glass-panel">
        <div className="container flex-between">
          <h1 className="logo text-gradient">EquiFlow</h1>
          <nav>
            <button className="btn btn-secondary">Settings</button>
            <button className="btn btn-primary" style={{ marginLeft: '1rem' }}>Profile</button>
          </nav>
        </div>
      </header>

      <main className="container">
        <ChatInterface />
      </main>
    </div>
  );
}

export default App;
