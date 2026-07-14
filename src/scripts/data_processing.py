import pandas as pd

paths = {
    "teams": "../modified_data/teams.csv",
    "players": "../modified_data/players.csv",
    "coaches": "../modified_data/coaches.csv",
    "awards_players": "../modified_data/awards_players.csv",
    "players_teams": "../modified_data/players_teams.csv",
    "series_post": "../modified_data/series_post.csv",
    "teams_post": "../modified_data/teams_post.csv",
}

def process_players():
    players = pd.read_csv(paths["players"])
    players_teams = pd.read_csv(paths["players_teams"])
    players_awards = pd.read_csv(paths["awards_players"])
    
    players.rename(columns={'bioID': 'playerID'}, inplace=True)
 
    players_merged = pd.merge(players_teams, players_awards, on=["playerID", "year"], how="left")
    players_merged = pd.merge(players_merged, players, on='playerID', how="left")
    
    players_merged.drop(['college', 'birthDate', 'deathDate'], axis=1, inplace=True)
    
    players_merged["award"] = players_merged["award"].fillna(0)
    players_merged["award"] = players_merged["award"].apply(lambda x: 1 if x != 0 else 0)
    
    column_order = ['playerID',
                    'year',
                    'tmID',
                    'award',
                    'pos','weight','height',
                    'GP',
                    'GS',
                    'minutes',
                    'points',
                    'assists',
                    'steals',
                    'blocks',
                    'turnovers',
                    'PF', 'dq',
                    'oRebounds',
                    'dRebounds',
                    'rebounds',
                    'fgAttempted','fgMade','ftAttempted','ftMade',
                    'threeAttempted','threeMade',
                    'PostGP','PostGS','PostMinutes','PostPoints','PostoRebounds','PostdRebounds','PostRebounds','PostAssists','PostSteals','PostBlocks','PostTurnovers','PostPF','PostfgAttempted','PostfgMade','PostftAttempted','PostftMade','PostthreeAttempted','PostthreeMade','PostDQ']
    
    players_merged = players_merged[column_order]

    players_merged.to_csv("../processed_data/players_processed.csv", index=False)
    
def process_teams():
    teams = pd.read_csv(paths['teams'])
    teams_post = pd.read_csv(paths['teams_post'])

    teams_merged = pd.merge(teams, teams_post, on=["tmID", "year"], how="left")
    teams_merged.rename(columns={'W' : 'postW'}, inplace=True)
    teams_merged.rename(columns={'L' : 'postL'}, inplace=True)
    teams_merged.drop(['name', 'attend', 'arena'], axis=1, inplace=True)
    
    teams_merged['postW'] = teams_merged['postW'].fillna(0)
    teams_merged['postL'] = teams_merged['postL'].fillna(0)
    teams_merged['postGP'] = teams_merged['postW'] + teams_merged['postL']
    teams_merged['winRatio'] = (teams_merged['won'] / teams_merged['lost']).round(2)
    teams_merged['postWinRatio'] = teams_merged.apply(
        lambda row: round(row['postW'] / row['postL'], 2) if row['postL'] != 0 and pd.notna(row['postL']) and pd.notna(row['postW']) else 0, axis=1
    )

    teams_columns = ['year', 
                     'tmID', 'franchID', 'confID', 
                     'rank', 
                     'playoff', 'firstRound', 'semis', 'finals', 
                     'GP', 'won', 'lost', 'winRatio',
                     'postGP','postW', 'postL', 'postWinRatio',
                     'homeW', 'homeL', 'awayW', 'awayL', 'confW', 'confL', 'min', 
                     'o_fgm', 'o_fga', 'o_ftm', 'o_fta', 'o_3pm', 'o_3pa', 'o_oreb', 'o_dreb', 'o_reb', 'o_asts', 'o_pf', 'o_stl', 'o_to', 'o_blk', 'o_pts', 
                     'd_fgm', 'd_fga', 'd_ftm', 'd_fta', 'd_3pm', 'd_3pa', 'd_oreb', 'd_dreb', 'd_reb', 'd_asts', 'd_pf', 'd_stl', 'd_to', 'd_blk', 'd_pts']

    teams_merged = teams_merged[teams_columns]
    teams_merged.to_csv("../processed_data/teams_processed.csv", index=False)

def process_coaches():
    coaches = pd.read_csv(paths["coaches"])
    awards = pd.read_csv(paths["awards_players"])
    coaches.rename(columns={'coachID': 'playerID'}, inplace=True)

    coaches_merged = pd.merge(coaches, awards, on=['playerID', 'year'], how='left')    
    
    coaches_merged["award"] = coaches_merged["award"].fillna(0)
    coaches_merged["award"] = coaches_merged["award"].apply(lambda x: 1 if x != 0 else 0)
    
    coaches_merged['winRatio'] = (coaches_merged['won'] / coaches_merged['lost']).round(2)
    coaches_merged['postWinRatio'] = coaches_merged.apply(
        lambda row: round(row['post_wins'] / row['post_losses'], 2) if row['post_losses'] != 0 and pd.notna(row['post_losses']) and pd.notna(row['post_wins']) else 0, axis=1
    )
    
    coaches_merged.rename(columns={'playerID': 'coachID'}, inplace=True)

    coaches_columns = ['year', 'coachID', 'tmID', 'award', 'won', 'lost', 'winRatio', 'post_wins', 'post_losses', 'postWinRatio']
    coaches_merged = coaches_merged[coaches_columns]

    coaches_merged.to_csv("../processed_data/coaches_processed.csv", index=False)

def process():
    process_players()
    process_teams()
    process_coaches()
    
process()