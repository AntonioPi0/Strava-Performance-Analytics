import './App.css';
import API from './api/api';

function App() {
  return (
    <div className="App">
        <header className="App-header">
            <h3> Strava Stats</h3>
            <button onClick={API.authorize}> Authorize </button>

            <button onClick={API.activities}> Activities </button>

            <button onClick={API.athlete}> Athlete </button>
        </header>
    </div>
  );
}

export default App;
