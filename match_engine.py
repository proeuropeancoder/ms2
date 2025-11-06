import random
import copy

class MatchSimulator:
    def __init__(self):
        # Expanded player database with proper positions
        self.all_players = {
            "GK": [
                {"name": "Stole Dimitrievski", "rating": 82},
                {"name": "Joan Garcia", "rating": 78}
            ],
            "CB": [
                {"name": "Balerdi", "rating": 83},
                {"name": "Huijsen", "rating": 81},
                {"name": "Branthwaite", "rating": 84},
                {"name": "Krejci", "rating": 80},
                {"name": "Raul Asencio", "rating": 77}
            ],
            "LB": [
                {"name": "Alphonso Davies", "rating": 85},
                {"name": "Theo Hernandez", "rating": 84}
            ],
            "RB": [
                {"name": "Trent Alexander-Arnold", "rating": 87},
                {"name": "Jeremie Frimpong", "rating": 82}
            ],
            "LWB": [
                {"name": "Hector Fort", "rating": 79},
                {"name": "Sergio Gomez", "rating": 76}
            ],
            "RWB": [
                {"name": "Livramento", "rating": 80},
                {"name": "Pedro Porro", "rating": 81}
            ],
            "CM": [
                {"name": "Reijnders", "rating": 84},
                {"name": "Merino", "rating": 83},
                {"name": "Enzo Fernández", "rating": 85},
                {"name": "Declan Rice", "rating": 86}
            ],
            "CAM": [
                {"name": "Dani Olmo", "rating": 84},
                {"name": "Bruno Fernandes", "rating": 86},
                {"name": "Florian Wirtz", "rating": 85}
            ],
            "LW": [
                {"name": "Kvaratskhelia", "rating": 88},
                {"name": "Garnacho", "rating": 82},
                {"name": "Alexis Saelemaekers", "rating": 78}
            ],
            "RW": [
                {"name": "Palmer", "rating": 87},
                {"name": "Ferran Torres", "rating": 81},
                {"name": "Bryan Mbeumo", "rating": 80}
            ],
            "ST": [
                {"name": "Gyökeres", "rating": 89},
                {"name": "Miovski", "rating": 79}
            ]
        }
        
        self.commentary_templates = {
            "goal": [
                "⚽ GOOOAAALLL! {player} finds the back of the net with a brilliant finish!",
                "⚽ What a strike! {player} absolutely smashes it into the top corner!",
                "⚽ GOAL! {player} slots it past the keeper with incredible composure!",
                "⚽ It's in! {player} taps it home from close range!",
                "⚽ SPECTACULAR! {player} curls it beautifully into the far post!",
                "⚽ UNSTOPPABLE! {player} rockets a shot that the keeper has no chance with!",
                "⚽ Clinical finish by {player}! The crowd goes wild!"
            ],
            "chance": [
                "🔥 {player} creates a dangerous opportunity but the defense blocks it!",
                "⚡ Brilliant run by {player} down the wing!",
                "💫 {player} shows great skill to beat his marker!",
                "🎯 {player} delivers a pinpoint cross into the box!",
                "⚔️ {player} wins a crucial tackle in midfield!",
                "🛡️ Great defensive work from {player}!",
                "🚀 {player} unleashes a powerful shot that goes just wide!"
            ],
            "save": [
                "🧤 Incredible save by the goalkeeper!",
                "🛑 The keeper pulls off a world-class stop!",
                "👏 What a reflex save! The crowd applauds!"
            ],
            "foul": [
                "⚠️ {player} commits a tactical foul and receives a warning!",
                "🟨 {player} picks up a yellow card for a rough challenge!",
                "🚨 Dangerous play by {player}!"
            ],
            "penalty_won": [
                "🚨 PENALTY! {fouled} is brought down in the box by {fouler}!",
                "🚨 The referee points to the spot! {fouled} was fouled by {fouler}!",
                "🚨 PENALTY AWARDED! Clear foul on {fouled} by {fouler}!"
            ],
            "injury": [
                "🚑 {player} is down injured after that challenge!",
                "🏥 Medical team rushing onto the field for {player}!",
                "😰 Looks serious for {player}..."
            ]
        }
        
        self.original_xi = {
            "GK": "Stole Dimitrievski",
            "CB": ["Balerdi", "Huijsen", "Branthwathe"],
            "LWB": "Hector Fort",
            "RWB": "Livramento",
            "CM": ["Reijnders", "Merino"],
            "LW": "Kvaratskhelia",
            "ST": "Gyökeres",
            "RW": "Palmer"
        }
        
        self.reset_match()
    
    def reset_match(self):
        self.starting_xi = copy.deepcopy(self.original_xi)
        self.bench = self.build_bench()
        self.score = [0, 0]
        self.commentary = []
        self.current_minute = 0
        self.match_state = "pre_match"
        self.speed = 1
        self.stats = {
            "shots": [0, 0],
            "shots_on_target": [0, 0],
            "possession": [50, 50],
            "fouls": [0, 0],
            "corners": [0, 0],
            "penalties": [0, 0]
        }
        self.player_stats = {}
        self.injured_players = []
        self.initialize_player_stats()
    
    def build_bench(self):
        bench = {}
        for position, players in self.all_players.items():
            bench_players = [p for p in players if not self.is_in_starting_xi(p["name"])]
            if bench_players:
                bench[position] = bench_players
        return bench
    
    def is_in_starting_xi(self, player_name):
        for pos, value in self.starting_xi.items():
            if isinstance(value, list):
                if player_name in value:
                    return True
            else:
                if value == player_name:
                    return True
        return False
    
    def initialize_player_stats(self):
        for pos, value in self.starting_xi.items():
            if isinstance(value, list):
                for player in value:
                    self.player_stats[player] = {
                        "rating": 6.0,
                        "shots": 0,
                        "key_passes": 0,
                        "tackles": 0,
                        "saves": 0 if pos == "GK" else None
                    }
            else:
                self.player_stats[value] = {
                    "rating": 6.0,
                    "shots": 0,
                    "key_passes": 0,
                    "tackles": 0,
                    "saves": 0 if pos == "GK" else None
                }
    
    def update_lineup(self, position, player_name, slot_index=0):
        if position in self.starting_xi:
            old_player = None
            if isinstance(self.starting_xi[position], list):
                if 0 <= slot_index < len(self.starting_xi[position]):
                    old_player = self.starting_xi[position][slot_index]
                    self.starting_xi[position][slot_index] = player_name
                else:
                    return False
            else:
                old_player = self.starting_xi[position]
                self.starting_xi[position] = player_name
            
            # Update bench
            if old_player:
                for pos_key in self.bench:
                    self.bench[pos_key] = [p for p in self.bench[pos_key] if p["name"] != player_name]
                    if any(p["name"] == old_player for p in self.all_players.get(pos_key, [])):
                        player_obj = next((p for p in self.all_players[pos_key] if p["name"] == old_player), None)
                        if player_obj and player_obj not in self.bench[pos_key]:
                            self.bench[pos_key].append(player_obj)
            return True
        return False
    
    def get_bench_list(self):
        bench_list = []
        for position, players in self.bench.items():
            for player in players:
                bench_list.append({"name": player["name"], "position": position, "rating": player["rating"]})
        return bench_list
    
    def set_speed(self, speed):
        self.speed = speed
    
    def make_substitution(self, player_out, player_in, bench_position):
        if self.match_state == "pre_match":
            return False
        
        if player_out in self.injured_players:
            pass
        
        for pos_key, value in self.starting_xi.items():
            player_found = False
            if isinstance(value, list):
                for i, player in enumerate(value):
                    if player == player_out:
                        self.starting_xi[pos_key][i] = player_in
                        player_found = True
                        break
            else:
                if value == player_out:
                    self.starting_xi[pos_key] = player_in
                    player_found = True
            
            if player_found:
                for bench_pos, players in self.bench.items():
                    self.bench[bench_pos] = [p for p in players if p["name"] != player_in]
                
                player_out_obj = next((p for p in self.all_players.get(pos_key, []) if p["name"] == player_out), None)
                if player_out_obj:
                    if pos_key not in self.bench:
                        self.bench[pos_key] = []
                    if player_out_obj not in self.bench[pos_key]:
                        self.bench[pos_key].append(player_out_obj)
                
                if player_out in self.injured_players:
                    self.injured_players.remove(player_out)
                    self.commentary.append(f"{self.current_minute}': ➡️ FORCED SUB! {player_in} replaces injured {player_out}")
                else:
                    self.commentary.append(f"{self.current_minute}': ➡️ SUBSTITUTION! {player_in} comes on for {player_out}")
                
                if player_in not in self.player_stats:
                    self.player_stats[player_in] = {
                        "rating": 6.0,
                        "shots": 0,
                        "key_passes": 0,
                        "tackles": 0,
                        "saves": 0 if pos_key == "GK" else None
                    }
                return True
        return False
    
    def simulate_minute(self):
        if self.current_minute >= 90:
            if "🏁 FULL TIME!" not in str(self.commentary):
                self.generate_match_summary()
            self.match_state = "finished"
            return
        
        self.current_minute += 1
        
        # Update possession
        self.stats["possession"][0] = random.randint(45, 65)
        self.stats["possession"][1] = 100 - self.stats["possession"][0]
        
        # Event probability
        event_chance = random.randint(1, 100)
        
        # Penalty chance (rare - about 2% per match total, not per minute)
        if event_chance == 99 and self.current_minute > 10 and self.current_minute < 85:
            self.handle_penalty()
        # Goal
        elif event_chance > 94:
            self.handle_goal()
        # Opponent goal
        elif event_chance < 3:
            self.handle_opponent_goal()
        # Injury
        elif event_chance == 50 and self.current_minute > 20:
            self.handle_injury()
        # Shot/chance
        elif 35 <= event_chance < 55:
            self.handle_chance()
        # Foul
        elif 55 <= event_chance < 58:
            self.handle_foul()
    
    def handle_penalty(self):
        # Defender commits foul
        defenders = self.starting_xi["CB"] + [self.starting_xi["LWB"], self.starting_xi["RWB"]]
        fouler = random.choice(defenders)
        
        # Attacker fouled
        attackers = [self.starting_xi["LW"], self.starting_xi["RW"], self.starting_xi["ST"]]
        fouled = random.choice(attackers)
        
        commentary = random.choice(self.commentary_templates["penalty_won"]).format(
            fouled=fouled, fouler=fouler
        )
        self.commentary.append(f"{self.current_minute}': {commentary}")
        
        # Choose penalty taker (best attacker)
        taker = self.starting_xi["ST"]
        self.commentary.append(f"{self.current_minute}': {taker} steps up to take the penalty...")
        
        # Penalty outcome (80% success rate)
        self.stats["penalties"][0] += 1
        if random.randint(1, 100) <= 80:
            self.score[0] += 1
            self.stats["shots"][0] += 1
            self.stats["shots_on_target"][0] += 1
            self.commentary.append(f"{self.current_minute}': ⚽ PENALTY GOAL! {taker} sends the keeper the wrong way! ({self.score[0]}-{self.score[1]})")
            self.player_stats[taker]["rating"] += 0.5
            self.player_stats[taker]["shots"] += 1
        else:
            self.stats["shots"][0] += 1
            self.commentary.append(f"{self.current_minute}': ❌ PENALTY MISS! The goalkeeper makes a spectacular save!")
            self.player_stats[taker]["rating"] -= 0.3
    
    def handle_injury(self):
        all_players = [self.starting_xi["GK"]]
        all_players.extend(self.starting_xi["CB"])
        all_players.extend([self.starting_xi["LWB"], self.starting_xi["RWB"]])
        all_players.extend(self.starting_xi["CM"])
        all_players.extend([self.starting_xi["LW"], self.starting_xi["RW"], self.starting_xi["ST"]])
        
        injured = random.choice(all_players)
        commentary = random.choice(self.commentary_templates["injury"]).format(player=injured)
        self.commentary.append(f"{self.current_minute}': {commentary}")
        self.commentary.append(f"{self.current_minute}': 🚨 {injured} cannot continue and must be substituted!")
        
        self.injured_players.append(injured)
        self.match_state = "injury_pause"
    
    def handle_goal(self):
        scorers = [self.starting_xi["ST"], self.starting_xi["LW"], self.starting_xi["RW"]]
        weights = [3, 2, 2]
        scorer = random.choices(scorers, weights=weights)[0]
        
        self.score[0] += 1
        self.stats["shots"][0] += 1
        self.stats["shots_on_target"][0] += 1
        
        commentary = random.choice(self.commentary_templates["goal"]).format(player=scorer)
        self.commentary.append(f"{self.current_minute}': {commentary} ({self.score[0]}-{self.score[1]})")
        
        self.player_stats[scorer]["rating"] += 0.8
        self.player_stats[scorer]["shots"] += 1
    
    def handle_opponent_goal(self):
        self.score[1] += 1
        self.stats["shots"][1] += 1
        self.stats["shots_on_target"][1] += 1
        self.commentary.append(f"{self.current_minute}': ⚠️ OPPONENT GOAL! ({self.score[0]}-{self.score[1]})")
        self.player_stats[self.starting_xi["GK"]]["rating"] -= 0.3
    
    def handle_chance(self):
        all_field_players = []
        all_field_players.extend(self.starting_xi["CB"])
        all_field_players.extend([self.starting_xi["LWB"], self.starting_xi["RWB"]])
        all_field_players.extend(self.starting_xi["CM"])
        all_field_players.extend([self.starting_xi["LW"], self.starting_xi["RW"], self.starting_xi["ST"]])
        
        player = random.choice(all_field_players)
        commentary = random.choice(self.commentary_templates["chance"]).format(player=player)
        self.commentary.append(f"{self.current_minute}': {commentary}")
        
        if random.randint(1, 3) == 1:
            self.stats["shots"][0] += 1
            self.player_stats[player]["shots"] += 1
            if random.randint(1, 2) == 1:
                self.stats["shots_on_target"][0] += 1
                save_comm = random.choice(self.commentary_templates["save"])
                self.commentary.append(f"{self.current_minute}': {save_comm}")
                self.player_stats[player]["rating"] += 0.1
        else:
            self.player_stats[player]["rating"] += 0.1
            self.player_stats[player]["key_passes"] += 1
    
    def handle_foul(self):
        defenders = self.starting_xi["CB"] + [self.starting_xi["LWB"], self.starting_xi["RWB"]]
        player = random.choice(defenders)
        commentary = random.choice(self.commentary_templates["foul"]).format(player=player)
        self.commentary.append(f"{self.current_minute}': {commentary}")
        self.stats["fouls"][0] += 1
        self.player_stats[player]["rating"] -= 0.1
    
    def generate_match_summary(self):
        self.commentary.append(f"\n🏁 FULL TIME! Final Score: {self.score[0]} - {self.score[1]}")
        self.commentary.append(f"\n📊 MATCH STATISTICS:")
        self.commentary.append(f"Possession: {self.stats['possession'][0]}% - {self.stats['possession'][1]}%")
        self.commentary.append(f"Shots: {self.stats['shots'][0]} - {self.stats['shots'][1]}")
        self.commentary.append(f"Shots on Target: {self.stats['shots_on_target'][0]} - {self.stats['shots_on_target'][1]}")
        self.commentary.append(f"Fouls: {self.stats['fouls'][0]} - {self.stats['fouls'][1]}")
        
        self.commentary.append(f"\n⭐ PLAYER RATINGS:")
        sorted_players = sorted(self.player_stats.items(), key=lambda x: x[1]["rating"], reverse=True)
        for player, stats in sorted_players[:5]:
            rating = min(10.0, max(5.0, stats["rating"]))
            self.commentary.append(f"{player}: {rating:.1f}/10 (Shots: {stats['shots']}, Key Passes: {stats['key_passes']})")
    
    def run_match_incremental(self, minutes=1):
        if self.match_state == "pre_match":
            self.match_state = "playing"
        
        if self.match_state == "injury_pause":
            return self.commentary, self.score, self.current_minute, self.match_state
        
        if self.match_state != "playing":
            return self.commentary, self.score, self.current_minute, self.match_state
        
        for _ in range(minutes * self.speed):
            if self.current_minute >= 90:
                break
            self.simulate_minute()
        
        return self.commentary, self.score, self.current_minute, self.match_state
    
    def pause_match(self):
        if self.match_state == "playing":
            self.match_state = "paused"
    
    def resume_match(self):
        if self.match_state == "paused":
            self.match_state = "playing"
        elif self.match_state == "injury_pause" and not self.injured_players:
            self.match_state = "playing"
