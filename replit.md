# Football Match Simulator

## Overview
An advanced Flask-based web application that simulates realistic football (soccer) matches with a 3-4-3 formation. Features intelligent match simulation with injuries, penalties, detailed statistics, pre-match lineup management, and variable speed controls.

## Project Structure
- `app.py` - Flask web server with REST API endpoints and interactive UI
- `match_engine.py` - Advanced match simulation engine with realistic events
- `requirements.txt` - Python dependencies (Flask, gunicorn)

## Technical Stack
- **Backend**: Python 3.11 with Flask 3.0.0
- **Frontend**: Interactive HTML/CSS/JavaScript with AJAX updates
- **Session Management**: Flask sessions for multi-user support
- **Formation**: 3-4-3 tactical setup
- **Real-time Updates**: JavaScript-based live match simulation

## Key Features

### Pre-Match Management
- **Lineup Editing**: Swap bench players into starting XI before kickoff
- **All Positions Editable**: Can change GK, CB, LWB, RWB, CM, LW, RW, ST positions
- **Visual Feedback**: Pre-match panel guides lineup customization

### Match Control
- **Start/Pause/Resume**: Full control over match flow
- **Speed Control**: Toggle between 1x and 2x simulation speed
- **Multiple Matches**: Run unlimited consecutive matches
- **Reset**: Start fresh with new match and original lineup

### Formation Display
- **Proper Layout**: GK at bottom, defenders above, midfield, then attack
- **3-4-3 System**: 
  - GK: Stole Dimitrievski
  - 3 CBs: Balerdi, Huijsen, Branthwaite  
  - 4 Midfield: Hector Fort (LWB), Reijnders, Merino (CMs), Livramento (RWB)
  - 3 Attack: Kvaratskhelia (LW), Gyökeres (ST), Palmer (RW)

### Player Database
Complete roster with all positions: GK, CB, LB, RB, LWB, RWB, CM, CAM, LW, RW, ST
- **Goalkeepers**: Dimitrievski, Joan Garcia
- **Defenders**: Balerdi, Huijsen, Branthwaite, Krejci, Asencio, Davies, TAA, Hernandez, Frimpong
- **Midfielders**: Reijnders, Merino, Enzo Fernández, Rice, Olmo, Bruno, Wirtz
- **Attackers**: Kvaratskhelia, Palmer, Gyökeres, Garnacho, Ferran Torres, Mbeumo, Miovski

### Advanced Match Events

#### Penalties (Rare ~0.75% per match)
- Defender fouls attacker in the box
- Shows fouled player and fouler names
- Automatic penalty taker selection (striker takes)
- 80% conversion rate
- Commentary tracks outcome

#### Injuries
- Random injury chance during play
- **Injury Popup**: Modal notification when player injured
- **Forced Substitution**: Injured player must be replaced immediately
- Match pauses until substitution made
- Player highlighted in red

#### Goals & Chances
- Varied commentary with 7+ templates per event type
- Realistic shot distribution (strikers/wingers score most)
- Opponent goals
- Shots on target tracking
- Key plays and moments

### Detailed Statistics
Post-match summary includes:
- **Final Score**: Your team vs Opponent
- **Possession %**: Dynamic possession tracking
- **Shots**: Total shots and shots on target for both teams
- **Fouls**: Foul count tracking
- **Player Ratings**: Top 5 players with ratings out of 10
- **Individual Stats**: Shots, key passes, tackles per player

### Interactive Substitutions  
- Click field player + bench player to select
- Make Substitution button to confirm swap
- During match only (disabled pre-match)
- Position tracking in commentary
- Forced subs for injuries

### Enhanced Commentary
- **Varied Templates**: Multiple commentary options for each event
- **Play-by-Play**: Detailed minute-by-minute action
- **Event Icons**: ⚽ goals, 🔥 chances, 🚑 injuries, 🚨 penalties
- **Context-Aware**: Shows score after goals, player names for key moments
- **Auto-Scroll**: Latest events always visible

## UI Organization
- **Top Control Panel**: Match controls, score, time, status, speed toggle
- **Pre-Match Panel**: Visible before kickoff with lineup instructions
- **Left Column**: Formation pitch (clickable players) + substitutes bench
- **Right Column**: Live scrolling match commentary
- **Injury Modal**: Popup overlay for injury notifications

## How to Run in Browser
The app is already live at port 5000:
1. Access through Replit preview/webview
2. **Before Match**: Click bench players to swap into starting XI
3. Click **Start Match** to begin simulation
4. Use **1x/2x** speed toggle for faster matches
5. Use **Pause/Resume** to control match flow
6. Click players during match to make substitutions
7. Handle injuries by substituting immediately
8. **New Match** button appears after match ends

## Configuration
- **Server**: `0.0.0.0:5000` (web accessible)
- **Cache Control**: No-cache headers for immediate updates
- **Session-Based**: Each user gets independent match instance
- **Update Rate**: 1 second per minute at 1x speed, 0.5s at 2x
- **Match Length**: 90 minutes with realistic event probabilities

## Recent Changes
- **2025-11-05**: Major enhancement update (v2.0)
  - Fixed formation display - GK at bottom, proper 3-4-3 visual layout
  - Added 2x speed simulation for faster matches
  - Implemented pre-match lineup management system
  - Expanded position system to include all 11 positions (GK, CB, LB, RB, LWB, RWB, CM, CAM, LW, RW, ST)
  - Enabled unlimited consecutive match simulations
  - Enhanced commentary with varied, fun play-by-play descriptions
  - Added detailed post-match statistics (ratings, shots, possession)
  - Implemented realistic penalty system (~0.75% per match)
  - Added penalty taker selection and foul details
  - Implemented injury system with popup notifications and forced substitutions
  - Improved UI with pre-match panel and injury modal
  - Added player ratings tracking throughout match

## User Preferences
- Wants realistic football simulation with varied events
- Prefers modern, organized UI with all controls accessible at top
- Needs full match control (pause/resume/speed)
- Wants pre-match lineup customization
- Requires detailed statistics and ratings
- Expects rare but realistic special events (penalties, injuries)
