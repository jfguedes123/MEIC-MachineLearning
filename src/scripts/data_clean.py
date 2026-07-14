import pandas as pd

def save_csv(table, file_name):
    table.to_csv("../modified_data/" + file_name + ".csv", index=False)

def tidy_awards_players(table):
    table.drop('lgID', axis=1, inplace=True)
    print(table)
    save_csv(table, "awards_players")

def tidy_coaches(table):
    table.drop('lgID', axis=1, inplace=True)
    print(table)
    save_csv(table, "coaches")

def tidy_players_teams(table):
    table.drop(['lgID'], axis=1, inplace=True)
    print(table)
    save_csv(table, "players_teams")

def tidy_players(table):
    # i chose to drop the 0000-00-00 birthDate players, since they don't show up in players_teams so we don't have any relevant data on them 
    table = table[table['birthDate'] != '0000-00-00']
    table.drop(['firstseason', 'lastseason', 'collegeOther'], axis=1, inplace=True)
    table.dropna(subset=["pos"], inplace=True)
    print(table)
    save_csv(table, "players")

def tidy_series_post(table):
    table.drop(['lgIDWinner', 'lgIDLoser'], axis=1, inplace=True)
    print(table)
    save_csv(table, "series_post")

def tidy_teams_post(table):
    table.drop('lgID', axis=1, inplace=True)
    print(table)
    save_csv(table, "teams_post")

def tidy_teams(table):
    table.drop(['lgID', 'divID', 'seeded', 'tmORB', 'tmDRB', 'tmTRB', 'opptmORB',
                'opptmDRB', 'opptmTRB'], axis=1, inplace=True)
    print(table)
    save_csv(table, "teams")

ap_df = pd.read_csv("../data/awards_players.csv", header=0)
tidy_awards_players(ap_df)
del ap_df

c_df = pd.read_csv("../data/coaches.csv", header=0)
tidy_coaches(c_df)
del c_df

pt_df = pd.read_csv("../data/players_teams.csv", header=0)
tidy_players_teams(pt_df)
del pt_df

p_df = pd.read_csv("../data/players.csv", header=0)
tidy_players(p_df)
del p_df

sp_df = pd.read_csv("../data/series_post.csv", header=0)
tidy_series_post(sp_df)
del sp_df

tp_df = pd.read_csv("../data/teams_post.csv", header=0)
tidy_teams_post(tp_df)
del tp_df

t_df = pd.read_csv("../data/teams.csv", header=0)
tidy_teams(t_df)
del t_df
