from flask import Flask, render_template_string, request, jsonify, session
from match_engine import MatchSimulator
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

simulators = {}

def get_simulator():
    if 'match_id' not in session:
        session['match_id'] = secrets.token_hex(8)
    
    match_id = session['match_id']
    if match_id not in simulators:
        simulators[match_id] = MatchSimulator()
    
    return simulators[match_id]

@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Football Match Simulator</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
            min-height: 100vh;
            padding: 20px;
            color: #fff;
        }
        
        .container {
            max-width: 1600px;
            margin: 0 auto;
        }
        
        header {
            text-align: center;
            margin-bottom: 20px;
            padding: 15px 0;
        }
        
        h1 {
            font-size: 2.2em;
            font-weight: 700;
            background: linear-gradient(45deg, #00ff88, #00d4ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 5px;
        }
        
        .subtitle {
            font-size: 0.95em;
            color: #a0d8ef;
            letter-spacing: 1px;
        }
        
        .control-panel {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 12px;
            padding: 15px;
            margin-bottom: 20px;
            border: 1px solid rgba(255, 255, 255, 0.2);
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            align-items: center;
            justify-content: center;
        }
        
        .btn {
            padding: 10px 25px;
            border: none;
            border-radius: 20px;
            font-size: 0.95em;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .btn-start {
            background: linear-gradient(135deg, #00ff88 0%, #00d4ff 100%);
            color: #0f2027;
        }
        
        .btn-start:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(0, 255, 136, 0.4);
        }
        
        .btn-pause {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: #fff;
        }
        
        .btn-pause:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(240, 147, 251, 0.4);
        }
        
        .btn-reset {
            background: rgba(255, 255, 255, 0.2);
            color: #fff;
        }
        
        .btn-reset:hover {
            background: rgba(255, 255, 255, 0.3);
            transform: translateY(-2px);
        }
        
        .btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none !important;
        }
        
        .match-info {
            display: flex;
            gap: 15px;
            align-items: center;
            font-size: 1.1em;
            flex-wrap: wrap;
        }
        
        .score-live {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 8px 20px;
            border-radius: 18px;
            font-weight: 900;
            font-size: 1.4em;
        }
        
        .minute {
            background: rgba(255, 255, 255, 0.2);
            padding: 8px 15px;
            border-radius: 18px;
            font-weight: 600;
        }
        
        .speed-control {
            display: flex;
            gap: 8px;
            align-items: center;
        }
        
        .speed-btn {
            padding: 6px 15px;
            background: rgba(255, 255, 255, 0.15);
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 12px;
            color: #fff;
            cursor: pointer;
            font-size: 0.9em;
        }
        
        .speed-btn.active {
            background: linear-gradient(135deg, #00ff88 0%, #00d4ff 100%);
            color: #0f2027;
        }
        
        .main-grid {
            display: grid;
            grid-template-columns: 1fr 2fr;
            gap: 20px;
            margin-bottom: 20px;
        }
        
        .card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 12px;
            padding: 18px;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        
        .card h2 {
            font-size: 1.2em;
            margin-bottom: 12px;
            color: #00ff88;
            border-bottom: 2px solid rgba(0, 255, 136, 0.3);
            padding-bottom: 6px;
        }
        
        .pitch {
            background: linear-gradient(180deg, #0e6b0e 0%, #116d11 50%, #0e6b0e 100%);
            border-radius: 10px;
            padding: 15px;
            border: 2px solid #fff;
            box-shadow: inset 0 0 15px rgba(0, 0, 0, 0.3);
            min-height: 450px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }
        
        .formation {
            display: flex;
            flex-direction: column-reverse;
            gap: 12px;
        }
        
        .line {
            display: flex;
            justify-content: center;
            gap: 8px;
            flex-wrap: wrap;
            align-items: center;
        }
        
        .line.defense {
            justify-content: space-around;
        }
        
        .line.midfield {
            justify-content: space-between;
        }
        
        .player {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 6px 12px;
            border-radius: 16px;
            font-weight: 600;
            font-size: 0.8em;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.3);
            border: 2px solid rgba(255, 255, 255, 0.3);
            transition: all 0.3s ease;
            cursor: pointer;
        }
        
        .player:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.5);
        }
        
        .player.selected {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            box-shadow: 0 0 15px rgba(245, 87, 108, 0.8);
        }
        
        .player.injured {
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }
        
        .position-label {
            font-size: 0.65em;
            opacity: 0.8;
            margin-right: 3px;
        }
        
        .bench-players {
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
            max-height: 180px;
            overflow-y: auto;
        }
        
        .bench-player {
            background: rgba(255, 255, 255, 0.15);
            padding: 6px 12px;
            border-radius: 12px;
            font-size: 0.8em;
            border: 1px solid rgba(255, 255, 255, 0.2);
            transition: all 0.3s ease;
            cursor: pointer;
        }
        
        .bench-player:hover {
            background: rgba(255, 255, 255, 0.25);
            transform: translateY(-2px);
        }
        
        .bench-player.selected {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            border: 2px solid #fff;
        }
        
        .sub-controls {
            margin-top: 12px;
            display: flex;
            gap: 8px;
            align-items: center;
            flex-wrap: wrap;
        }
        
        .btn-sub {
            background: linear-gradient(135deg, #f5576c 0%, #f093fb 100%);
            color: #fff;
            padding: 6px 15px;
            border: none;
            border-radius: 12px;
            cursor: pointer;
            font-weight: 600;
            font-size: 0.85em;
        }
        
        .btn-sub:disabled {
            opacity: 0.4;
            cursor: not-allowed;
        }
        
        .commentary-box {
            background: rgba(0, 0, 0, 0.3);
            border-radius: 10px;
            padding: 15px;
            max-height: 450px;
            overflow-y: auto;
        }
        
        .commentary-line {
            padding: 8px 12px;
            margin: 6px 0;
            background: rgba(255, 255, 255, 0.05);
            border-left: 3px solid #00d4ff;
            border-radius: 5px;
            font-size: 0.9em;
            line-height: 1.5;
        }
        
        .injury-modal {
            display: none;
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
            z-index: 1000;
            border: 3px solid #fff;
            text-align: center;
            min-width: 300px;
        }
        
        .injury-modal.show {
            display: block;
            animation: modalPop 0.3s ease;
        }
        
        @keyframes modalPop {
            0% { transform: translate(-50%, -50%) scale(0.7); opacity: 0; }
            100% { transform: translate(-50%, -50%) scale(1); opacity: 1; }
        }
        
        .injury-modal h3 {
            font-size: 1.8em;
            margin-bottom: 15px;
        }
        
        .injury-modal p {
            font-size: 1.2em;
            margin-bottom: 20px;
        }
        
        .pre-match-panel {
            background: rgba(0, 212, 255, 0.15);
            border: 2px solid #00d4ff;
            padding: 15px;
            border-radius: 12px;
            margin-bottom: 15px;
            text-align: center;
        }
        
        .pre-match-panel h3 {
            color: #00ff88;
            margin-bottom: 10px;
        }
        
        @media (max-width: 1024px) {
            .main-grid {
                grid-template-columns: 1fr;
            }
            
            h1 {
                font-size: 1.8em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>⚽ FOOTBALL MATCH SIMULATOR</h1>
            <div class="subtitle">ADVANCED 3-4-3 TACTICAL SYSTEM</div>
        </header>
        
        <div class="pre-match-panel" id="preMatchPanel" style="display: none;">
            <h3>⚙️ PRE-MATCH SETUP</h3>
            <p>Click on bench players to swap them into your starting lineup before the match begins!</p>
        </div>
        
        <div class="control-panel">
            <button class="btn btn-start" onclick="startMatch()" id="startBtn">▶ Start Match</button>
            <button class="btn btn-pause" onclick="pauseMatch()" id="pauseBtn" disabled>⏸ Pause</button>
            <button class="btn btn-pause" onclick="resumeMatch()" id="resumeBtn" style="display:none;">▶ Resume</button>
            <button class="btn btn-reset" onclick="resetMatch()">🔄 New Match</button>
            <div class="match-info">
                <div class="score-live" id="score">0 - 0</div>
                <div class="minute" id="minute">0'</div>
                <div class="minute" id="status">Ready</div>
            </div>
            <div class="speed-control">
                <span>Speed:</span>
                <button class="speed-btn active" onclick="setSpeed(1)" id="speed1">1x</button>
                <button class="speed-btn" onclick="setSpeed(2)" id="speed2">2x</button>
            </div>
        </div>
        
        <div class="main-grid">
            <div>
                <div class="card" style="margin-bottom: 15px;">
                    <h2>🏆 Starting XI</h2>
                    <div class="pitch">
                        <div class="formation" id="formation"></div>
                    </div>
                </div>
                
                <div class="card">
                    <h2>🔄 Substitutes</h2>
                    <div class="bench-players" id="bench"></div>
                    <div class="sub-controls" id="subControls" style="display: none;">
                        <button class="btn-sub" onclick="makeSubstitution()" id="subBtn" disabled>Make Substitution</button>
                        <button class="btn-sub" onclick="clearSelection()">Clear</button>
                    </div>
                </div>
            </div>
            
            <div class="card">
                <h2>📋 Match Commentary</h2>
                <div class="commentary-box" id="commentary"></div>
            </div>
        </div>
        
        <div class="injury-modal" id="injuryModal">
            <h3>🚑 INJURY!</h3>
            <p id="injuryText"></p>
            <button class="btn btn-start" onclick="acknowledgeInjury()">Continue</button>
        </div>
    </div>
    
    <script>
        let selectedPlayer = null;
        let selectedBenchPlayer = null;
        let selectedBenchPosition = null;
        let matchInterval = null;
        let currentSpeed = 1;
        let matchState = 'pre_match';
        
        function updateUI(data) {
            matchState = data.state;
            document.getElementById('score').textContent = data.score[0] + ' - ' + data.score[1];
            document.getElementById('minute').textContent = data.minute + "'";
            document.getElementById('status').textContent = data.state;
            
            // Show/hide pre-match panel
            if (data.state === 'pre_match') {
                document.getElementById('preMatchPanel').style.display = 'block';
                document.getElementById('subControls').style.display = 'none';
            } else {
                document.getElementById('preMatchPanel').style.display = 'none';
                document.getElementById('subControls').style.display = 'flex';
            }
            
            // Handle injury popup
            if (data.state === 'injury_pause' && data.injured && data.injured.length > 0) {
                const injured = data.injured[0];
                document.getElementById('injuryText').textContent = injured + ' is injured and must be substituted off immediately!';
                document.getElementById('injuryModal').classList.add('show');
            }
            
            // Update formation (bottom to top)
            const formation = document.getElementById('formation');
            formation.innerHTML = '';
            const xi = data.xi;
            
            const positions = [
                {class: '', players: [{pos: 'GK', name: xi.GK}]},
                {class: 'defense', players: [{pos: 'CB', names: xi.CB}]},
                {class: 'midfield', players: [{pos: 'LWB', name: xi.LWB}, {pos: 'CM', names: xi.CM}, {pos: 'RWB', name: xi.RWB}]},
                {class: '', players: [{pos: 'LW', name: xi.LW}, {pos: 'ST', name: xi.ST}, {pos: 'RW', name: xi.RW}]}
            ];
            
            positions.forEach(line => {
                const lineDiv = document.createElement('div');
                lineDiv.className = 'line ' + line.class;
                line.players.forEach(group => {
                    if (group.names) {
                        group.names.forEach(player => {
                            const playerDiv = createPlayerDiv(player, group.pos, data.injured);
                            lineDiv.appendChild(playerDiv);
                        });
                    } else if (group.name) {
                        const playerDiv = createPlayerDiv(group.name, group.pos, data.injured);
                        lineDiv.appendChild(playerDiv);
                    }
                });
                formation.appendChild(lineDiv);
            });
            
            // Update bench
            const bench = document.getElementById('bench');
            bench.innerHTML = '';
            data.bench.forEach(item => {
                const playerDiv = document.createElement('div');
                playerDiv.className = 'bench-player';
                if (selectedBenchPlayer === item.name) playerDiv.classList.add('selected');
                playerDiv.innerHTML = `${item.name} <span style="opacity:0.7">(${item.position})</span>`;
                playerDiv.onclick = () => selectBenchPlayer(item.name, item.position);
                bench.appendChild(playerDiv);
            });
            
            // Update commentary
            const commentary = document.getElementById('commentary');
            commentary.innerHTML = data.commentary.map(line => 
                `<div class="commentary-line">${line}</div>`
            ).join('');
            commentary.scrollTop = commentary.scrollHeight;
            
            // Update buttons
            if (data.state === 'pre_match') {
                document.getElementById('subBtn').disabled = true;
            } else {
                document.getElementById('subBtn').disabled = !(selectedPlayer && selectedBenchPlayer);
            }
        }
        
        function createPlayerDiv(player, pos, injured) {
            const playerDiv = document.createElement('div');
            playerDiv.className = 'player';
            if (selectedPlayer === player) playerDiv.classList.add('selected');
            if (injured && injured.includes(player)) playerDiv.classList.add('injured');
            playerDiv.innerHTML = `<span class="position-label">${pos}</span>${player}`;
            playerDiv.onclick = () => selectPlayer(player);
            return playerDiv;
        }
        
        function selectPlayer(player) {
            if (matchState === 'pre_match') return;
            selectedPlayer = selectedPlayer === player ? null : player;
            fetchState();
        }
        
        function selectBenchPlayer(player, position) {
            selectedBenchPlayer = selectedBenchPlayer === player ? null : player;
            selectedBenchPosition = selectedBenchPlayer ? position : null;
            
            if (matchState === 'pre_match' && selectedBenchPlayer) {
                fetch('/update_lineup', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({player: player, position: position})
                })
                .then(r => r.json())
                .then(data => {
                    updateUI(data);
                    selectedBenchPlayer = null;
                    selectedBenchPosition = null;
                });
            } else {
                fetchState();
            }
        }
        
        function clearSelection() {
            selectedPlayer = null;
            selectedBenchPlayer = null;
            selectedBenchPosition = null;
            fetchState();
        }
        
        function fetchState() {
            fetch('/state')
                .then(r => r.json())
                .then(updateUI);
        }
        
        function setSpeed(speed) {
            currentSpeed = speed;
            document.querySelectorAll('.speed-btn').forEach(btn => btn.classList.remove('active'));
            document.getElementById('speed' + speed).classList.add('active');
            fetch('/set_speed', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({speed: speed})
            });
        }
        
        function startMatch() {
            fetch('/start', {method: 'POST'})
                .then(r => r.json())
                .then(data => {
                    updateUI(data);
                    document.getElementById('startBtn').disabled = true;
                    document.getElementById('pauseBtn').disabled = false;
                    matchInterval = setInterval(() => {
                        fetch('/tick', {method: 'POST'})
                            .then(r => r.json())
                            .then(data => {
                                updateUI(data);
                                if (data.state === 'finished') {
                                    clearInterval(matchInterval);
                                    document.getElementById('pauseBtn').disabled = true;
                                    document.getElementById('startBtn').disabled = false;
                                    document.getElementById('startBtn').textContent = '▶ New Match';
                                }
                                if (data.state === 'injury_pause') {
                                    clearInterval(matchInterval);
                                }
                            });
                    }, 1000 / currentSpeed);
                });
        }
        
        function pauseMatch() {
            fetch('/pause', {method: 'POST'})
                .then(r => r.json())
                .then(data => {
                    updateUI(data);
                    clearInterval(matchInterval);
                    document.getElementById('pauseBtn').style.display = 'none';
                    document.getElementById('resumeBtn').style.display = 'inline-block';
                });
        }
        
        function resumeMatch() {
            fetch('/resume', {method: 'POST'})
                .then(r => r.json())
                .then(data => {
                    updateUI(data);
                    document.getElementById('pauseBtn').style.display = 'inline-block';
                    document.getElementById('resumeBtn').style.display = 'none';
                    matchInterval = setInterval(() => {
                        fetch('/tick', {method: 'POST'})
                            .then(r => r.json())
                            .then(data => {
                                updateUI(data);
                                if (data.state === 'finished') {
                                    clearInterval(matchInterval);
                                    document.getElementById('pauseBtn').disabled = true;
                                }
                                if (data.state === 'injury_pause') {
                                    clearInterval(matchInterval);
                                }
                            });
                    }, 1000 / currentSpeed);
                });
        }
        
        function resetMatch() {
            if (matchInterval) clearInterval(matchInterval);
            fetch('/reset', {method: 'POST'})
                .then(r => r.json())
                .then(data => {
                    updateUI(data);
                    selectedPlayer = null;
                    selectedBenchPlayer = null;
                    document.getElementById('startBtn').disabled = false;
                    document.getElementById('startBtn').textContent = '▶ Start Match';
                    document.getElementById('pauseBtn').disabled = true;
                    document.getElementById('pauseBtn').style.display = 'inline-block';
                    document.getElementById('resumeBtn').style.display = 'none';
                });
        }
        
        function makeSubstitution() {
            if (!selectedPlayer || !selectedBenchPlayer) return;
            
            fetch('/substitute', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    player_out: selectedPlayer,
                    player_in: selectedBenchPlayer,
                    position: selectedBenchPosition
                })
            })
            .then(r => r.json())
            .then(data => {
                updateUI(data);
                selectedPlayer = null;
                selectedBenchPlayer = null;
                selectedBenchPosition = null;
                
                if (data.state === 'playing') {
                    resumeMatch();
                }
            });
        }
        
        function acknowledgeInjury() {
            document.getElementById('injuryModal').classList.remove('show');
        }
        
        // Initial load
        fetchState();
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(template)

@app.route('/state')
def state():
    sim = get_simulator()
    return jsonify({
        'xi': sim.starting_xi,
        'bench': sim.get_bench_list(),
        'score': sim.score,
        'commentary': sim.commentary,
        'minute': sim.current_minute,
        'state': sim.match_state,
        'injured': sim.injured_players
    })

@app.route('/set_speed', methods=['POST'])
def set_speed():
    sim = get_simulator()
    data = request.json
    sim.set_speed(data['speed'])
    return jsonify({'success': True})

@app.route('/update_lineup', methods=['POST'])
def update_lineup():
    sim = get_simulator()
    data = request.json
    if sim.match_state == 'pre_match':
        # Swap first available player in matching or compatible position
        player = data['player']
        position = data['position']
        
        # Try to swap into the same or compatible position
        if position in sim.starting_xi:
            sim.update_lineup(position, player, 0)
        else:
            # Find first available non-list position
            for pos in sim.starting_xi:
                if not isinstance(sim.starting_xi[pos], list):
                    sim.update_lineup(pos, player, 0)
                    break
    return jsonify({
        'xi': sim.starting_xi,
        'bench': sim.get_bench_list(),
        'score': sim.score,
        'commentary': sim.commentary,
        'minute': sim.current_minute,
        'state': sim.match_state,
        'injured': sim.injured_players
    })

@app.route('/start', methods=['POST'])
def start():
    sim = get_simulator()
    sim.match_state = 'playing'
    return jsonify({
        'xi': sim.starting_xi,
        'bench': sim.get_bench_list(),
        'score': sim.score,
        'commentary': sim.commentary,
        'minute': sim.current_minute,
        'state': sim.match_state,
        'injured': sim.injured_players
    })

@app.route('/tick', methods=['POST'])
def tick():
    sim = get_simulator()
    sim.run_match_incremental(1)
    return jsonify({
        'xi': sim.starting_xi,
        'bench': sim.get_bench_list(),
        'score': sim.score,
        'commentary': sim.commentary,
        'minute': sim.current_minute,
        'state': sim.match_state,
        'injured': sim.injured_players
    })

@app.route('/pause', methods=['POST'])
def pause():
    sim = get_simulator()
    sim.pause_match()
    return jsonify({
        'xi': sim.starting_xi,
        'bench': sim.get_bench_list(),
        'score': sim.score,
        'commentary': sim.commentary,
        'minute': sim.current_minute,
        'state': sim.match_state,
        'injured': sim.injured_players
    })

@app.route('/resume', methods=['POST'])
def resume():
    sim = get_simulator()
    sim.resume_match()
    return jsonify({
        'xi': sim.starting_xi,
        'bench': sim.get_bench_list(),
        'score': sim.score,
        'commentary': sim.commentary,
        'minute': sim.current_minute,
        'state': sim.match_state,
        'injured': sim.injured_players
    })

@app.route('/reset', methods=['POST'])
def reset():
    sim = get_simulator()
    sim.reset_match()
    return jsonify({
        'xi': sim.starting_xi,
        'bench': sim.get_bench_list(),
        'score': sim.score,
        'commentary': sim.commentary,
        'minute': sim.current_minute,
        'state': sim.match_state,
        'injured': sim.injured_players
    })

@app.route('/substitute', methods=['POST'])
def substitute():
    sim = get_simulator()
    data = request.json
    sim.make_substitution(data['player_out'], data['player_in'], data['position'])
    return jsonify({
        'xi': sim.starting_xi,
        'bench': sim.get_bench_list(),
        'score': sim.score,
        'commentary': sim.commentary,
        'minute': sim.current_minute,
        'state': sim.match_state,
        'injured': sim.injured_players
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
