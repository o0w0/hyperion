import React, { useState, useEffect } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';
import './App.css';

const mockData = [
  { name: '10:00', fast: 4000, explore: 2400 },
  { name: '10:05', fast: 3000, explore: 1398 },
  { name: '10:10', fast: 2000, explore: 9800 },
  { name: '10:15', fast: 2780, explore: 3908 },
  { name: '10:20', fast: 1890, explore: 4800 },
];

function App() {
  const [agents, setAgents] = useState([]);

  useEffect(() => {
    setAgents([
      { id: 'agent-01', status: 'FUZZING', schedule: 'fast', execs: 1200 },
      { id: 'agent-02', status: 'IDLE', schedule: 'none', execs: 0 },
    ]);
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>Hyperion Dashboard</h1>
      </header>
      <main>
        <section className="stats-overview">
          <h2>Cluster Status</h2>
          <div className="card-container">
            {agents.map(agent => (
              <div key={agent.id} className="card">
                <h3>{agent.id}</h3>
                <p>Status: <span className={agent.status.toLowerCase()}>{agent.status}</span></p>
                <p>Schedule: {agent.schedule}</p>
                <p>Execs/s: {agent.execs}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="analytics">
          <h2>Power Schedule Efficiency</h2>
          <LineChart width={600} height={300} data={mockData}
            margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey="fast" stroke="#8884d8" activeDot={{ r: 8 }} />
            <Line type="monotone" dataKey="explore" stroke="#82ca9d" />
          </LineChart>
        </section>
      </main>
    </div>
  );
}

export default App;
